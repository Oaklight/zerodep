#!/usr/bin/env bash
# Thin wrapper: rsync the repo to oaklight.monolith, then run test_host.sh there.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
rsync -a --delete \
  --exclude .git --exclude .claude --exclude __pycache__ \
  --exclude docs_en --exclude docs_zh --exclude .venv \
  --exclude _scripts/experiments \
  ./ oaklight.monolith:projects/zerodep/
ssh oaklight.monolith 'bash ~/projects/zerodep/scripts/test_host.sh '"$(printf '%q ' "$@")"
