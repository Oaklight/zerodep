"""Benchmark: zerodep YAML (control group — zerodep only, no PyYAML dependency)."""

import os
import sys

ZERODEP_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "..")
)
sys.path.insert(0, os.path.join(ZERODEP_ROOT, "yaml"))

from yaml import dump as zd_dump  # noqa: E402
from yaml import load as zd_load  # noqa: E402

# ── Test data ──

SMALL = "name: Alice\nage: 30\nactive: true\ncity: NYC\nscore: 9.5"

MEDIUM = """
database:
  host: localhost
  port: 5432
  name: mydb
  credentials:
    user: admin
    password: secret
  options:
    pool_size: 10
    timeout: 30
    ssl: true
servers:
  - name: web-1
    ip: 10.0.0.1
    roles: [web, api]
  - name: web-2
    ip: 10.0.0.2
    roles: [web]
  - name: db-1
    ip: 10.0.0.3
    roles: [database, backup]
features:
  auth: true
  cache: true
  logging: true
  debug: false
limits:
  max_connections: 1000
  max_request_size: 10485760
  rate_limit: 100
""".strip()

# Generate a LARGE document programmatically: 200 items with nested data.
_large_items = []
for _i in range(200):
    _large_items.append(
        f"item_{_i}:\n"
        f"  id: {_i}\n"
        f"  name: 'Item {_i}'\n"
        f"  value: {_i * 1.5}\n"
        f"  active: {'true' if _i % 2 == 0 else 'false'}\n"
        f"  tags: [tag_a, tag_b, tag_{_i}]\n"
        f"  metadata:\n"
        f"    created: 2024-01-{(_i % 28) + 1:02d}\n"
        f"    priority: {_i % 5}"
    )
LARGE = "\n".join(_large_items)

# Pre-parsed data for dump benchmarks.
SMALL_DATA = zd_load(SMALL)
MEDIUM_DATA = zd_load(MEDIUM)
LARGE_DATA = zd_load(LARGE)


# ── Load benchmarks ──


class TestLoadSmall:
    def test_zerodep(self, benchmark):
        benchmark(zd_load, SMALL)


class TestLoadMedium:
    def test_zerodep(self, benchmark):
        benchmark(zd_load, MEDIUM)


class TestLoadLarge:
    def test_zerodep(self, benchmark):
        benchmark(zd_load, LARGE)


# ── Dump benchmarks ──


class TestDumpSmall:
    def test_zerodep(self, benchmark):
        benchmark(zd_dump, SMALL_DATA)


class TestDumpMedium:
    def test_zerodep(self, benchmark):
        benchmark(zd_dump, MEDIUM_DATA)


class TestDumpLarge:
    def test_zerodep(self, benchmark):
        benchmark(zd_dump, LARGE_DATA)
