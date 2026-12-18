"""Frozen Phase C AES calls. All checks, including dispatch tracing, are untimed."""

import ast
import hashlib
import importlib
import importlib.util
import re
import sys
from functools import partial
from importlib import metadata
from pathlib import Path
from unittest.mock import patch

import dispatch_probe
from e2_common import Ineligible

SOURCE = "0faf4fedc0701fb4fa371a5acbd24218ba8324d70e03ceff996b0aa005fcded9"
OVERLAY = "1d2bde53eab6dd662c14d661a2780062e90c15d596a3eecc91f5bbd07783a847"
VARIANTS = {
    "public": "test_openssl",
    "forced-python": "test_pure_python",
    "pycryptodome": "test_pycryptodome",
}


def _digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _packed(value):
    if isinstance(value, tuple):
        return b"t" + len(value).to_bytes(8, "big") + b"".join(map(_packed, value))
    if type(value) is not bytes:
        raise TypeError(type(value))
    return b"b" + len(value).to_bytes(8, "big") + value


def _load_fixture(path, env, operation, variant):
    if _digest(path) != OVERLAY:
        raise ValueError("Phase C AES overlay differs from its frozen hash")
    tree = ast.parse(path.read_bytes())
    # Keep the entire locked setup, including the unused RNG draws. Exclude path
    # manipulation, pytest and ambiguous imports; the actual modules are supplied.
    setup = [
        n
        for n in tree.body
        if isinstance(n, (ast.Assign, ast.FunctionDef))
        and not (
            isinstance(n, ast.Assign)
            and any(isinstance(t, ast.Name) and t.id == "Cipher" for t in n.targets)
        )
    ]
    import random

    env["random"] = random
    exec(compile(ast.Module(body=setup, type_ignores=[]), str(path), "exec"), env)
    group = next(
        c for c in tree.body if isinstance(c, ast.ClassDef) and c.name == operation
    )
    args = {}
    for label, method in VARIANTS.items():
        fun = next(
            f for f in group.body if isinstance(f, ast.FunctionDef) and f.name == method
        )
        call = fun.body[0].value
        if call.func.id != "benchmark" or call.keywords:
            raise ValueError("Unexpected AES benchmark expression")
        args[label] = (call.args[0].id, tuple(env[a.id] for a in call.args[1:]))
    if len({_packed(v[1]) for v in args.values()}) != 1:
        raise ValueError("Mismatched AES fixtures")
    return args[variant]


def _known_answers(fn, ref):
    # NIST SP 800-38A F.1/F.2/F.5 (first block); padding extends ECB/CBC by one block.
    plain = bytes.fromhex("6bc1bee22e409f96e93d7e117393172a")
    key = bytes.fromhex("2b7e151628aed2a6abf7158809cf4f3c")
    iv = bytes(range(16))
    counter = bytes(range(0xF0, 0x100))
    for mode, args, hex_ct in (
        ("ecb", (plain, key), "3ad77bb40d7a3660a89ecaf32466ef97"),
        ("cbc", (plain, key, iv), "7649abac8119b246cee98e9b12e9197d"),
        ("ctr", (plain, key, counter), "874d6191b620e3261bef6864990db6ce"),
    ):
        ct = fn(mode + "_encrypt")(*args)
        expected = ref(mode + "_encrypt")(*args)
        if ct != expected or ct[:16] != bytes.fromhex(hex_ct):
            raise Ineligible(f"{mode} known answer mismatch")
        if mode != "ctr" and (
            len(ct) != 32 or fn(mode + "_decrypt")(ct, *args[1:]) != plain
        ):
            raise Ineligible(f"{mode} padded decrypt mismatch")
    # NIST GCM AES-128, one zero block, 96-bit zero IV, no AAD.
    args = (bytes(16), bytes(16), bytes(12))
    expect = tuple(
        bytes.fromhex(x)
        for x in (
            "0388dace60b6a392f328c2b971b2fe78",
            "ab6e47d42cec13bdf53a67b21257bddf",
        )
    )
    if fn("gcm_encrypt")(*args) != expect:
        raise Ineligible("GCM known answer mismatch")
    ct, tag = expect
    decrypt = fn("gcm_decrypt")
    if decrypt(ct, *args[1:], tag) != args[0]:
        raise Ineligible("GCM known answer decrypt mismatch")
    try:
        decrypt(ct, *args[1:], bytes([tag[0] ^ 1]) + tag[1:])
    except ValueError:
        return
    raise Ineligible("GCM accepted corrupted tag")


