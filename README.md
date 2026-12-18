# zerodep experiments archive

This is an **orphan branch** (independent root commit, no shared history with
`master`). It holds curated zerodep experiment materials: scripts, configs,
small result summaries, and provenance — split out of the mainline repo
because the full experiment working set (benchmark venvs, caches, raw data
dumps) runs into multiple GB and does not belong in the project history.

## What's here

- `_scripts/experiments/measure_*.py`, `profile_hot_paths.py`,
  `analyze_pypy_jit.py` — standalone benchmark/profiling scripts.
- `_scripts/experiments/e1/`, `e2/`, `e2_cpu/`, `e2_cpu_results/`, `e3/`,
  `pypy_benchmarks/` — small benchmark experiment dirs, copied in full.
- `_scripts/experiments/results/` — small result summaries (JSON/CSV/TXT/LOG).
  Three large raw dumps (`cpython_full.json`, `cpython_zerodep_only.json`,
  `pypy_zerodep_only.json`, ~600MB combined) were excluded as raw artifacts;
  regenerate them by re-running the corresponding `measure_*.py` scripts.
- `_scripts/experiments/paper1_expansion/` — E1-E3 paper evidence
  (MCP pairing, HTTP server adapter, app-deployment manifest diffing).
  Generated build outputs (`pyinstaller-venv/`, `dist/`, `build/`,
  `__pycache__/`) were excluded; re-run the build scripts/Dockerfiles to
  regenerate them.

## What was excluded (and why)

- Python venvs and `__pycache__` caches — reproducible from
  `requirements`/scripts, not meaningful history.
- Compiled/packaged build outputs (PyInstaller `.pkg`/`.pyz`,
  `base_library.zip`) — regenerate via the included Dockerfiles/scripts.
- Three raw benchmark JSON dumps (~600MB) — regenerate via the included
  `measure_*.py` scripts; summaries are kept.

## Provenance

- Migrated from `master` (working tree, mostly untracked experiment
  scratch) at commit `da1852a3a2da28b2e307b7856cab38cd1416285a` (branch `chore/ignore-experiment-scratch-artifacts`), on 2026-12-18T11:03:30Z.
- All copied files were verified byte-identical (SHA-256) against their
  mainline working-tree source before this commit.
- This branch has an independent root commit and does not share history
  with `master`. To pull updates from mainline in the future, copy files
  manually and commit here — do not attempt to merge/rebase onto `master`.
