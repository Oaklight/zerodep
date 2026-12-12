#!/usr/bin/env python3
"""Select the correctness tests and bench extras a change needs.

On a pull request this script narrows the test run to the changed module
directories plus their transitive dependents, and narrows the reference
libraries to the matching ``bench-*`` extras.  A change to shared
infrastructure falls back to the full suite.  Every ambiguous situation
fails open to the full suite: silently skipping a test is worse than
running an extra one.

The pure helpers (``build_selection`` and friends) take plain data so they
can be tested without a git repository.
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import subprocess
import sys
from typing import Callable, Optional, Sequence

ALL_EXTRAS = "__ALL__"

# A change to any of these files invalidates module isolation.
SHARED_FILES = frozenset(
    {
        "zerodep.py",
        "pyproject.toml",
        "Makefile",
        "manifest.json",
        ".pre-commit-config.yaml",
    }
)
SHARED_PREFIXES = (".github/workflows/", "_scripts/")
DOCS_PREFIXES = ("docs_en/", "docs_zh/")
# Repository metadata that cannot affect tests or the module code.
DOCS_FILES = frozenset({"README.md", "LICENSE", ".gitignore", ".gitattributes"})

# A pull request that touches only CI/tooling/docs cannot change module
# runtime behavior, so it does not need every interpreter: it runs on the
# oldest supported one (3.10, which exercises the no-tomllib fallback) and the
# default (3.12).  This deliberately includes .github/workflows/lint-test.yml:
# a change there can only change how the suite is invoked, and the failure it
# could hide (silently broken YAML) is caught by the 3.10 and 3.12 legs, which
# is the accepted trade of the maintainer.  The full 3.10-3.13 matrix is
# reserved for changes that can alter what the tests assert or which
# reference library they compare against: the Makefile (test recipe), pinned
# reference libraries (requirements*.txt) and the packaging metadata.
# Any other path keeps the full matrix.
CI_ONLY_PREFIXES = (".github/", "_scripts/")
FULL_MATRIX = ["3.10", "3.11", "3.12", "3.13"]
CI_ONLY_MATRIX = ["3.10", "3.12"]

# Modules whose reference extra is not named ``bench-<module>``.
EXTRA_ALIASES = {
    "httpclient": "bench-http",
    "sparse_search": "bench-search",
    "semantic_search": "bench-semantic_search",
}

# Fewer parsed files than this means the Makefile recipe did not parse
# cleanly, so the directory glob is the safer source.
MIN_MAKEFILE_FILES = 50


def is_shared_file(path: str) -> bool:
    """Return True when a change to *path* invalidates module isolation."""
    if path in SHARED_FILES:
        return True
    if path.startswith(SHARED_PREFIXES):
        return True
    if path.rsplit("/", 1)[-1] == "conftest.py":
        # A conftest can change fixtures for any test in its tree.
        return True
    if "/" not in path and re.fullmatch(r"requirements.*\.txt", path):
        return True
    if "/" not in path and path.startswith("test_") and path.endswith(".py"):
        return True
    return False


def is_docs_only(path: str) -> bool:
    """Return True for paths that cannot affect tests (docs and metadata)."""
    if path.startswith(DOCS_PREFIXES):
        return True
    if path.endswith(".md"):
        return True
    return path in DOCS_FILES


def is_ci_only_path(path: str) -> bool:
    """Return True when a change to *path* cannot alter module runtime behavior."""
    if is_docs_only(path):
        return True
    if path.startswith(CI_ONLY_PREFIXES):
        return True
    return False


def is_ci_only(changed: Sequence[str]) -> bool:
    """Return True only when every changed path is CI/tooling/docs.

    An empty or blank diff is ambiguous, and any path outside the CI-only set
    is enough to reject the result, so the caller keeps the full matrix when
    in doubt.
    """
    saw_path = False
    for raw in changed:
        path = raw.strip().replace("\\", "/")
        if not path:
            continue
        saw_path = True
        if not is_ci_only_path(path):
            return False
    return saw_path


def classify(changed: Sequence[str], module_names: set[str]) -> tuple[bool, set[str]]:
    """Split changed paths into affected modules and a full-run flag."""
    full = False
    affected: set[str] = set()
    for raw in changed:
        path = raw.strip().replace("\\", "/")
        if not path:
            continue
        if is_docs_only(path):
            continue
        if is_shared_file(path):
            full = True
            continue
        head = path.split("/", 1)[0]
        if head in module_names:
            affected.add(head)
        else:
            # A file outside every module directory is shared by definition.
            full = True
    return full, affected


def transitive_dependents(
    seeds: set[str], deps_by_module: dict[str, list[str]]
) -> set[str]:
    """Return *seeds* plus every module that depends on them, transitively."""
    reverse: dict[str, set[str]] = {}
    for module, deps in deps_by_module.items():
        for dep in deps:
            reverse.setdefault(dep, set()).add(module)
    affected = set(seeds)
    stack = list(seeds)
    while stack:
        current = stack.pop()
        for dependent in reverse.get(current, ()):
            if dependent not in affected:
                affected.add(dependent)
                stack.append(dependent)
    return affected


def parse_makefile_test_files(text: str) -> list[str]:
    """Return the ``test_*.py`` files listed in the Makefile ``test`` recipe."""
    tokens: list[str] = []
    in_recipe = False
    for line in text.splitlines():
        if not in_recipe:
            if line.startswith("test:"):
                in_recipe = True
            continue
        if not line.startswith("\t"):
            break
        tokens.extend(line.split())
    files: list[str] = []
    seen: set[str] = set()
    for token in tokens:
        if token.endswith(".py") and "test_" in token and token not in seen:
            seen.add(token)
            files.append(token)
    return files


def glob_test_files(repo_root: str) -> list[str]:
    """Discover module test files directly, excluding benchmarks."""
    found: list[str] = []
    pattern = os.path.join(repo_root, "*", "test_*.py")
    for absolute in glob.glob(pattern):
        relative = os.path.relpath(absolute, repo_root).replace(os.sep, "/")
        if relative.rsplit("/", 1)[-1].endswith("_benchmark.py"):
            continue
        found.append(relative)
    return sorted(found)


def discover_test_files(repo_root: str) -> list[str]:
    """Return the authoritative test list, falling back to a directory glob."""
    makefile = os.path.join(repo_root, "Makefile")
    parsed: list[str] = []
    try:
        with open(makefile, encoding="utf-8") as handle:
            parsed = parse_makefile_test_files(handle.read())
    except OSError:
        parsed = []
    if len(parsed) < MIN_MAKEFILE_FILES:
        return glob_test_files(repo_root)
    return parsed


def parse_extra_names(text: str) -> set[str]:
    """Extract extra names from ``[project.optional-dependencies]`` text."""
    names: set[str] = set()
    in_section = False
    section_header = "[project.optional-dependencies]"
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("[") and stripped.endswith("]"):
            in_section = stripped == section_header
            continue
        if not in_section or not stripped or stripped.startswith("#"):
            continue
        match = re.match(r"([A-Za-z0-9_.-]+)\s*=", stripped)
        if match:
            names.add(match.group(1))
    return names


def load_extra_names(pyproject_path: object) -> set[str]:
    """Read the available extras from *pyproject_path*."""
    try:
        with open(pyproject_path, encoding="utf-8") as handle:
            text = handle.read()
    except OSError:
        return set()
    try:
        import tomllib
    except ModuleNotFoundError:
        # Python 3.10 has no tomllib and this script may not import tomli.
        return parse_extra_names(text)
    try:
        data = tomllib.loads(text)
    except Exception:
        return parse_extra_names(text)
    project = data.get("project", {})
    return set(project.get("optional-dependencies", {}))


def select_extras(modules: set[str], available: set[str]) -> list[str]:
    """Map affected modules to the reference extras CI should install."""
    chosen: list[str] = []
    for module in sorted(modules):
        direct = "bench-" + module
        if direct in available:
            chosen.append(direct)
            continue
        alias = EXTRA_ALIASES.get(module)
        if alias is not None and alias in available:
            chosen.append(alias)
    return chosen


def full_selection(modules: set[str], tests: Sequence[str]) -> dict:
    """Build the full-suite selection."""
    return {
        "full": True,
        "tests": list(tests),
        "extras": [ALL_EXTRAS],
        "modules": sorted(modules),
    }


def build_selection(
    changed: Sequence[str],
    modules: set[str],
    deps_by_module: dict[str, list[str]],
    tests: Sequence[str],
    available_extras: set[str],
    force_full: bool = False,
) -> dict:
    """Compute the selection from plain data (no git, no filesystem)."""
    if force_full or not changed:
        # An empty diff is ambiguous; never turn it into "run nothing".
        return full_selection(modules, tests)
    full, affected = classify(changed, modules)
    if full:
        return full_selection(modules, tests)
    target_modules = transitive_dependents(affected, deps_by_module)
    selected = [test for test in tests if test.split("/", 1)[0] in target_modules]
    if target_modules and not selected:
        # A changed module with no discoverable test is ambiguous. Running the
        # full suite is cheaper than silently covering nothing.
        print(
            "ci_select: no tests matched %s; using the full suite"
            % ", ".join(sorted(target_modules)),
            file=sys.stderr,
        )
        return full_selection(modules, tests)
    return {
        "full": False,
        "tests": selected,
        "extras": select_extras(target_modules, available_extras),
        "modules": sorted(target_modules),
    }


def load_modules(manifest_path: str) -> tuple[set[str], dict[str, list[str]]]:
    """Read module names and their declared dependencies from the manifest."""
    with open(manifest_path, encoding="utf-8") as handle:
        manifest = json.load(handle)
    entries = manifest.get("modules", {})
    if not isinstance(entries, dict):
        raise ValueError("manifest 'modules' is not an object")
    names = set(entries)
    deps = {name: list(entry.get("deps", [])) for name, entry in entries.items()}
    return names, deps


def run_git(command: Sequence[str], cwd: str) -> subprocess.CompletedProcess:
    """Run *command* with git's usual captured-output settings."""
    return subprocess.run(
        list(command), cwd=cwd, capture_output=True, text=True, check=False
    )


