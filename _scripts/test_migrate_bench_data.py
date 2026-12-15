"""Tests for _scripts/migrate_bench_data.py (bench history tooling)."""

import importlib.util
import json
from pathlib import Path

_SCRIPT = Path(__file__).resolve().with_name("migrate_bench_data.py")
_SPEC = importlib.util.spec_from_file_location("migrate_bench_data", _SCRIPT)
assert _SPEC and _SPEC.loader
mig = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(mig)


def test_normalize_fullname_renames_module():
    got = mig._normalize_fullname("search/test_search_benchmark.py::test_bm25_zerodep")
    assert got.startswith("sparse_search/")


def test_normalize_fullname_unknown_ok():
    assert (
        mig._normalize_fullname("httpclient/test_httpclient_benchmark.py::test_x")
        == "httpclient/test_httpclient_benchmark.py::test_x"
    )


def test_dry_run_on_realistic_datajs(tmp_path, capsys):
    entries = []
    for i in range(120):
        entries.append(
            {
                "commit": {"id": f"c{i:03d}"},
                "date": i,
                "tool": "pytest",
                "benches": [
                    {"name": f"search/test_search_benchmark.py::test_{j}"}
                    for j in range(2)
                ],
            }
        )
    path = tmp_path / "data.js"
    path.write_text(
        "window.BENCHMARK_DATA = "
        + json.dumps({"entries": {"Benchmark": entries}})
        + ";\n",
        encoding="utf-8",
    )
    # Use the module directly instead
    data = mig._load_datajs(path)
    bench = data["entries"]["Benchmark"]
    assert len(bench) == 120
    # Simulate the prune step in isolation: call migrate with --keep 50
    import contextlib
    import io
    import sys
    from unittest import mock

    out = io.StringIO()
    argv = ["migrate_bench_data.py", "--file", str(path), "--keep", "50", "--dry-run"]
    with mock.patch.object(sys, "argv", argv), contextlib.redirect_stdout(out):
        mig.main()
    assert "kept: 50" in out.getvalue()
