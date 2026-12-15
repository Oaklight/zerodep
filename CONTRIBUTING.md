# Contributing to Zerodep

## Getting Started

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/my-change`)
3. Install dev dependencies: `pip install -e ".[dev]"`
4. **Install pre-commit hooks: `pre-commit install`** — this is mandatory, not optional. The hooks enforce `ruff check`, `ruff format`, `ty check`, `complexipy`, and a manifest consistency check on every commit. The manifest hook fails — without rewriting anything — when a module file changed but `manifest.json` did not; run `make manifest` and re-commit. If you skip this step, your PR will fail CI lint.
5. Make your changes
6. Run `make lint` to check code quality
7. Run `make test` to run correctness tests
8. Commit and push (pre-commit hooks will run automatically)
9. Open a Pull Request

> **Note for AI agent contributors:** Your first action after cloning should be `pre-commit install`. Do not use `--no-verify` to skip hooks. If a hook fails, fix the issue and re-commit — the CI runs the same checks and will reject unformatted code.

## Branch Naming

Use descriptive prefixes:

- `feature/xxx` — new functionality
- `fix/xxx` — bug fix
- `refactor/xxx` — code restructuring
- `docs/xxx` — documentation updates
- `test/xxx` — test additions or changes

## Commit Messages

Keep commit messages concise and focused on *why*, not *what*. One logical change per commit.

## Pull Requests

- Keep PRs focused — one feature or fix per PR
- Include a brief description of what changed and why
- Mention any breaking changes explicitly
- Ensure `make lint` passes before submitting
- Merge strategy: rebase

## Adding a New Module

Zerodep modules are self-contained, zero-dependency Python files. To add a new module:

1. Create a directory `<module>/` at the project root
2. Implement your module in `<module>/<module>.py` — stdlib only, no external dependencies
3. Add a PEP 723-style metadata block at the top of the file
4. Add correctness tests in `<module>/test_<module>_correctness.py`
5. Optionally add benchmarks in `<module>/test_<module>_benchmark.py`
6. Run `make manifest` to regenerate `manifest.json` — the pre-commit `manifest check` fails if this step was skipped, and it never regenerates the file for you
7. Submit a PR

See existing modules for reference implementations.

## AI-Assisted Contributions

Using AI tools (e.g. Claude, Cursor, Copilot) to assist with development is welcome. However:

- **No AI co-author tags in commits.** Do not add `Co-authored-by` lines for AI tools in git commit messages. This keeps the git history clean and readable.
- **Disclose in PR description.** If AI tools were used significantly in your contribution, add a brief note in the PR description (e.g. "AI was used to assist with implementation").
- **You own the code.** Contributors are fully responsible for any AI-generated code they submit — review it, test it, understand it.

## Benchmark Conventions

When adding or touching `test_<module>_benchmark.py`, keep pairing history stable:

- Prefer `@pytest.mark.pairing_id("module:operation")` (or `pairing_id=...` kwarg on `pytest.mark.benchmark` if your pytest-benchmark version supports it) so renames don't orphan past data. The marker may also be set via `pytest.mark.pairing_id` on the class or function.
- If you must rename a module directory or a benchmark file, add an entry to `_scripts/benchmark_aliases.yaml` (`modules:` or `operations:`) in the same commit — the alias drives the CI-time migration of `dev/bench/data.js` and the iframe URLs in `docs_en`/`docs_zh` must be updated at the same time.
- Keep reference comparisons pinned: `bench-*` extras in `pyproject.toml` pin exact versions. If you bump a reference, note it in the benchmark file's module docstring and in the PR body.
- When you add a new benchmark module, add the iframe target and nav entry in both `docs_en` and `docs_zh` and run `make manifest` + `make docs-index` so `docs/modules/index.md` lists the benchmark.

## Code Style

- Python code follows `ruff` defaults — enforced by pre-commit hooks
- Docstrings use Google style
- Comments and docstrings in English
- Type hints are encouraged
- Each module must use only the Python standard library
- Run `pre-commit run --all-files` before pushing to catch any issues the per-file hooks might miss

## License

By contributing, you agree that your contributions will be licensed under the [MIT License](LICENSE).