def git_changed_files(
    base: str,
    repo_root: str,
    runner: Optional[Callable] = None,
) -> Optional[list[str]]:
    """Return changed paths for ``<base>...HEAD``; None means git failed."""
    runner = runner or run_git
    # No --diff-filter: a deleted module or test file must still count as a
    # change. Excluding deletions could narrow a run past the file that broke.
    command = ["git", "diff", "--name-only"]
    command.append(base + "...HEAD")
    try:
        result = runner(command, repo_root)
    except Exception as exc:  # noqa: BLE001 - fail open on any runner error
        print(
            "ci_select: git diff failed (%s); using the full suite" % exc,
            file=sys.stderr,
        )
        return None
    if result.returncode != 0:
        message = (result.stderr or "").strip()
        print(
            "ci_select: git diff failed (%s); using the full suite" % message,
            file=sys.stderr,
        )
        return None
    return [line.strip() for line in result.stdout.splitlines() if line.strip()]


def default_repo_root() -> str:
    """Return the checkout root that contains this script."""
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def select(
    repo_root: str,
    base: str = "origin/master",
    force_full: bool = False,
    runner: Optional[Callable] = None,
) -> dict:
    """Read the repository and compute the selection."""
    try:
        modules, deps = load_modules(os.path.join(repo_root, "manifest.json"))
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        print(
            "ci_select: cannot read manifest (%s); using the full suite" % exc,
            file=sys.stderr,
        )
        modules, deps = set(), {}
        force_full = True
    tests = discover_test_files(repo_root)
    available = load_extra_names(os.path.join(repo_root, "pyproject.toml"))
    changed: list[str] = []
    if not force_full:
        diff = git_changed_files(base, repo_root, runner=runner)
        if diff is None:
            force_full = True
        else:
            changed = diff
    return build_selection(
        changed, modules, deps, tests, available, force_full=force_full
    )


