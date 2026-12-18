"""Orchestrate the mcp E1 contract: start the shared reference server, run
both clients, compare structurally, write results/semantic_pair_audit.csv in
the same schema as e1/results/semantic_pair_audit.csv. See CONTRACT.md.
"""

from __future__ import annotations

import csv
import json
import os
import socket
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from snap import fingerprint_hash, snap_generic  # noqa: E402


def free_port() -> int:
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


def run_json_lines(cmd: list[str]) -> list[dict]:
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    if proc.returncode != 0:
        return [{"pair_id": None, "ok": False, "payload": None, "error": f"subprocess failed rc={proc.returncode}: {proc.stderr[-2000:]}"}]
    out = []
    for line in proc.stdout.splitlines():
        line = line.strip()
        if line:
            out.append(json.loads(line))
    return out


def main() -> None:
    port = free_port()
    url = f"http://127.0.0.1:{port}/mcp"
    server = subprocess.Popen(
        [sys.executable, os.path.join(HERE, "server.py"), str(port)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        time.sleep(1.5)
        zd_results = {r["pair_id"]: r for r in run_json_lines([sys.executable, os.path.join(HERE, "run_zerodep.py"), url])}
        ref_results = {r["pair_id"]: r for r in run_json_lines([sys.executable, os.path.join(HERE, "run_reference.py"), url])}
    finally:
        server.terminate()
        try:
            server.wait(timeout=5)
        except subprocess.TimeoutExpired:
            server.kill()

    pair_ids = ["mcp/TestInitialize", "mcp/TestListTools", "mcp/TestCallTool"]
    rows = []
    for pair_id in pair_ids:
        zd = zd_results.get(pair_id)
        ref = ref_results.get(pair_id)
        row = {
            "pair_id": pair_id,
            "module": "mcp",
            "operation": pair_id.split("/", 1)[1],
            "historical_reference": "mcp",
            "source_commit": "n/a (new contract, no historical population)",
            "reference_version": "mcp==2.3.0",
            "comparator_id": "mcp-serialized-object-v1",
            "comparator_justification": (
                "Typed structural equality of serialized protocol objects "
                "(to_dict() vs model_dump(mode='json')); JSON-RPC id and "
                "mcp-session-id header excluded per CONTRACT.md."
            ),
            "result": None,
            "failure_detail": None,
            "reviewer": "automated (paper1_expansion/e1_mcp/run_pair.py)",
        }
        if zd is None or ref is None:
            row["result"] = "not_replayable"
            row["failure_detail"] = f"missing side: zerodep={zd is not None} reference={ref is not None}"
        elif not zd.get("ok") or not ref.get("ok"):
            row["result"] = "not_replayable"
            row["failure_detail"] = f"zerodep_error={zd.get('error')} reference_error={ref.get('error')}"
        else:
            zd_fp = fingerprint_hash(zd["payload"])
            ref_fp = fingerprint_hash(ref["payload"])
            if zd_fp == ref_fp:
                row["result"] = "equivalent"
            else:
                row["result"] = "discrepant"
                row["failure_detail"] = (
                    f"zerodep={json.dumps(snap_generic(zd['payload']))[:1500]} "
                    f"reference={json.dumps(snap_generic(ref['payload']))[:1500]}"
                )
        rows.append(row)

    out_dir = os.path.join(HERE, "results")
    os.makedirs(out_dir, exist_ok=True)
    fieldnames = [
        "pair_id", "module", "operation", "historical_reference", "source_commit",
        "reference_version", "comparator_id", "comparator_justification",
        "result", "failure_detail", "reviewer",
    ]
    with open(os.path.join(out_dir, "semantic_pair_audit.csv"), "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    for row in rows:
        print(f"{row['pair_id']}: {row['result']}" + (f"  ({row['failure_detail'][:200]})" if row["failure_detail"] else ""))


if __name__ == "__main__":
    main()
