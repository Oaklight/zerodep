"""Benchmark: zerodep dotenv (control group — zerodep only, no python-dotenv dependency)."""

import io
import os
import sys

ZERODEP_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "..")
)
sys.path.insert(0, os.path.join(ZERODEP_ROOT, "dotenv"))

from dotenv import dotenv_values as zd_dotenv_values  # noqa: E402

# ── Test data ──

SMALL = "\n".join(f"KEY_{i}=value_{i}" for i in range(10))

MEDIUM_LINES: list[str] = []
for _i in range(50):
    if _i % 5 == 0:
        MEDIUM_LINES.append(f"# comment block {_i}")
    if _i % 3 == 0:
        MEDIUM_LINES.append(f'KEY_{_i}="quoted value {_i}"')
    elif _i % 3 == 1:
        MEDIUM_LINES.append(f"KEY_{_i}='single {_i}'")
    else:
        MEDIUM_LINES.append(f"KEY_{_i}=plain_{_i}")
MEDIUM = "\n".join(MEDIUM_LINES)

LARGE = "\n".join(f"KEY_{i}=value_{i}" for i in range(500))


def _zd_parse(content: str) -> dict:
    return zd_dotenv_values(stream=io.StringIO(content))


# ── Parse benchmarks ──


class TestParseSmall:
    def test_zerodep(self, benchmark):
        benchmark(_zd_parse, SMALL)


class TestParseMedium:
    def test_zerodep(self, benchmark):
        benchmark(_zd_parse, MEDIUM)


class TestParseLarge:
    def test_zerodep(self, benchmark):
        benchmark(_zd_parse, LARGE)
