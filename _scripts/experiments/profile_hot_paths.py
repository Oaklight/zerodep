#!/usr/bin/env python3
"""cProfile the three worst zerodep modules to identify hot functions."""

import argparse
import cProfile
import hashlib
import os
import pstats
import random
import sys

ZERODEP_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def profile_aes(iterations=10):
    sys.path.insert(0, os.path.join(ZERODEP_ROOT, "aes"))
    from aes import _py_aes_ecb_encrypt, _py_aes_gcm_encrypt

    key = hashlib.sha256(b"profile-key").digest()[:16]
    data = hashlib.sha256(b"profile-data").digest() * 2048  # 64KB
    nonce = hashlib.sha256(b"profile-nonce").digest()[:12]

    pr = cProfile.Profile()
    pr.enable()
    for _ in range(iterations):
        _py_aes_ecb_encrypt(data, key)
        _py_aes_gcm_encrypt(data, key, nonce)
    pr.disable()
    return pr


def profile_protobuf(iterations=100):
    sys.path.insert(0, os.path.join(ZERODEP_ROOT, "protobuf"))
    from protobuf import bool_, double, field, int32, message, repeated, uint64

    @message
    class BenchMsg:
        value: int32 = field(1)
        flag: bool_ = field(2)
        score: double = field(3)

    items = [BenchMsg(value=i, flag=i % 2 == 0, score=i * 1.5) for i in range(1000)]

    @message
    class ScaleMsg:
        id: uint64 = field(1)
        title: str = field(2)
        score: double = field(3)
        tags: repeated[str] = field(4)
        values: repeated[int32] = field(5)

    large = ScaleMsg(
        id=1, title="scale", score=1.0, tags=["t"], values=list(range(10000))
    )

    pr = cProfile.Profile()
    pr.enable()
    for _ in range(iterations):
        for item in items[:100]:
            data = item.serialize()
            type(item).parse(data)
        large.serialize()
    pr.disable()
    return pr


def profile_png(iterations=5):
    sys.path.insert(0, os.path.join(ZERODEP_ROOT, "png"))
    from png import Image, decode_png, encode_png

    rng = random.Random(42)
    pixels = bytes(rng.randint(0, 255) for _ in range(256 * 256 * 4))
    img = Image(width=256, height=256, data=pixels, mode="RGBA")
    png_bytes = encode_png(img)

    pr = cProfile.Profile()
    pr.enable()
    for _ in range(iterations):
        encode_png(img)
        decode_png(png_bytes)
    pr.disable()
    return pr


def analyze_profile(pr, module_name, output=None):
    """Print profile stats and concentration metric."""
    stream = open(output, "w") if output else sys.stdout

    stats = pstats.Stats(pr, stream=stream)
    stream.write(f"\n{'=' * 70}\n")
    stream.write(f"Profile: {module_name}\n")
    stream.write(f"{'=' * 70}\n\n")

    stats.sort_stats("cumulative")
    stats.print_stats(20)

    # Compute concentration metric using exclusive (tottime) values.
    all_stats = stats.stats
    times = sorted([(v[2], k) for k, v in all_stats.items()], reverse=True)
    total_tottime = sum(t for t, _ in times)

    stream.write("\n--- Concentration Analysis ---\n")
    stream.write(f"Total exclusive time: {total_tottime:.4f}s\n")
    cumulative_pct = 0.0
    for i, (t, func) in enumerate(times[:10]):
        pct = t / total_tottime * 100 if total_tottime > 0 else 0
        cumulative_pct += pct
        filename, lineno, funcname = func
        short_file = os.path.basename(filename)
        stream.write(
            f"  #{i + 1}: {short_file}:{lineno}:{funcname}"
            f" — {t:.4f}s ({pct:.1f}%, cumul {cumulative_pct:.1f}%)\n"
        )

    if output:
        stream.close()
        print(f"Profile written to {output}")


def main():
    parser = argparse.ArgumentParser(
        description="cProfile the three worst zerodep modules."
    )
    parser.add_argument("--module", required=True, choices=["aes", "protobuf", "png"])
    parser.add_argument("--output", default=None, help="Write results to file.")
    parser.add_argument("--iterations", type=int, default=None)
    args = parser.parse_args()

    profile_fn = {
        "aes": profile_aes,
        "protobuf": profile_protobuf,
        "png": profile_png,
    }[args.module]
    kwargs = {}
    if args.iterations:
        kwargs["iterations"] = args.iterations

    pr = profile_fn(**kwargs)
    analyze_profile(pr, args.module, args.output)


if __name__ == "__main__":
    main()
