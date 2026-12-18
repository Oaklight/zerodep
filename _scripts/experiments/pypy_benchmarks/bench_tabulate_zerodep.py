"""Benchmark: zerodep tabulate (control group — zerodep only, no reference dependency)."""

import os
import sys

ZERODEP_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "..")
)
sys.path.insert(0, os.path.join(ZERODEP_ROOT, "tabulate"))

from tabulate import tabulate as zd_tabulate  # noqa: E402

# ── Test data ──

SMALL_DATA = [[f"name_{i}", i, i * 1.5] for i in range(5)]
SMALL_HEADERS = ["Name", "Value", "Score"]

MEDIUM_DATA = [[f"item_{i}", i, i * 2.5, f"cat_{i % 5}", i % 2 == 0] for i in range(50)]
MEDIUM_HEADERS = ["Item", "ID", "Price", "Category", "Active"]

LARGE_DATA = [
    [
        f"row_{i}",
        i,
        i * 3.14,
        f"group_{i % 10}",
        i % 2 == 0,
        f"desc_{i}",
        i * 100,
        i / 7.0,
    ]
    for i in range(500)
]
LARGE_HEADERS = ["Row", "ID", "Value", "Group", "Flag", "Desc", "Big", "Ratio"]


# ── Table rendering benchmarks ──


class TestSmallTable:
    def test_zerodep(self, benchmark):
        benchmark(zd_tabulate, SMALL_DATA, headers=SMALL_HEADERS, tablefmt="grid")


class TestMediumTable:
    def test_zerodep(self, benchmark):
        benchmark(zd_tabulate, MEDIUM_DATA, headers=MEDIUM_HEADERS, tablefmt="grid")


class TestLargeTable:
    def test_zerodep(self, benchmark):
        benchmark(zd_tabulate, LARGE_DATA, headers=LARGE_HEADERS, tablefmt="grid")
