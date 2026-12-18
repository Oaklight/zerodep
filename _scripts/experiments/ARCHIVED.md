# Experiment materials moved to `experiments/archive`

The benchmark/profiling scripts that used to live directly in this directory
(`measure_cold_start.py`, `measure_import_memory.py`,
`measure_install_footprint.py`, `measure_supply_chain.py`) and the other
scratch experiment outputs (`e1/`, `e2/`, `e3/`, `pypy_benchmarks/`, result
summaries, and the `paper1_expansion/` evidence set) have been moved to the
orphan branch **`experiments/archive`**.

That branch has an independent root commit (no shared history with
`master`) and holds a curated, reproducible subset — scripts, configs, small
result summaries, and provenance — with build venvs, caches, compiled build
outputs, and multi-hundred-MB raw data dumps excluded.

To check it out:

```bash
git fetch origin experiments/archive
git worktree add /tmp/zerodep-experiments experiments/archive
```

None of the removed files were referenced by CI, the `Makefile`, or
`pyproject.toml`. This directory's `.gitignore` is kept as-is to prevent
future scratch artifacts from being re-tracked here.

Note: `_scripts/experiments/e1_remaining/` is **not** part of this move — it
is active work tracked separately and was left untouched.
