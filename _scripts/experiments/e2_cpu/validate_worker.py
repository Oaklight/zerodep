"""Common identity checks and untimed, subprocess-isolated semantic preflight."""

import importlib
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from e2_common import PHASE, Ineligible, load, require, save, verify_evidence


def prepare_worker():
    require(
        Path(sys.prefix) == PHASE / "work/env"
        and os.environ.get("PHASE_SANDBOX") == "1"
        and os.stat("/proc/self/ns/net").st_ino != int(os.environ["HOST_NET_INO"]),
        "not isolated in Phase C",
    )
    req = load(Path(os.environ["E2_REQUEST"]))
    mod = importlib.import_module("adapter_" + req["module"])
    return mod.prepare(PHASE, req["operation"], req["variant"])


if __name__ == "__main__":
    out = Path(os.environ["E2_OUT"])
    obj = None
    try:
        obj = prepare_worker()
        meta = obj.check()
        verify_evidence(meta)
        save(
            out / "check.json", {"status": "eligible", "meta": meta, "pid": os.getpid()}
        )
    except Ineligible as exc:
        save(
            out / "check.json",
            {"status": "ineligible", "reason": str(exc), "pid": os.getpid()},
        )
    finally:
        if obj is not None:
            obj.close()