class _Cell:
    def __init__(self, ctx, operation, variant):
        match = re.fullmatch(
            r"Test(Ecb|Cbc|Ctr|Gcm)(Encrypt|Decrypt)(Small|Medium|Large)", operation
        )
        if not match or variant not in VARIANTS:
            raise ValueError((operation, variant))
        mode, direction, size = (s.lower() for s in match.groups())
        if (mode, direction) == ("ctr", "decrypt"):
            raise ValueError("No historical CTR decrypt cell")
        base = (Path(ctx) / "work/deploy/aes").resolve()
        self.stage = str(base / "pycryptodome")
        sys.path.insert(0, self.stage)
        try:
            aes = importlib.import_module("Crypto.Cipher.AES")
            padding = importlib.import_module("Crypto.Util.Padding")
            dist = metadata.distribution("pycryptodome")
            origin = Path(aes.__file__).resolve()
            if (
                not origin.is_relative_to(self.stage)
                or not Path(padding.__file__).resolve().is_relative_to(self.stage)
                or not Path(dist.locate_file("")).resolve().is_relative_to(self.stage)
                or dist.version != "3.23.0"
            ):
                raise ValueError("Wrong pycryptodome origin/version")
            self.ref_aes = aes
            self.origins = {
                "reference": str(origin),
                "version": dist.version,
                "reference_sha256": _digest(origin),
            }
            path = Path(ctx) / "work/suite/aes/test_aes_benchmark.py"
            env = {"PyCryptoAES": aes, "pad": padding.pad, "unpad": padding.unpad}
            alias, args = _load_fixture(path, env, operation, variant)

            def ref(name):
                return env["_pycrypto_" + name]

            target = mode + "_" + direction
            prefix = {
                "public": "openssl_",
                "forced-python": "pure_",
                "pycryptodome": "_pycrypto_",
            }[variant]
            if alias != prefix + target:
                raise ValueError("Origin of timed call disagrees with frozen benchmark")
            self.vendor = None
            if variant == "pycryptodome":
                fn = ref
            else:
                source = base / "vendor/vend/aes.py"
                if _digest(source) != SOURCE:
                    raise ValueError("Wrong AES source")
                spec = importlib.util.spec_from_file_location("e2_vendor_aes", source)
                self.vendor = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(self.vendor)
                self.origins.update(vendor=str(source), vendor_sha256=SOURCE)

                def fn(name):
                    return getattr(
                        self.vendor,
                        ("aes_" if variant == "public" else "_py_aes_") + name,
                    )

            _known_answers(fn, ref)
            self.args = args
            self.expected = (
                ref(target)(*args) if direction == "encrypt" else env[size.upper()]
            )
            self.call = partial(fn(target), *args)
            self.public_name = "aes_" + target
            self.variant = variant
            self.mode_id = getattr(aes, "MODE_" + mode.upper())
        except BaseException:
            self.close()
            raise

    def check(self):
        """Witness one actual fixture invocation without tracing timed calls."""
        if self.vendor is None:
            with patch.object(self.ref_aes, "new", wraps=self.ref_aes.new) as make:
                value = self.call()
            if _packed(value) != _packed(self.expected):
                raise Ineligible("Reference fixture result mismatch")
            if not make.call_count or make.call_args_list[0].args[1] != self.mode_id:
                raise ValueError("Reference call did not use expected AES mode/output")
            evidence = {
                "backend": "pycryptodome",
                "called": self.call.func.__name__,
                "aes_new_calls": make.call_count,
                "mode": self.mode_id,
            }
        else:
            try:
                fn, evidence = dispatch_probe.witness(
                    self.vendor,
                    self.public_name,
                    self.args,
                    self.expected,
                    "openssl" if self.variant == "public" else "forced-python",
                    SOURCE,
                )
            except ValueError as exc:
                if "wrong AES result" in str(exc):
                    raise Ineligible(str(exc)) from exc
                raise
            if fn is not self.call.func:
                raise ValueError("Timed callable differs from witnessed callable")
        return {
            "fixture_hash": hashlib.sha256(_packed(self.args)).hexdigest(),
            "result_hash": hashlib.sha256(_packed(self.expected)).hexdigest(),
            "origins": self.origins,
            "contract_id": "aes-exact-bytes-nist-v1",
            "known_answers": ["ECB/CBC/CTR SP800-38A", "GCM SP800-38D and altered tag"],
            "fixture_overlay_sha256": OVERLAY,
            "dispatch": evidence,
        }

    def close(self):
        sys.path.remove(self.stage)


def prepare(ctx, operation, variant):
    """Create one prevalidated case in a dedicated worker with locked deployments."""
    return _Cell(ctx, operation, variant)