def select_matrix(
    repo_root: str,
    base: str = "origin/master",
    force_full: bool = False,
    runner: Optional[Callable] = None,
) -> list[str]:
    """Return the Python matrix a run needs.

    A pull request that touches only CI/tooling/docs keeps the oldest and the
    default interpreter (3.10 and 3.12).  Every other case -- an empty diff, a
    git failure, an unreadable manifest, or any non-CI path -- keeps the full
    matrix, because silently narrowing a run that can change module behavior
    is worse than paying for two extra legs.
    """
    if force_full:
        return list(FULL_MATRIX)
    try:
        load_modules(os.path.join(repo_root, "manifest.json"))
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        print(
            "ci_select: cannot read manifest (%s); using the full matrix" % exc,
            file=sys.stderr,
        )
        return list(FULL_MATRIX)
    diff = git_changed_files(base, repo_root, runner=runner)
    if diff is None or not is_ci_only(diff):
        return list(FULL_MATRIX)
    return list(CI_ONLY_MATRIX)


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Parse arguments, print the selection, and exit 0."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--mode",
        choices=("files", "extras", "json", "matrix"),
        default="files",
        help="output format (default: files, one test path per line)",
    )
    parser.add_argument(
        "--base",
        default="origin/master",
        help="git revision to diff against (default: origin/master)",
    )
    parser.add_argument(
        "--full",
        action="store_true",
        help="force the full selection without consulting git",
    )
    parser.add_argument(
        "--repo-root",
        default=None,
        help="repository root (default: the checkout containing this script)",
    )
    args = parser.parse_args(argv)
    root = args.repo_root or default_repo_root()
    if args.mode == "matrix":
        matrix = select_matrix(root, base=args.base, force_full=args.full)
        print(json.dumps(matrix))
        return 0
    selection = select(root, base=args.base, force_full=args.full)
    if args.mode == "json":
        print(json.dumps(selection))
    elif args.mode == "extras":
        print(",".join(selection["extras"]))
    else:
        for test in selection["tests"]:
            print(test)
    return 0


if __name__ == "__main__":
    sys.exit(main())
