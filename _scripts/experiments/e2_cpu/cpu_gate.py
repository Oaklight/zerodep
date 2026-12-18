"""E2-CPU admission: procfs CPU deltas, competing CPU work and host context."""

import math
import os
import subprocess
import time
from pathlib import Path

from host_context import snapshot

POLICY = "E2-CPU-v1"


def _processes():
    miners = {}
    competitors = []
    for proc in Path("/proc").glob("[0-9]*"):
        try:
            stat = (proc / "stat").read_text()
            name = stat[stat.index("(") + 1 : stat.rindex(")")]
            fields = stat[stat.rindex(")") + 2 :].split()
            pid = int(proc.name)
            if name.lower().startswith(("srbminer", "xmrig")):
                miners[f"{pid}:{fields[19]}"] = {
                    "pid": pid,
                    "name": name,
                    "ticks": int(fields[11]) + int(fields[12]),
                }
                continue
            prefixes = ("pytest", "stress", "sysbench", "fio")
            known = name.lower().startswith(prefixes)
            if not known and name.startswith(("python", "bash", "sh", "make")):
                args = (proc / "cmdline").read_bytes().replace(b"\x00", b" ")
                known = any(
                    x in args
                    for x in (b"-m pytest", b"bench_all_repeats.sh", b"make benchmark")
                )
            if known:
                competitors.append({"pid": pid, "name": name})
        except (FileNotFoundError, ProcessLookupError):
            continue
    return miners, competitors


def _ticks():
    t = list(map(int, Path("/proc/stat").read_text().splitlines()[0].split()[1:9]))
    return [sum(t), t[3] + t[4]]


def admissible(g):
    c = g["context"]
    a, b = g["ticks"]
    total = b[0] - a[0]
    idle = b[1] - a[1]
    elapsed = g["interval_ns"]
    hz = g["tick_hz"]
    miners = g["miners"]
    return (
        g["policy"] == POLICY
        and c["host"] == "monolith"
        and elapsed >= 1_000_000_000
        and hz > 0
        and 0 <= idle <= total
        and total > 0
        and math.isclose(
            g["cpu_busy"], (total - idle) / total, rel_tol=1e-9, abs_tol=1e-12
        )
        and 0 <= g["cpu_busy"] <= 0.05
        and not g["competitors"]
        and bool(c["affinity"])
        and bool(c["load_1_5_15"])
        and any(x.get("scaling_cur_freq") for x in c["policies"].values())
        and (
            any(x.get("temp") for x in c["thermal"].values())
            or any(c["hwmon_temperatures"].values())
        )
        and all(
            x["before"] is not None
            and x["after"] is not None
            and x["after"] >= x["before"]
            and x["delta"] == x["after"] - x["before"]
            for x in miners
        )
    )


def observe(label):
    a, ca = _processes()
    before = _ticks()
    start = time.monotonic_ns()
    time.sleep(1)
    end = time.monotonic_ns()
    after = _ticks()
    b, cb = _processes()
    hz = os.sysconf("SC_CLK_TCK")
    ctx = snapshot()
    miners = []
    for key in sorted(a.keys() | b.keys()):
        first = a.get(key, {}).get("ticks")
        last = b.get(key, {}).get("ticks")
        miners.append(
            {
                "key": key,
                "name": (a.get(key) or b[key])["name"],
                "before": first,
                "after": last,
                "delta": None if first is None or last is None else last - first,
            }
        )
    try:
        g = subprocess.run(
            [
                "nvidia-smi",
                "--query-gpu=utilization.gpu",
                "--format=csv,noheader,nounits",
            ],
            capture_output=True,
            text=True,
            timeout=5,
        )
        gpu = {
            "returncode": g.returncode,
            "values": g.stdout.strip(),
            "error": g.stderr.strip(),
        }
    except (OSError, subprocess.TimeoutExpired) as exc:
        gpu = {"error": str(exc)}
    total = after[0] - before[0]
    busy = (total - after[1] + before[1]) / total if total > 0 else None
    rec = {
        "label": label,
        "policy": POLICY,
        "cpu_busy": busy,
        "ticks": [before, after],
        "tick_hz": hz,
        "interval_ns": end - start,
        "miners": miners,
        "competitors": ca + cb,
        "gpu_info": gpu,
        "context": ctx,
    }
    rec["ok"] = bool(admissible(rec))
    return rec
