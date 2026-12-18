"""Build the E1 remaining-cohort ledger without changing historical records."""

import argparse
import csv
import hashlib
from collections import Counter
from pathlib import Path

REV = "4e731c6b0481b6a36e74ea8baeb0343d38a2b836"
OPS_SHA = "90696cfe28d013ebe984e6899e642f99c6c585aa344e3b998fd82fcb47009da2"
INPUT_NAMES = ("operations.csv", "nodes.csv", "modules.csv", "provenance.json")
RESULTS = ("equivalent", "discrepant", "unverified", "not_replayable")
OBS = (
    "output_type",
    "exception",
    "state_mutation",
    "io_effects",
    "nondeterministic_fields",
    "import_identity",
    "fixture",
    "original_output_check",
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_csv(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument(
        "--original", type=Path, help="Original E1 semantic_pair_audit.csv"
    )
    args = parser.parse_args()
    if sha(args.archive / "operations.csv") != OPS_SHA:
        raise SystemExit("immutable operations digest mismatch")
    ops = read_csv(args.archive / "operations.csv")
    nodes = {r["node"]: r for r in read_csv(args.archive / "nodes.csv")}
    modules = {r["module"]: r for r in read_csv(args.archive / "modules.csv")}
    done = set()
    if args.original:
        for r in read_csv(args.original):
            if r["result"] != "unverified":
                done.add((r["zd_node"], r["ref_node"]))
    remaining = [r for r in ops if (r["zd_node"], r["ref_node"]) not in done]
    if len(remaining) != 258:
        raise SystemExit(f"expected 258 remaining pairs, found {len(remaining)}")
    args.output.mkdir(parents=True, exist_ok=True)
    rows = []
    for op in remaining:
        mod, name, ref = (op[k] for k in ("module", "operation", "reference"))
        a, b = (nodes[op[k]] for k in ("zd_node", "ref_node"))
        rows.append(
            {
                "pair_id": f"{mod}/{name}",
                "module": mod,
                "operation": name,
                "historical_reference": ref,
                "source_commit": REV,
                "reference_version": "",
                "fixture_hash": "",
                "comparator_id": "",
                "comparator_justification": "",
                "result": "unverified",
                "failure_detail": "Pending fixture-specific comparator and independently identified reference installation.",
                "artifacts": str(args.archive),
                "reviewer": "E1 remaining inventory",
                **dict.fromkeys(OBS, "not assessed"),
                "historical_regime": modules[mod]["regime"],
                "historical_bin": op["bin"],
                "zd_node": a["node"],
                "ref_node": b["node"],
                "zd_timed_call": a["timed_call"],
                "ref_timed_call": b["timed_call"],
                "zd_source_line": a["source_line"],
                "ref_source_line": b["source_line"],
                "workload_note": op["note"],
            }
        )
    if len({r["pair_id"] for r in rows}) != 258:
        raise SystemExit("duplicate remaining key")
    out = args.output / "remaining_pair_audit.csv"
    with out.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    with (args.output / "summary.csv").open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["historical_module_regime", "remaining_pairs", *RESULTS])
        for regime in ("Faster", "Parity", "Slower", "Mixed", "All"):
            selected = [r for r in rows if regime in ("All", r["historical_regime"])]
            counts = Counter(r["result"] for r in selected)
            writer.writerow([regime, len(selected), *(counts[k] for k in RESULTS)])
    print(f"Wrote {len(rows)} rows to {out}")


if __name__ == "__main__":
    main()
# noqa: E501

# ruff: noqa: E501
