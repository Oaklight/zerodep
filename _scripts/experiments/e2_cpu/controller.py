"""Gate the host, check the contracts and run independent worker processes."""

import argparse
import fcntl
import os
import random
import socket
import subprocess as sp
import sys
import time
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cpu_gate import observe
from e2_common import (
    HERE,
    PHASE,
    VARIANTS,
    cases,
    load,
    require,
    save,
    sha,
    verified_stats,
    verify_evidence,
    verify_freeze,
)

PY = PHASE / "work/env/bin/python"


def gate(root, label):
    record = observe(label)
    path = root / f"gate-{label}.json"
    save(path, record)
    require(record["ok"], f"CPU gate failed: {path}")
    return path.name


def _child(argv, dest, log, env=None):
    with (dest / log).open("x") as stream:
        return sp.run(
            argv, cwd=dest, env=env, stdout=stream, stderr=sp.STDOUT, timeout=1800
        ).returncode


def _block(run, idx, repeat, case):
    m, op = case["module"], case["operation"]
    root = run / f"{repeat}-{idx:02}"
    root.mkdir()
    gate(root, "before")
    states = {}
    eligible = {}
    variants = list(VARIANTS[m])
    random.Random(f"46271/{repeat}/{m}/{op}").shuffle(variants)
    for variant in variants:
        out = root / variant
        out.mkdir()
        req = {"module": m, "operation": op, "variant": variant, "repeat": repeat}
        save(out / "request.json", req)
        env = dict(os.environ, E2_REQUEST=str(out / "request.json"), E2_OUT=str(out))
        require(
            not _child(
                [PY, "-sPB", HERE / "validate_worker.py"], out, "precheck.log", env
            ),
            f"precheck failed: {out}",
        )
        chk = load(out / "check.json")
        states[variant] = chk.get("reason") if chk["status"] == "ineligible" else None
        if not states[variant]:
            eligible[variant] = verify_evidence(chk["meta"])
    # Keep the public AES contrast if only the forced path fails.
    base = VARIANTS[m][0]
    for v in variants:
        if v not in eligible:
            continue
        if base not in eligible:
            states[v] = f"{base} failed contract"
        elif eligible[v] != eligible[base] and not (
            m == "jsonschema" and v == "setup" and eligible[v][:2] == eligible[base][:2]
        ):
            states[v] = (
                "consumer output, fixture, or contract differs from comparison anchor"
            )
    for v in variants:
        if states[v] is not None:
            continue
        out = root / v
        env = dict(os.environ, E2_REQUEST=str(out / "request.json"), E2_OUT=str(out))
        gate(out, "before")
        cmd = [
            PY,
            "-sPB",
            "-m",
            "pytest",
            "-c",
            "/dev/null",
            "-p",
            "pytest_benchmark.plugin",
            "-p",
            "no:cacheprovider",
            "-q",
            "--benchmark-only",
            "--benchmark-min-rounds=5",
            "--benchmark-max-time=1",
            "--benchmark-save-data",
            f"--benchmark-json={out}/runtime.json",
            str(HERE / "worker.py") + "::test_variant",
        ]
        rc = _child(cmd, out, "worker.log", env)
        gate(out, "after")
        if rc and (out / "rejected.json").exists() and rc == 1:
            states[v] = load(out / "rejected.json")["reason"]
        else:
            require(rc == 0, f"timing worker failed: {out}")
            verified_stats(load(out / "runtime.json"))
    gate(root, "after")
    checksums = {
        str(p.relative_to(root)): sha(p) for p in sorted(root.rglob("*")) if p.is_file()
    }
    save(
        root / "complete.json",
        {
            "module": m,
            "operation": op,
            "repeat": repeat,
            "variant_order": variants,
            "reasons": states,
            "artifacts": checksums,
        },
    )
    return str((root / "complete.json").relative_to(run))


def execute(run):
    require(
        socket.gethostname() == "monolith"
        and Path(sys.prefix) == PHASE / "work/env"
        and os.environ.get("PHASE_SANDBOX") == "1"
        and os.stat("/proc/self/ns/net").st_ino != int(os.environ["HOST_NET_INO"]),
        "use isolated launch_e2.sh",
    )
    root = PHASE / "work/e2-cpu-runs"
    require(run.resolve().parent == root.resolve(), "wrong run location")
    require(run.is_dir() and not (run / "run.json").exists(), "new run required")
    # Share Phase C's exclusive whole-study lock; never compete with its launcher.
    with (PHASE / "work/launch.lock").open("a") as guard:
        fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
        start = time.time_ns()
        freeze = verify_freeze()
        require(
            sha(PHASE / "FREEZE.sha256")
            == load(HERE / "cases.json")["phase_c_freeze_sha256"],
            "Phase C freeze changed",
        )
        for i in range(3):
            gate(run, f"initial-{i + 1}")
            time.sleep(3)
        require(
            not _child([PY, "-IB", PHASE / "prepare.py"], run, "prepare.log"),
            "environment lock check failed",
        )
        require(
            not _child(
                [PY, "-IB", PHASE / "phase.py", "check"], run, "eligibility.log"
            ),
            "eligibility collection failed",
        )
        require(
            load(PHASE / "work/check.json") == load(PHASE / "eligibility.json"),
            "import eligibility changed",
        )
        accepted = {}
        inputs = cases()
        orders = {}
        for repeat in (1, 2, 3):
            order = list(enumerate(inputs))
            random.Random(46271 + repeat).shuffle(order)
            sequence = []
            for idx, case in order:
                rel = _block(run, idx, repeat, case)
                accepted[rel] = sha(run / rel)
                sequence.append(idx)
            order_path = run / f"order-{repeat}.json"
            save(order_path, sequence)
            orders[order_path.name] = sha(order_path)
        save(
            run / "run.json",
            {
                "status": "complete",
                "start_ns": start,
                "host": socket.gethostname(),
                "run_id": run.name,
                "e2_freeze": freeze,
                "phase_c_freeze": sha(PHASE / "FREEZE.sha256"),
                "lock": sha(PHASE / "runtime-lock.json"),
                "accepted": accepted,
                "orders": orders,
                "initial_gates": {
                    p.name: sha(p) for p in run.glob("gate-initial-*.json")
                },
            },
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("run", type=Path)
    a = parser.parse_args()
    try:
        execute(a.run)
    except Exception:
        if a.run.is_dir() and not (a.run / "failure.txt").exists():
            with (a.run / "failure.txt").open("x") as f:
                traceback.print_exc(file=f)
        raise
