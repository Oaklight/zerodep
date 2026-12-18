"""Synthetic integrity tests only: no measurements and no persisted study outputs."""

import random
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reduce_e2 as mod
from e2_common import HERE, load, save, sha


def main():
    sample = {
        "module": "yaml",
        "operation": "synthetic",
        "historical_ratio": 2.1,
        "historical_bin": "Faster",
        "in_scope": True,
    }
    freeze = mod.verify_freeze()
    meta = {
        "fixture_hash": "a" * 64,
        "result_hash": "b" * 64,
        "contract_id": "synthetic",
        "origins": ["synthetic"],
    }
    gate = {
        "ok": True,
        "policy": "E2-CPU-v1",
        "ticks": [[0, 0], [100, 99]],
        "interval_ns": 1_000_000_000,
        "tick_hz": 100,
        "miners": [{"before": 2, "after": 3, "delta": 1}],
        "competitors": [],
        "cpu_busy": 0.01,
        "gpu_info": {"values": "100"},
        "context": {
            "host": "monolith",
            "affinity": [0],
            "load_1_5_15": [0, 0, 0],
            "policies": {"p": {"scaling_cur_freq": 1}},
            "thermal": {"z": {"temp": 1}},
        },
    }
    from cpu_gate import admissible

    assert admissible(gate)
    assert not admissible({**gate, "cpu_busy": 0.06, "ticks": [[0, 0], [100, 94]]})
    assert not admissible({**gate, "competitors": [{"pid": 42, "name": "stress"}]})
    assert not admissible(
        {**gate, "miners": [{"before": None, "after": 3, "delta": None}]}
    )
    with tempfile.TemporaryDirectory() as tmp:
        r = Path(tmp)
        orders = {}
        accepted = {}
        initial = {}
        for i in [1, 2, 3]:
            p = r / f"gate-initial-{i}.json"
            save(p, gate)
            initial[p.name] = sha(p)
            opath = r / f"order-{i}.json"
            save(opath, [0])
            orders[opath.name] = sha(opath)
            root = r / f"{i}-00"
            root.mkdir()
            save(root / "gate-before.json", gate)
            save(root / "gate-after.json", gate)
            vs = ["vendor", "safe", "c-safe"]
            random.Random(f"46271/{i}/yaml/synthetic").shuffle(vs)
            reasons = {v: None for v in vs}
            reasons["c-safe"] = "synthetic failure"
            for v in vs:
                out = root / v
                out.mkdir()
                save(
                    out / "request.json",
                    {
                        "module": "yaml",
                        "operation": "synthetic",
                        "variant": v,
                        "repeat": i,
                    },
                )
                if reasons[v]:
                    save(
                        out / "check.json",
                        {"status": "ineligible", "reason": reasons[v]},
                    )
                    continue
                for name in ("gate-before", "gate-after"):
                    save(out / (name + ".json"), gate)
                for name in ("before", "after"):
                    save(out / (name + ".json"), meta)
                save(out / "worker.json", {"pid": 2})
                save(out / "check.json", {"status": "eligible", "meta": meta, "pid": 1})
                vtime = 1 if v == "vendor" else 2
                save(
                    out / "runtime.json",
                    {
                        "benchmarks": [
                            {
                                "name": "test_variant",
                                "stats": {
                                    "iterations": 1,
                                    "rounds": 5,
                                    "mean": vtime,
                                    "data": [vtime] * 5,
                                },
                            }
                        ]
                    },
                )
            checksum = {str(p.relative_to(root)): sha(p) for p in root.rglob("*.json")}
            save(
                root / "complete.json",
                {
                    "module": "yaml",
                    "operation": "synthetic",
                    "repeat": i,
                    "variant_order": vs,
                    "reasons": reasons,
                    "artifacts": checksum,
                },
            )
            accepted[str((root / "complete.json").relative_to(r))] = sha(
                root / "complete.json"
            )
        inv = {**load(HERE / "cases.json"), "cases": [sample]}
        save(
            r / "run.json",
            {
                "status": "complete",
                "host": "monolith",
                "e2_freeze": freeze,
                "phase_c_freeze": inv["phase_c_freeze_sha256"],
                "run_id": "synthetic",
                "lock": mod.LOCK,
                "initial_gates": initial,
                "accepted": accepted,
                "orders": orders,
            },
        )
        with (
            patch.object(mod, "cases", return_value=[sample]),
            patch.object(
                mod,
                "load",
                side_effect=lambda p: inv if p == HERE / "cases.json" else load(p),
            ),
        ):
            rows, table = mod.reduce_run(r)
            assert (
                len(rows) == 9
                and len(table) == 2
                and table[0]["ratio"] == 2
                and table[0]["bin"] == "Parity"
                and table[0]["changed"]
                and table[1]["status"] == "ineligible"
            )
            (r / "1-00/vendor/runtime.json").write_text("{}")
            try:
                mod.reduce_run(r)
            except ValueError as exc:
                assert "artifact digest" in str(exc)
            else:
                raise ValueError("accepted altered synthetic samples")
    print("Synthetic aggregation, exclusion and tamper checks passed.")


if __name__ == "__main__":
    main()
