"""Join the frozen historical selection to independently produced E1 replay rows."""

import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
REV = "4e731c6b0481b6a36e74ea8baeb0343d38a2b836"
INPUTS = {
    "operations.csv":
        "90696cfe28d013ebe984e6899e642f99c6c585aa344e3b998fd82fcb47009da2",
    "nodes.csv": "9449a1d532627507ecd5ba11b1fd91da708f2f68240dfbf9c40e1e4cea17f4d3",
    "modules.csv": "4c6c5f1513a5b8c1ee8b3618acbde9d439ce576c24e61a7753eb81ff939d83bd",
    "provenance.json":
        "be24fc6841776dea573e764d6693e14d6b376dc581aa23f6be5250a84d50c586",
}
RESULTS = ["equivalent", "discrepant", "unverified", "not_replayable"]
OBSERVATIONS = [
    "output_type",
    "exception",
    "state_mutation",
    "io_effects",
    "nondeterministic_fields",
    "import_identity",
    "fixture",
    "original_output_check",
]
REPLAY_FIELDS = [
    "result",
    "failure_detail",
    "fixture_hash",
    "comparator_id",
    "comparator_justification",
    "artifacts",
    "reviewer",
    *OBSERVATIONS,
]


def _csv(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


def _versions():
    data = (HERE / "release_install_excerpt.txt").read_bytes()
    if (
        hashlib.sha256(data).hexdigest()
        != "b49e9d391f7c029e59b884ab4fa911e73c48ca6f00f214ea83a7f480a9f09f66"
    ):
        raise ValueError("Release job installation evidence changed")
    versions = {}
    for line in data.decode("ascii").splitlines():
        if " Successfully installed " in line:
            for spec in line.split(" Successfully installed ")[1].split():
                name, version = spec.rsplit("-", 1)
                versions[name.lower()] = version
    return versions


def build(archive, overlays):
    for name, expected in INPUTS.items():
        if hashlib.sha256((archive / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Historical input digest mismatch: {name}")
    ops = _csv(archive / "operations.csv")
    modules = {r["module"]: r for r in _csv(archive / "modules.csv")}
    nodes = {r["node"]: r for r in _csv(archive / "nodes.csv")}
    provenance = json.loads((archive / "provenance.json").read_text())
    if provenance["source_commit"] != REV or len(ops) != 301:
        raise ValueError("Wrong historical selection")
    versions = _versions()
    keyed = {}
    for path in overlays:
        for r in _csv(path):
            key = (r["zd_node"], r["ref_node"])
            if key in keyed or r["result"] not in RESULTS:
                raise ValueError(f"Duplicate or invalid replay row: {key}")
            if r["result"] in RESULTS[:2] and not all(
                r.get(f)
                for f in (
                    "artifacts",
                    "comparator_id",
                    "fixture_hash",
                    "comparator_justification",
                )
            ):
                raise ValueError(f"Incomplete replay evidence: {key}")
            keyed[key] = r
    rows = []
    for op in ops:
        mod, name, ref = (op[k] for k in ("module", "operation", "reference"))
        version = versions[ref.lower()]
        evidence = "release job 150877306290: release_install_excerpt.txt"
        if ref == "toon-format":
            evidence += " (VCS commit 91413d1499c3d87496a932459aaa1cf9fc76c7f5)"
        a, b = (nodes[op[k]] for k in ["zd_node", "ref_node"])
        row = dict(
            pair_id=f"{mod}/{name}",
            module=mod,
            operation=name,
            historical_reference=ref,
            source_commit=REV,
            reference_version=version,
            version_evidence=evidence,
            historical_regime=modules[mod]["regime"],
            historical_bin=op["bin"],
            zd_node=a["node"],
            ref_node=b["node"],
            zd_timed_call=a["timed_call"],
            ref_timed_call=b["timed_call"],
            zd_source_line=a["source_line"],
            ref_source_line=b["source_line"],
            historical_params=a["params"],
            workload_note=op["note"],
            fixture_hash="",
            comparator_id="",
            comparator_justification="",
            result="unverified",
            failure_detail="Pair-specific contract and replay pending.",
            artifacts="paper:arxiv/runtime_evidence/operations.csv;nodes.csv",
            reviewer="E1 inventory only",
        )
        row.update(dict.fromkeys(OBSERVATIONS, "not assessed"))
        replay = keyed.pop((a["node"], b["node"]), None)
        if replay:
            if not version and replay["result"] in RESULTS[:2]:
                raise ValueError(f"Replay without fixed version: {name}")
            row.update({k: replay[k] for k in REPLAY_FIELDS if k in replay})
        rows.append(row)
    if keyed or len({r["pair_id"] for r in rows}) != 301:
        raise ValueError("Unmatched replay or duplicated historical pair")
    return rows, modules


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "archive", type=Path, help="zerodep-paper/arxiv/runtime_evidence"
    )
    parser.add_argument("output", type=Path, help="New output directory")
    parser.add_argument(
        "overlays", type=Path, nargs="*", help="Reviewed replay rows.csv files"
    )
    args = parser.parse_args()
    rows, modules = build(args.archive, args.overlays)
    args.output.mkdir(parents=True, exist_ok=False)
    with (args.output / "semantic_pair_audit.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    with (args.output / "summary.csv").open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(
            [
                "historical_module_regime",
                "historical_modules",
                "historical_pairs",
                *RESULTS,
            ]
        )
        for regime in ["Faster", "Parity", "Slower", "Mixed", "Unpaired", "All"]:
            case = [r for r in rows if regime in (r["historical_regime"], "All")]
            n = sum(regime in ("All", m["regime"]) for m in modules.values())
            counts = Counter(r["result"] for r in case)
            writer.writerow([regime, n, len(case), *(counts[k] for k in RESULTS)])


if __name__ == "__main__":
    main()
