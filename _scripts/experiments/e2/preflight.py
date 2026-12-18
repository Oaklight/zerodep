"""Verify frozen E2 inputs and print a planning inventory. Never execute study code."""

import argparse
import csv
import hashlib
import json
from pathlib import Path

FREEZE = "59c757f5e8419de8fd7c64518ed7f487bfba56944c714ab79acdf1e2dda5e6d6"
OPERATIONS = "90696cfe28d013ebe984e6899e642f99c6c585aa344e3b998fd82fcb47009da2"
COMMIT = "4e731c6b0481b6a36e74ea8baeb0343d38a2b836"
REFS = {
    "aes": "pycryptodome",
    "httpclient": "httpx",
    "yaml": "pyyaml",
    "jsonschema": "jsonschema",
}
HTTP = {"TestSyncGet", "TestSyncClientGet", "TestAsyncGet", "TestAsyncClientGet"}


def _verify(path, expected):
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    if actual != expected:
        raise ValueError(f"digest mismatch: {path}: {actual} != {expected}")


def inventory(unified, operations):
    """Verify the archive and return every historical row in the four E2 modules."""
    freeze = unified / "FREEZE.sha256"
    _verify(freeze, FREEZE)
    for line in freeze.read_text().splitlines():
        expected, filename = line.split()
        _verify(unified / filename, expected)
    _verify(operations, OPERATIONS)
    design = json.loads((unified / "design.json").read_text())
    lock = json.loads((unified / "runtime-lock.json").read_text())
    if design["commit"] != COMMIT:
        raise ValueError("unexpected revision")
    with operations.open(newline="") as source:
        rows = list(csv.DictReader(source))
    if len(rows) != 301 or len({(r["module"], r["operation"]) for r in rows}) != 301:
        raise ValueError("historical population changed")
    cases = []
    for row in rows:
        module, op = row["module"], row["operation"]
        if module not in REFS:
            continue
        nodes = {
            n["node"]
            for n in design["modules"][module]["nodes"]
            if n["status"] != "excluded"
        }
        if {row["ref_node"], row["zd_node"]} - nodes:
            raise ValueError(f"unmatched source nodes: {module}:{op}")
        cases.append(
            {
                "module": module,
                "operation": op,
                "vendor_node": row["zd_node"],
                "reference_node": row["ref_node"],
                "historical_ratio": float(row["r"]),
                "historical_bin": row["bin"],
                "in_scope": module != "httpclient" or op in HTTP,
            }
        )
    return {
        "status": "design_only",
        "source_commit": COMMIT,
        "phase_c_freeze_sha256": FREEZE,
        "phase_c_python": lock["python"],
        "reference_versions": {n: lock["packages"][n] for n in REFS.values()},
        "historical_population": len(rows),
        "cases": cases,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("unified", type=Path)
    parser.add_argument("operations", type=Path)
    args = parser.parse_args()
    print(json.dumps(inventory(args.unified, args.operations), indent=2))
