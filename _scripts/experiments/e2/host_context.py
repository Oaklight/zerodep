"""Print a host context snapshot. This does not replace Phase C's idle gate."""

import json
import os
import time
from pathlib import Path


def _read(path):
    try:
        return Path(path).read_text().strip()
    except OSError:
        return None


def snapshot(sys_root=Path("/sys")):
    """Record visible CPU policy and thermal sensors, with units and missing values."""
    policies = sys_root / "devices/system/cpu/cpufreq"
    zones = sys_root / "class/thermal"
    return {
        "timestamp_unix_ns": time.time_ns(),
        "host": os.uname().nodename,
        "load_1_5_15": os.getloadavg(),
        "cpu_stat": (_read("/proc/stat") or "").splitlines()[:1],
        "affinity": sorted(os.sched_getaffinity(0)),
        "policies": {
            p.name: {
                key: _read(p / key)
                for key in (
                    "related_cpus",
                    "scaling_driver",
                    "scaling_governor",
                    "scaling_cur_freq",
                    "scaling_min_freq",
                    "scaling_max_freq",
                )
            }
            for p in sorted(policies.glob("policy[0-9]*"))
        },
        "freq_unit": "kHz",
        "thermal_unit": "millidegrees Celsius",
        "thermal": {
            z.name: {"type": _read(z / "type"), "temp": _read(z / "temp")}
            for z in sorted(zones.glob("thermal_zone[0-9]*"))
        },
        "hwmon_temperatures": {
            str(sensor): _read(sensor)
            for sensor in sorted((sys_root / "class/hwmon").glob("hwmon*/temp*_input"))
        },
    }


if __name__ == "__main__":
    print(json.dumps(snapshot(), sort_keys=True))
