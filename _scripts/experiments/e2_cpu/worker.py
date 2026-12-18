"""One case, variant and independent process per explicit pytest invocation."""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from e2_common import Ineligible, load, require, save, verify_evidence
from validate_worker import prepare_worker


def test_variant(benchmark, monkeypatch):
    out = Path(os.environ["E2_OUT"])
    target = load(out / "check.json")["meta"]
    obj = None
    try:
        obj = prepare_worker()
        before = obj.check()
        if verify_evidence(before) != verify_evidence(target):
            raise Ineligible("timed-process contract differs from untimed preflight")
        save(out / "before.json", before)
        sample = getattr(obj, "sample", None)
        if sample is not None:

            def runner(loops):
                duration = sample(len(loops))
                require(
                    type(duration) is int and duration > 0,
                    "invalid async sample duration",
                )
                return duration / 1e9

            monkeypatch.setattr(benchmark, "_make_runner", lambda *_: runner)
        benchmark(obj.call)
        after = obj.check()
        if verify_evidence(after) != verify_evidence(before):
            raise Ineligible("post-timing contract mismatch")
        save(out / "after.json", after)
        save(
            out / "worker.json",
            {
                "pid": os.getpid(),
                "sample_mode": "inside_async_loop" if sample else "benchmark_default",
            },
        )
    except Ineligible as exc:
        save(out / "rejected.json", {"reason": str(exc)})
        raise
    finally:
        if obj is not None:
            obj.close()
