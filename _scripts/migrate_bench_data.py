#!/usr/bin/env python3
"""Normalize and prune dev/bench/data.js in place.

Two jobs that become necessary once history accumulates:
1. Rewrite module directory names through the alias table so old entries
   survive renames (e.g. search -> sparse_search).
2. Prune entries from releases older than N commits and archive them so the
   live dashboard stays fast to load.

Usage:
  python _scripts/migrate_bench_data.py --file data.js [--keep 100] [--write]

  --dry-run  report counts without writing or archiving
  --archive  path to write the dropped entries (default: data-archive.js)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

# Reuse the module alias table from the report generator.
sys.path.insert(0, str(REPO / "_scripts"))
try:
    import generate_bench_report as gbr  # noqa: E402

    _ALIAS = gbr._load_aliases().get("modules", {})
    _resolve = gbr._resolve_module_alias
except Exception as exc:  # pragma: no cover - defensive only
    print(
        f"warning: alias table unavailable ({exc}); module aliases will not be applied",
        file=sys.stderr,
    )
    _ALIAS = {}

    def _resolve(path: str) -> str:  # pragma: no cover
        return path


def _normalize_fullname(fullname: str) -> str:
    parts = fullname.split("::")
    if len(parts) < 2:
        return fullname
    file_part = parts[0]
    module = file_part.split("/")[0]
    resolved = _resolve(module)
    if resolved == module:
        return fullname
    rest = "/".join(file_part.split("/")[1:])
    return f"{resolved}/{rest}" + (
        f"::{'::'.join(parts[1:])}" if len(parts) > 1 else ""
    )


def _load_datajs(path: Path) -> dict:
    text = path.read_text(encoding="utf-8").strip()
    m = re.match(r"window\.BENCHMARK_DATA\s*=\s*(\{.*\})\s*;?\s*$", text, re.S)
    if not m:
        raise SystemExit("file does not look like docs/bench data.js")
    return json.loads(m.group(1))


def _write_datajs(path: Path, data: dict) -> None:
    path.write_text(
        "window.BENCHMARK_DATA = " + json.dumps(data, indent=2) + ";\n",
        encoding="utf-8",
    )


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--file",
        required=True,
        type=Path,
        help="path to data.js (copy, not the live one)",
    )
    p.add_argument(
        "--keep", type=int, default=100, help="entries to keep (default 100)"
    )
    p.add_argument(
        "--archive",
        type=Path,
        default=None,
        help="where to write dropped entries (default: data-archive.js next to --file)",
    )
    p.add_argument("--write", action="store_true", help="modify --file in place")
    p.add_argument(
        "--dry-run", action="store_true", help="report counts without writing"
    )
    args = p.parse_args()

    data = _load_datajs(args.file)
    entries = data.get("entries", {})
    bench = entries.get("Benchmark")
    if not isinstance(bench, list):
        raise SystemExit("unexpected shape: entries.Benchmark is not a list")

    rewritten = 0
    for entry in bench:
        for b in entry.get("benches", []):
            old = b.get("name", "")
            new = _normalize_fullname(old)
            if new != old:
                b["name"] = new
                rewritten += 1

    before = len(bench)
    if args.keep > 0 and len(bench) > args.keep:
        keep = bench[-args.keep :]
        archived = bench[: -args.keep]
    else:
        keep = bench
        archived = []

    print(f"entries before: {before}")
    print(f"alias rewrites applied: {rewritten}")
    print(f"archived: {len(archived)}  kept: {len(keep)}")

    if args.dry_run:
        return

    data["entries"]["Benchmark"] = keep
    args.file.write_text(
        "window.BENCHMARK_DATA = " + json.dumps(data, indent=2) + ";\n",
        encoding="utf-8",
    )
    archive = args.archive or (args.file.parent / "data-archive.js")
    if archive is not None:
        archive.parent.mkdir(parents=True, exist_ok=True)
        json.dump(
            {"archived": archived, "archived_at": data.get("lastUpdate")},
            archive.open("w", encoding="utf-8"),
            indent=2,
        )
        print(f"archived {len(archived)} entries to {archive}")


if __name__ == "__main__":
    main()
