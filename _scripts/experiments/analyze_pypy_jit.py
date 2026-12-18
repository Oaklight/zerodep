#!/usr/bin/env python3
"""Compute JIT speedup from CPython vs PyPy pytest-benchmark JSON outputs."""

import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from statistics import median

TREATMENT = {"aes", "protobuf", "png", "validate", "persistdict", "acp"}
CONTROL = {"yaml", "jsonx", "tabulate", "dotenv"}
ALL_MODULES = TREATMENT | CONTROL

# Reference method patterns (Phase C)
REF_METHODS = {
    "test_pycryptodome",
    "test_pillow",
    "test_pydantic",
    "test_reference",
    "test_acp_ref",
    "test_shelve",
    "test_python_dotenv",
    "test_pyyaml",
}


def extract_module(bench: dict) -> str:
    """Extract module name from benchmark name or fullname."""
    fullname = bench.get("fullname", bench["name"])
    # bench_aes_zerodep -> aes, bench_png_zerodep -> png
    m = re.search(r"bench_(\w+?)_zerodep", fullname)
    if m:
        return m.group(1)
    # protobuf/test_protobuf_benchmark -> protobuf
    m = re.search(
        r"(protobuf|jsonx|yaml|tabulate|dotenv|aes|png|validate|persistdict|acp)",
        fullname,
    )
    if m:
        return m.group(1)
    return "unknown"


def extract_key(bench: dict) -> str:
    """Extract class::method key for matching across runtimes."""
    name = bench["name"]
    # Format: bench_aes_zerodep::TestEcbEncryptLarge::test_pure_python
    # or just TestEcbEncryptLarge::test_pure_python
    parts = name.split("::")
    if len(parts) >= 2:
        return "::".join(parts[-2:])
    return name


def is_ref_benchmark(bench: dict) -> bool:
    """Check if benchmark is a reference library test."""
    name = bench["name"]
    method = name.split("::")[-1] if "::" in name else name
    return method in REF_METHODS


def load_benchmarks(path: str) -> list[dict]:
    """Load benchmarks from pytest-benchmark JSON."""
    with open(path) as f:
        data = json.load(f)
    return data["benchmarks"]


def build_index(benchmarks: list[dict]) -> dict[tuple[str, str], dict]:
    """Index benchmarks by (module, class::method)."""
    idx = {}
    for b in benchmarks:
        module = extract_module(b)
        key = extract_key(b)
        idx[(module, key)] = b
    return idx


def build_ref_index(benchmarks: list[dict]) -> dict[tuple[str, str], dict]:
    """Index reference benchmarks by (module, class_name)."""
    idx = {}
    for b in benchmarks:
        if not is_ref_benchmark(b):
            continue
        module = extract_module(b)
        parts = b["name"].split("::")
        class_name = parts[-2] if len(parts) >= 2 else ""
        idx[(module, class_name)] = b
    return idx


def main():
    parser = argparse.ArgumentParser(description="Analyze PyPy JIT speedup vs CPython")
    parser.add_argument(
        "--cpython-zerodep", required=True, help="CPython zerodep results (Phase A)"
    )
    parser.add_argument(
        "--pypy-zerodep", required=True, help="PyPy zerodep results (Phase B)"
    )
    parser.add_argument(
        "--cpython-full",
        default=None,
        help="CPython full results with references (Phase C)",
    )
    parser.add_argument("--output", required=True, help="Output CSV path")
    args = parser.parse_args()

    cpython = build_index(load_benchmarks(args.cpython_zerodep))
    pypy = build_index(load_benchmarks(args.pypy_zerodep))
    ref_idx = {}
    if args.cpython_full:
        ref_idx = build_ref_index(load_benchmarks(args.cpython_full))

    rows = []
    speedups_by_module: dict[str, list[float]] = defaultdict(list)

    for (module, key), cp_bench in sorted(cpython.items()):
        if (module, key) not in pypy:
            print(f"WARN: no PyPy match for {module}::{key}, skipping", file=sys.stderr)
            continue

        pp_bench = pypy[(module, key)]
        cp_mean = cp_bench["stats"]["mean"]
        pp_mean = pp_bench["stats"]["mean"]
        jit_speedup = cp_mean / pp_mean if pp_mean > 0 else float("inf")

        # Skip reference benchmarks in the main comparison
        if is_ref_benchmark(cp_bench):
            continue

        group = (
            "treatment"
            if module in TREATMENT
            else ("control" if module in CONTROL else "other")
        )

        # Look up reference benchmark for this class
        parts = key.split("::")
        class_name = parts[0] if parts else ""
        ref_mean = ""
        original_ratio = ""
        pypy_ratio = ""
        if (module, class_name) in ref_idx:
            ref_b = ref_idx[(module, class_name)]
            ref_mean = ref_b["stats"]["mean"]
            original_ratio = ref_mean / cp_mean if cp_mean > 0 else ""
            pypy_ratio = ref_mean / pp_mean if pp_mean > 0 else ""

        rows.append(
            {
                "module": module,
                "group": group,
                "test_class": class_name,
                "operation": parts[1] if len(parts) > 1 else "",
                "cpython_mean_s": f"{cp_mean:.6g}",
                "pypy_mean_s": f"{pp_mean:.6g}",
                "jit_speedup": f"{jit_speedup:.3f}",
                "ref_mean_s": f"{ref_mean:.6g}" if ref_mean != "" else "",
                "original_ratio": f"{original_ratio:.3f}"
                if original_ratio != ""
                else "",
                "pypy_ratio": f"{pypy_ratio:.3f}" if pypy_ratio != "" else "",
            }
        )
        speedups_by_module[module].append(jit_speedup)

    # Write CSV
    fieldnames = [
        "module",
        "group",
        "test_class",
        "operation",
        "cpython_mean_s",
        "pypy_mean_s",
        "jit_speedup",
        "ref_mean_s",
        "original_ratio",
        "pypy_ratio",
    ]
    with open(args.output, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to {args.output}")

    # Summary table
    print(
        f"\n{'Module':<14} {'Group':<10} {'Median JIT Speedup':>20} {'Benchmarks':>10}"
    )
    print("-" * 58)
    for module in sorted(speedups_by_module):
        vals = speedups_by_module[module]
        group = (
            "treatment"
            if module in TREATMENT
            else ("control" if module in CONTROL else "other")
        )
        med = median(vals)
        print(f"{module:<14} {group:<10} {med:>18.2f}x {len(vals):>10}")

    # Overall
    all_treatment = [
        s for m, slist in speedups_by_module.items() if m in TREATMENT for s in slist
    ]
    all_control = [
        s for m, slist in speedups_by_module.items() if m in CONTROL for s in slist
    ]
    if all_treatment:
        print(
            f"\n  Treatment median: {median(all_treatment):.2f}x  (n={len(all_treatment)})"
        )
    if all_control:
        print(f"  Control median:   {median(all_control):.2f}x  (n={len(all_control)})")


if __name__ == "__main__":
    main()
