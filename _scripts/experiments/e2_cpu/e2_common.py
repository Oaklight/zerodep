"""Shared record contract for the E2 controller, adapters and reducer."""

import hashlib
import json
import math
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHASE = Path("/root/zerodep-phase-c.Jx2Lxgfd")
VARIANTS = {
    "yaml": ("vendor", "safe", "c-safe"),
    "jsonschema": ("vendor", "top-level", "reused", "setup"),
    "httpclient": ("vendor", "httpx"),
    "aes": ("pycryptodome", "public", "forced-python"),
}


class Ineligible(Exception):
    """The observed variant does not satisfy a predeclared consumer contract."""


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads(path.read_text())


def save(path, obj):
    with path.open("x") as stream:
        json.dump(obj, stream, indent=2, sort_keys=True, allow_nan=False)
        stream.write("\n")


def cases():
    return [r for r in load(HERE / "cases.json")["cases"] if r["in_scope"]]


def verify_freeze():
    manifest = HERE / "E2_CPU.sha256"
    rows = dict(
        (name, digest)
        for digest, name in (line.split() for line in manifest.read_text().splitlines())
    )
    require(
        {
            "cases.json",
            "launch_e2.sh",
            "worker.py",
            "validate_worker.py",
            "controller.py",
            "reduce_e2.py",
            "reference_protocol.md",
            "dispatch_probe.py",
            "e2_common.py",
            "preflight.py",
            "host_context.py",
            "cpu_gate.py",
            "yaml_schema_adapter.py",
            *(f"adapter_{m}.py" for m in VARIANTS),
        }
        <= rows.keys(),
        "incomplete E2 freeze",
    )
    for name, digest in rows.items():
        require(
            Path(name).name == name and sha(HERE / name) == digest,
            f"E2 freeze drift: {name}",
        )
    return sha(manifest)


def verify_evidence(meta):
    for key in ("fixture_hash", "result_hash"):
        require(
            isinstance(meta.get(key), str) and re.fullmatch("[0-9a-f]{64}", meta[key]),
            f"invalid {key}",
        )
    require(
        meta.get("contract_id") and meta.get("origins"),
        "missing contract/import identity",
    )
    return tuple(meta[k] for k in ("fixture_hash", "contract_id", "result_hash"))


def verified_stats(raw):
    benches = raw["benchmarks"]
    require(len(benches) == 1, "expected exactly one benchmark")
    require(benches[0]["name"] == "test_variant", "unexpected timed worker")
    b = benches[0]["stats"]
    data = b["data"]
    n = b["iterations"]
    require(
        type(n) is int and n > 0 and len(data) == b["rounds"] and len(data) >= 5,
        "missing raw samples or iterations",
    )
    require(
        all(type(t) in (float, int) and t > 0 and math.isfinite(t) for t in data),
        "invalid sample",
    )
    mean = sum(data) / len(data)
    require(
        math.isclose(b["mean"], mean, rel_tol=1e-10), "mean disagrees with saved rounds"
    )
    return mean
