#!/usr/bin/env python3
"""Generate redirect stubs for renamed benchmark modules on gh-pages.

Reads `_scripts/benchmark_aliases.yaml` and, for every aliased module whose
old name differs from the new, writes `<old>.html` that redirects to
`<new>.html`. Keeps external/direct links to renamed module pages working.

Usage:
    python _scripts/generate_bench_redirects.py <gh-pages-worktree>
"""

from __future__ import annotations

import sys
from pathlib import Path

try:
    import importlib.util

    _spec = importlib.util.spec_from_file_location(
        "bench_aliases",
        Path(__file__).with_name("generate_bench_report.py"),
    )
    assert _spec and _spec.loader
    _mod = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_mod)  # type: ignore[union-attr]
    get_aliases = _mod._load_aliases
    resolve = _mod._resolve_module_alias
except Exception:
    # Fall back to PyYAML if the report generator is unavailable in CI.
    import yaml

    def get_aliases():
        data = yaml.safe_load(
            Path(__file__)
            .with_name("benchmark_aliases.yaml")
            .read_text(encoding="utf-8")
        )
        return data or {"modules": {}}

    def resolve(name: str) -> str:
        return get_aliases().get("modules", {}).get(name, name)


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("usage: generate_bench_redirects.py <gh-pages-worktree>")
    wt = Path(sys.argv[1])
    modules_dir = wt / "dev" / "bench" / "modules"
    if not modules_dir.is_dir():
        print(f"{modules_dir} not found; skipping redirect stubs")
        return

    modules = get_aliases().get("modules", {})
    written = []
    for old, new in modules.items():
        if old == new:
            continue
        dest = modules_dir / f"{old}.html"
        dest.write_text(
            "<!DOCTYPE html>\n"
            '<html lang="en"><head>\n'
            '<meta charset="utf-8">\n'
            f'<meta http-equiv="refresh" content="0; url={new}.html">\n'
            f"<title>{old} → {new}</title>\n"
            f'<link rel="canonical" href="{new}.html">\n'
            "</head><body>\n"
            f'<p>Moved to <a href="{new}.html">{new}</a></p>\n'
            "</body></html>\n",
            encoding="utf-8",
        )
        written.append(old)
    print(f"redirect stubs written: {', '.join(written) or 'none'}")


if __name__ == "__main__":
    main()
