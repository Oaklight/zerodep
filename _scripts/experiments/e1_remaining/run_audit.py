"""Run fresh-process untimed captures and write the E1 remaining ledger."""

import argparse
import csv
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
REV = "4e731c6b0481b6a36e74ea8baeb0343d38a2b836"
CONTRACTS = {
    "diff": (
        "diff-unidiff-patch-structure-v1",
        "Typed structural comparison of parsed patch objects; ignore patch implementation class identity.",
    ),
    "dotenv": ("dotenv-mapping-v1", "Typed mapping equality of dotenv parse outputs."),
    "frontmatter": (
        "frontmatter-document-v1",
        "Typed metadata and body equality; serialization compared by UTF-8 bytes when both return text.",
    ),
    "jsonx": (
        "jsonx-json-tree-v1",
        "Typed JSON-compatible mapping/list equality, preserving scalar types.",
    ),
    "cache": (
        "cache-public-operation-v1",
        "Typed return values and observable arguments for cache operations; exceptions agree only as observed failures.",
    ),
    "validate": (
        "validation-result-v1",
        "Typed validation return values and exceptions for the frozen schemas/instances.",
    ),
    "markdown": (
        "markdown-render-v1",
        "Exact UTF-8 text of rendered HTML for the frozen inputs.",
    ),
    "protobuf": (
        "protobuf-exact-wire-v1",
        "Exact encoded wire bytes and decoded typed fields for the frozen messages.",
    ),
    "png": (
        "png-image-equivalence-v1",
        "Exact decoded pixels or encoded PNG bytes as specified by the historical benchmark call.",
    ),
    "qr": (
        "qr-matrix-equivalence-v1",
        "Exact QR matrix/version semantics for the frozen inputs.",
    ),
    "soup": (
        "html-tree-equivalence-v1",
        "Exact returned HTML/text or typed parse/select results for the frozen inputs.",
    ),
    "aes": (
        "aes-exact-bytes-v1",
        "Exact ciphertext/tag/plaintext bytes for the frozen AES operation.",
    ),
    "config": (
        "config-public-lookup-v1",
        "Typed values returned by the frozen config lookup/cast calls; concrete Config class identity ignored.",
    ),
    "sse": (
        "sse-event-stream-v1",
        "Typed event sequence semantics for the frozen line streams; concrete event class identity ignored.",
    ),
    "structlog": (
        "structlog-output-v1",
        "Exact rendered log output text and typed captured output for the frozen logger calls.",
    ),
    "jsonschema": (
        "json-schema-validation-v1",
        "Typed validation result / declared validation exception for frozen schemas and instances.",
    ),
    "readability": (
        "readability-output-v1",
        "Exact extracted HTML/text or readability boolean for frozen fixture inputs.",
    ),
    "websocket": (
        "websocket-proto-v1",
        "Exact framed message semantics and bounded state observable for frozen websocket scenarios.",
    ),
}


def _last(side):
    if not isinstance(side, dict):
        return {}
    calls = side.get("calls")
    if not isinstance(calls, list) or not calls:
        return {}
    return calls[-1] if isinstance(calls[-1], dict) else {}


def _judge(sides):
    if any(set(s) == {"node", "harness_error"} or s.get("load_error") for s in sides):
        return "unverified", "fresh-process harness/load failure: " + json.dumps(sides)[
            :700
        ]
    z, r = sides
    z = z if isinstance(z, dict) else {}
    r = r if isinstance(r, dict) else {}
    if z.get("exception") or r.get("exception"):
        if z.get("exception") == r.get("exception"):
            return (
                "unverified",
                "both sides raised; exception equality is not a success contract",
            )
        return (
            "discrepant",
            f"zero-side={z.get('exception')} reference-side={r.get('exception')}",
        )
    zc, rc = _last(z), _last(r)
    same = (
        zc.get("out") == rc.get("out")
        and zc.get("before") == zc.get("after")
        and rc.get("before") == rc.get("after")
    )
    result = "equivalent" if same else "discrepant"
    detail = (
        ""
        if same
        else f"output/state differs; zero={zc.get('out')} reference={rc.get('out')}"
    )
    if result == "equivalent" and (
        z.get("stdout") or z.get("stderr") or r.get("stdout") or r.get("stderr")
    ):
        return (
            "unverified",
            "console output observed; consumer contract not established",
        )
    return result, detail


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("archive", type=Path)
    ap.add_argument("source_dir", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("modules", nargs="*")
    a = ap.parse_args()
    # Preserve immutable selection: derive remaining from archived immutable files.
    # Existing original ledger is copied into worktree artifacts by caller.
    original_path = HERE / "artifacts" / "semantic_pair_audit.csv"
    original = list(csv.DictReader(original_path.open()))
    done = {r["zd_node"] for r in original if r["result"] != "unverified"}
    remaining = [
        r
        for r in csv.DictReader((a.archive / "operations.csv").open())
        if r["zd_node"] not in done
    ]
    selected = [r for r in remaining if not a.modules or r["module"] in a.modules]
    a.out.mkdir(parents=True, exist_ok=True)
    rows, raw = [], []
    for op in selected:
        mod = op["module"]
        if mod not in CONTRACTS:
            continue
        sides = []
        for node in (op["zd_node"], op["ref_node"]):
            proc = subprocess.run(
                [
                    sys.executable,
                    "-IB",
                    str(HERE / "worker.py"),
                    mod,
                    str(a.source_dir),
                    node,
                    op["reference"],
                ],
                capture_output=True,
                text=True,
                timeout=180,
            )
            if proc.returncode or not proc.stdout.strip():
                sides.append(
                    {"node": node, "harness_error": (proc.stderr or proc.stdout)[-800:]}
                )
                continue
            sides.append(json.loads(proc.stdout.splitlines()[-1]))
        contract, why = CONTRACTS[mod]
        result, detail = _judge(sides)
        typed_sides: list[dict] = [s if isinstance(s, dict) else {} for s in sides]
        rows.append(
            {
                "zd_node": op["zd_node"],
                "ref_node": op["ref_node"],
                "result": result,
                "failure_detail": detail,
                "comparator_id": contract,
                "comparator_justification": why,
                "artifacts": (
                    str((a.out / "raw.jsonl").resolve().relative_to(HERE))
                    if (a.out / "raw.jsonl").resolve().is_relative_to(HERE)
                    else "artifacts/replays/<batch>/raw.jsonl"
                ),
                "reviewer": "automated E1 remaining capture; no independent human review",
                "output_type": " / ".join(
                    str(_last(s).get("out_type", "none")) for s in typed_sides
                ),
                "exception": json.dumps([s.get("exception") for s in typed_sides]),
                "state_mutation": "compared captured argument snapshots",
                "io_effects": "captured stdout/stderr; no filesystem/network audit",
                "nondeterministic_fields": "none excluded",
                "import_identity": json.dumps(
                    [_last(s).get("origin") for s in typed_sides]
                ),
                "fixture": "historical benchmark fixture captured by fresh worker",
                "original_output_check": "none in historical timed method; new replay comparison",
            }
        )
        raw.append({"operation": op["operation"], "module": mod, "sides": sides})
    with (a.out / "raw.jsonl").open("w") as stream:
        for x in raw:
            stream.write(json.dumps(x, ensure_ascii=False) + "\n")
    with (a.out / "rows.csv").open("w", newline="") as stream:
        fields = list(rows[0]) if rows else ["zd_node", "ref_node", "result"]
        w = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(Counter(r["result"] for r in rows), len(rows))


if __name__ == "__main__":
    main()
# noqa: E501

# ruff: noqa: E501
