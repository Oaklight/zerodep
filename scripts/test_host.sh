#!/usr/bin/env bash
# Test host runner for the zerodep project (runs on the test machine, e.g. monolith).
# Usage: scripts/test_host.sh all | test | bench | lint | test-<module> | bench-<module>
set -u
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CONDA_BASE="${CONDA_BASE:-$HOME/miniforge3}"
PY="$CONDA_BASE/envs/zerodep/bin/python"
cd "$REPO" || exit 1
mkdir -p results

if [ ! -x "$PY" ]; then
  echo "ERROR: python not found at $PY (env 'zerodep' missing?)" >&2
  exit 2
fi

run_lint() {
  echo "== lint: ruff check =="
  ruff check . 2>&1 || "$CONDA_BASE/envs/zerodep/bin/ruff" check . 2>&1
}

case "${1:-}" in
  lint)
    run_lint; exit $? ;;
esac

build_test_paths() { # $@ = module names
  local out=()
  for m in "$@"; do out+=("$m/test_${m}_correctness.py"); done
  echo "${out[@]}"
}
build_bench_paths() {
  local out=()
  for m in "$@"; do out+=("$m/test_${m}_benchmark.py"); done
  echo "${out[@]}"
}

# All modules = the same lists as the Makefile targets
TEST_MODULES="$(sed -n 's/^\t\$(PYTEST) /\n__SPLIT__/' Makefile >/dev/null; grep -oE '[a-z0-9_]+/test_[a-z0-9_]+_correctness\.py' Makefile | xargs -n1 dirname | sort -u)"
BENCH_MODULES="$(grep -oE '[a-z0-9_]+/test_[a-z0-9_]+_benchmark\.py' Makefile | xargs -n1 dirname | sort -u)"

ts="$(date +%Y%m%d-%H%M%S)"
rc=0
case "${1:-test}" in
  test|all)
    files=$(build_test_paths $TEST_MODULES)
    echo "== pytest (correctness, all modules) =="
    "$PY" -m pytest $files -q; rc=$? ;;
  bench)
    files=$(build_bench_paths $BENCH_MODULES)
    out="results/benchmark-$ts"
    mkdir -p "$out"
    echo "== pytest-benchmark (all modules) -> $out =="
    "$PY" -m pytest $files -q --benchmark-json="$out/benchmark-results.json"; rc=$? ;;
  test-*)
    m="${1#test-}"; files=$(build_test_paths "$m")
    echo "== pytest correctness: $m =="
    "$PY" -m pytest $files -v; rc=$? ;;
  bench-*)
    m="${1#bench-}"; files=$(build_bench_paths "$m")
    out="results/bench-$m-$ts"; mkdir -p "$out"
    echo "== pytest-benchmark: $m -> $out =="
    "$PY" -m pytest $files -v --benchmark-json="$out/benchmark-results.json"; rc=$? ;;
  *)
    echo "Usage: $(basename "$0") all | test | bench | lint | test-<module> | bench-<module>" >&2
    exit 2 ;;
esac

if [ $rc -eq 0 ]; then echo "SUMMARY: PASS (exit 0)"; else echo "SUMMARY: FAIL (exit $rc)"; fi
exit $rc
