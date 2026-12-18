"""Exercise E2 preparation tools locally without timing or archive code execution."""

import argparse
import importlib.util
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
AES_HASH = "0faf4fedc0701fb4fa371a5acbd24218ba8324d70e03ceff996b0aa005fcded9"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main(unified, operations):
    """Check provenance, drift rejection, GCM path evidence and telemetry shape."""
    import hashlib

    inventory = _load("e2_inputs", ROOT / "preflight.py").inventory
    cases = inventory(unified, operations)["cases"]
    if (len(cases), sum(r["in_scope"] for r in cases)) != (70, 55):
        raise ValueError("unexpected case selection")
    with tempfile.TemporaryDirectory() as tmp:
        bad = Path(tmp) / "operations.csv"
        bad.write_bytes(operations.read_bytes() + b"\n")
        try:
            inventory(unified, bad)
        except ValueError as exc:
            if "digest mismatch" not in str(exc):
                raise
        else:
            raise ValueError("accepted altered archive")
    source = ROOT.parents[2] / "aes/aes.py"
    if hashlib.sha256(source.read_bytes()).hexdigest() != AES_HASH:
        raise ValueError("local AES source differs from the Phase C source")
    aes = _load("e2_local_aes", source)
    witness = _load("e2_dispatch", ROOT / "dispatch_probe.py").witness
    args = (bytes(16), bytes(16), bytes(12))
    expected = tuple(
        bytes.fromhex(h)
        for h in (
            "0388dace60b6a392f328c2b971b2fe78",
            "ab6e47d42cec13bdf53a67b21257bddf",
        )
    )
    for backend in ("openssl", "forced-python"):
        fn, record = witness(aes, "aes_gcm_encrypt", args, expected, backend, AES_HASH)
        if fn(*args) != expected:
            raise ValueError("unwrapped callable failed the known-answer test")
        print(backend, record["counts"])
    try:
        witness(aes, "aes_gcm_encrypt", args, (b"", b""), "openssl", AES_HASH)
    except ValueError as exc:
        if "wrong AES result" not in str(exc):
            raise
    else:
        raise ValueError("incorrect known answer passed")
    context = _load("e2_context", ROOT / "host_context.py").snapshot()
    if not {"policies", "thermal", "load_1_5_15", "cpu_stat"} <= context.keys():
        raise ValueError("missing telemetry fields")
    print("Preparation checks passed; no benchmark invoked.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("unified", type=Path)
    parser.add_argument("operations", type=Path)
    args = parser.parse_args()
    main(args.unified, args.operations)
