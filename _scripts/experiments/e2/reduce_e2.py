"""Verify the entire E2 run, then write per-process records and paired verdicts."""

import argparse
import csv
import json
import random
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from e2_common import (
    HERE,
    VARIANTS,
    cases,
    load,
    require,
    sha,
    verified_stats,
    verify_evidence,
    verify_freeze,
)

LOCK = "c420bbc649b07e2d85c019e8acc2b619c83fbe5b4ca8ee18e2e27596347ab4b2"


def _bin(r):
    return "Faster" if r > 2 else "Slower" if r < 0.5 else "Parity"


def _gate(path):
    g = load(path)
    c = g["context"]
    require(
        g["ok"] is True
        and g["original_exit"] == 0
        and c["host"] == "monolith"
        and 0 <= g["cpu_busy"] <= 0.05
        and g["gpu"]
        and all(0 <= v <= 5 for v in g["gpu"]),
        "invalid gate: " + str(path),
    )
    require(
        any(x.get("scaling_cur_freq") for x in c["policies"].values())
        and (
            any(x.get("temp") for x in c["thermal"].values())
            or any(c["hwmon_temperatures"].values())
        ),
        "missing host telemetry",
    )


def reduce_run(root):
    manifest = load(root / "run.json")
    freeze = verify_freeze()
    inventory = load(HERE / "cases.json")
    require(
        manifest["status"] == "complete"
        and manifest["host"] == "monolith"
        and manifest["e2_freeze"] == freeze
        and manifest["phase_c_freeze"] == inventory["phase_c_freeze_sha256"]
        and manifest["lock"] == LOCK,
        "run identity or lock mismatch",
    )
    gates = manifest["initial_gates"]
    require(
        set(gates) == {f"gate-initial-{i}.json" for i in (1, 2, 3)},
        "missing initial gate",
    )
    for p, h in gates.items():
        require(sha(root / p) == h, "initial gate checksum")
        _gate(root / p)
    selected = cases()
    for repeat in (1, 2, 3):
        order_path = root / f"order-{repeat}.json"
        expected_order = list(range(len(selected)))
        random.Random(46271 + repeat).shuffle(expected_order)
        require(
            manifest["orders"][order_path.name] == sha(order_path)
            and load(order_path) == expected_order,
            "invalid execution order",
        )
    expected = {
        f"{repeat}-{idx:02}/complete.json"
        for repeat in (1, 2, 3)
        for idx in range(len(selected))
    }
    require(set(manifest["accepted"]) == expected, "incomplete three-round manifest")
    records = []
    cells = {}
    for repeat in (1, 2, 3):
        for idx, c in enumerate(selected):
            m, op = c["module"], c["operation"]
            rel = f"{repeat}-{idx:02}/complete.json"
            p = root / rel
            require(sha(p) == manifest["accepted"][rel], "block checksum: " + rel)
            b = load(p)
            folder = p.parent
            require(
                (m, op, repeat) == (b["module"], b["operation"], b["repeat"]),
                "wrong case identity",
            )
            vs = list(VARIANTS[m])
            random.Random(f"46271/{repeat}/{m}/{op}").shuffle(vs)
            require(
                vs == b["variant_order"] and set(vs) == set(b["reasons"]),
                "variant set changed",
            )
            seen = {
                str(f.relative_to(folder))
                for f in folder.rglob("*")
                if f.is_file() and f != p
            }
            require(seen == set(b["artifacts"]), "artifact set changed: " + rel)
            for name in seen:
                require(
                    sha(folder / name) == b["artifacts"][name],
                    "artifact digest: " + name,
                )
            _gate(folder / "gate-before.json")
            _gate(folder / "gate-after.json")
            for v in vs:
                out = folder / v
                req = load(out / "request.json")
                require(
                    req
                    == {"module": m, "operation": op, "variant": v, "repeat": repeat},
                    "wrong worker request",
                )
                check = load(out / "check.json")
                reason = b["reasons"][v]
                require(
                    check["status"] in ("eligible", "ineligible"),
                    "invalid check status",
                )
                row = {
                    **req,
                    "historical_bin": c["historical_bin"],
                    "historical_ratio": c["historical_ratio"],
                    "run_id": manifest["run_id"],
                    "attempt": str(out.relative_to(root)),
                    "host": manifest["host"],
                    "complete_manifest": rel,
                    "manifest_sha256": sha(p),
                    "e2_freeze": freeze,
                    "phase_c_freeze": manifest["phase_c_freeze"],
                    "lock": LOCK,
                    "status": "ineligible" if reason is not None else "measured",
                    "reason": reason,
                    "contract_precheck": check,
                    "seconds": None,
                }
                if reason is None:
                    require(
                        check["status"] == "eligible"
                        and not (out / "rejected.json").exists(),
                        "accepted ineligible worker",
                    )
                    be = load(out / "before.json")
                    af = load(out / "after.json")
                    ev = verify_evidence(check["meta"])
                    require(
                        verify_evidence(be) == ev == verify_evidence(af),
                        "worker contract changed",
                    )
                    _gate(out / "gate-before.json")
                    _gate(out / "gate-after.json")
                    wk = load(out / "worker.json")
                    require(
                        wk["pid"] != check["pid"], "timing and precheck share process"
                    )
                    raw = out / "runtime.json"
                    row.update(
                        seconds=verified_stats(load(raw)),
                        before=be,
                        after=af,
                        worker=wk,
                        raw=str(raw.relative_to(root)),
                        raw_sha256=sha(raw),
                        gate_files=[
                            str((out / f"gate-{part}.json").relative_to(root))
                            for part in ("before", "after")
                        ],
                    )
                else:
                    require(
                        isinstance(reason, str) and reason.strip(),
                        "missing ineligibility reason",
                    )
                records.append(row)
                cells.setdefault((m, op, v), []).append(row)
    table = []
    for c in inventory["cases"]:
        m, op = c["module"], c["operation"]
        vs = VARIANTS[m]
        contrasts = (
            [("vendor", v) for v in vs[1:] if v != "setup"]
            if m != "aes"
            else [(v, "pycryptodome") for v in vs[1:]]
        )
        for vendor, reference in contrasts:
            line = {
                "module": m,
                "operation": op,
                "vendor_variant": vendor,
                "reference_variant": reference,
                "interpretation": (
                    "GET lifecycle analogue"
                    if m == "httpclient" and c["in_scope"]
                    else "outside GET lifecycle study"
                    if m == "httpclient"
                    else "same archived operation endpoint; prospective variant"
                ),
                "historical_ratio": c["historical_ratio"],
                "historical_bin": c["historical_bin"],
                "status": "out_of_scope",
                "vendor_seconds": None,
                "reference_seconds": None,
                "ratio": None,
                "bin": None,
                "changed": None,
                "reason": "outside direct GET lifecycle study",
            }
            if c["in_scope"]:
                a, b = (cells[m, op, v] for v in (vendor, reference))
                reasons = [r["reason"] for r in a + b if r["status"] != "measured"]
                line.update(
                    status="ineligible", reason="; ".join(dict.fromkeys(reasons))
                )
                if not reasons:
                    require(
                        len(a) == len(b) == 3
                        and len({verify_evidence(x["before"]) for x in a + b}) == 1,
                        "different fixtures/results/contracts across processes",
                    )
                    vm, rm = (
                        statistics.mean(x["seconds"] for x in arr) for arr in (a, b)
                    )
                    ratio = rm / vm
                    line.update(
                        status="measured",
                        vendor_seconds=vm,
                        reference_seconds=rm,
                        ratio=ratio,
                        bin=_bin(ratio),
                        changed=_bin(ratio) != c["historical_bin"],
                        reason="",
                    )
            table.append(line)
    return records, table


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    records, table = reduce_run(args.run)
    args.out.mkdir(exist_ok=False)
    (args.out / "reference_sensitivity.jsonl").write_text(
        "".join(json.dumps(r, allow_nan=False) + "\n" for r in records)
    )
    with (args.out / "verdict_changes.csv").open("x", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(table[0]))
        w.writeheader()
        w.writerows(table)
    groups = {}
    for row in table:
        group = groups.setdefault(
            "/".join(row[k] for k in ("module", "vendor_variant", "reference_variant")),
            {"eligible": 0, "changed": 0, "ineligible": 0, "out_of_scope": 0},
        )
        if row["status"] == "measured":
            group["eligible"] += 1
            group["changed"] += int(row["changed"])
        else:
            group[row["status"]] += 1
    (args.out / "denominators.json").write_text(json.dumps(groups, indent=2) + "\n")
