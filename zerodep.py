"""zerodep CLI — copy zero-dependency Python modules into your project.

Usage::

    python zerodep.py list                  # list available modules
    python zerodep.py info <module>         # module details + deps
    python zerodep.py add <module> [...]    # copy modules to cwd
    python zerodep.py update --all          # update all outdated modules
    python zerodep.py status                # installed modules + local state
    python zerodep.py remove <module>       # remove installed module files
    python zerodep.py search <term>         # search module names and descriptions
    python zerodep.py outdated              # check local files for updates
    python zerodep.py outdated --json       # machine-readable output
    python zerodep.py manifest              # regenerate manifest.json

Requires Python 3.10+, zero external dependencies.
"""

from __future__ import annotations

__version__ = "2026.12.24.1"

import argparse
import ast
import difflib
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import textwrap
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from importlib import metadata
from pathlib import Path
from types import ModuleType

# ── Constants ──

REPO_OWNER = "Oaklight"
REPO_NAME = "zerodep"
BRANCH = "master"
RELEASES_API = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/releases/latest"

CACHE_DIR = Path.home() / ".zerodep" / "cache"
MANIFEST_PATH = "manifest.json"
LOCK_FILENAME = "zerodep.lock.json"
LOCK_VERSION = 1
BUNDLE_FORMAT_VERSION = 1
LATEST_RELEASE_TTL = 3600  # seconds


def _sources_for(ref: str) -> list[str]:
    """Return fetch URLs for *ref* (a tag, branch, or commit)."""
    return [
        f"https://cdn.jsdelivr.net/gh/{REPO_OWNER}/{REPO_NAME}@{ref}/{{path}}",
        f"https://fastly.jsdelivr.net/gh/{REPO_OWNER}/{REPO_NAME}@{ref}/{{path}}",
        f"https://raw.githubusercontent.com/{REPO_OWNER}/{REPO_NAME}/{ref}/{{path}}",
    ]


# Modules where the directory name != file name (multi-file or renamed)
# Discovered automatically during manifest generation.


# ── Network ──


def _fetch_url(url: str, timeout: int = 15) -> bytes:
    """Fetch raw bytes from a URL using urllib."""
    req = urllib.request.Request(url, headers={"User-Agent": "zerodep-cli"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def _ref_cache_dir(ref: str) -> Path:
    """Return the cache directory for *ref*, safe for the filesystem."""
    safe = re.sub(r"[^A-Za-z0-9._-]+", "_", ref)
    if not safe or safe in {".", ".."}:
        safe = "default"
    return CACHE_DIR / "refs" / safe


def _fetch_with_fallback(
    path: str, *, offline: bool = False, ref: str | None = None
) -> bytes:
    """Try sources in order, cache result, fall back to cache."""
    ref = ref or BRANCH
    cache_file = _ref_cache_dir(ref) / path
    if offline:
        if cache_file.exists():
            return cache_file.read_bytes()
        _die(f"offline mode: {path!r} not found in cache ({cache_file})")

    for src in _sources_for(ref):
        url = src.format(path=path)
        try:
            data = _fetch_url(url)
            cache_file.parent.mkdir(parents=True, exist_ok=True)
            cache_file.write_bytes(data)
            return data
        except (urllib.error.URLError, OSError, TimeoutError):
            continue

    # All sources failed — try cache
    if cache_file.exists():
        _warn(f"network unavailable, using cached {path}")
        return cache_file.read_bytes()

    _die(
        f"could not fetch {path!r} at {ref!r} from any source and no cache exists.\n"
        "  Check your network or use --offline with a populated cache."
    )
    return b""  # unreachable, for type checker


def _resolve_ref(
    explicit: str | None, *, offline: bool = False, local: bool = False
) -> str:
    """Resolve the source ref: explicit flag, latest release, or CLI tag.

    Installed CLIs pin to the latest published release (cached for an hour)
    instead of the mutable ``master`` branch.  Contributors running from a
    checkout can still pass ``--ref master`` or ``--local``.
    """
    if explicit:
        return explicit
    if local:
        # A checkout uses its own manifest and files; no release lookup.
        return BRANCH
    cache = CACHE_DIR / "latest_release.json"
    cached: str | None = None
    if cache.exists():
        try:
            payload = json.loads(cache.read_text())
            cached = payload.get("tag")
            age = time.time() - float(payload.get("fetched", 0))
            if cached and age < LATEST_RELEASE_TTL:
                return cached
        except (OSError, ValueError):
            cached = None
    if not offline:
        try:
            payload = json.loads(_fetch_url(RELEASES_API))
            tag = payload.get("tag_name")
            if tag:
                cache.parent.mkdir(parents=True, exist_ok=True)
                cache.write_text(json.dumps({"tag": tag, "fetched": time.time()}))
                return tag
        except (urllib.error.URLError, OSError, TimeoutError, ValueError):
            pass
    if cached:
        _warn(f"could not confirm the latest release; using cached {cached}")
        return cached
    if not offline:
        _warn(f"could not resolve the latest release; using v{__version__}")
    return f"v{__version__}"


def _load_manifest(
    *,
    offline: bool = False,
    local: bool = False,
    ref: str | None = None,
) -> dict:
    """Load manifest.json from network/cache or local file."""
    if local:
        # --local reads the checkout beside this CLI, never the network, so
        # what gets vendored can be verified against a tree the user owns.
        cli_root = Path(__file__).resolve().parent
        local_path = cli_root / MANIFEST_PATH
        if not local_path.is_file():
            if (cli_root / "pyproject.toml").is_file():
                _die(
                    f"local {MANIFEST_PATH} not found in {cli_root}.\n"
                    f"  Run 'cd {cli_root} && python -m zerodep manifest' "
                    "first."
                )
            # Suggesting 'zerodep manifest' here would send an installed CLI
            # to whatever catalog the CWD resolves to, which is not the tree
            # --local means.
            _die(
                f"--local reads the checkout this CLI belongs to, but this CLI "
                f"is installed ({cli_root}).\n"
                "  Run the checkout's own CLI instead, or drop --local to "
                "resolve the manifest from a release."
            )
        return json.loads(local_path.read_text())

    data = _fetch_with_fallback(MANIFEST_PATH, offline=offline, ref=ref)
    return json.loads(data)


# ── Dependency Resolution ──


def _resolve_deps(
    names: list[str],
    manifest: dict,
    *,
    no_deps: bool = False,
) -> list[str]:
    """Topological resolve: return ordered list of modules to copy."""
    modules = manifest["modules"]
    resolved: list[str] = []
    seen: set[str] = set()

    def _visit(name: str) -> None:
        if name in seen:
            return
        if name not in modules:
            _die(
                f"unknown module: {name!r}. "
                "Run 'zerodep list' to see available modules."
            )
        seen.add(name)
        if not no_deps:
            for dep in modules[name].get("deps", []):
                _visit(dep)
        resolved.append(name)

    for n in names:
        _visit(n)
    return resolved


def _build_reverse_deps(modules: dict) -> dict[str, list[str]]:
    """Build a mapping from each module to the list of modules that depend on it."""
    reverse: dict[str, list[str]] = {}
    for mod_name, mod in modules.items():
        for dep in mod.get("deps", []):
            reverse.setdefault(dep, []).append(mod_name)
    return reverse


def _transitive_dependents(
    seeds: set[str], reverse_deps: dict[str, list[str]]
) -> set[str]:
    """BFS from *seeds* through *reverse_deps* to find all affected modules."""
    visited = set(seeds)
    queue = list(seeds)
    i = 0
    while i < len(queue):
        mod = queue[i]
        i += 1
        for dep in reverse_deps.get(mod, []):
            if dep not in visited:
                visited.add(dep)
                queue.append(dep)
    return visited


def _is_calver_tag(tag: str) -> bool:
    """Return True if *tag* looks like a CalVer release (vYYYY.*)."""
    return bool(re.match(r"^v20\d{2}\.", tag))


def _list_release_tags(repo_root: Path) -> list[str]:
    """Return CalVer release tags sorted by version descending.

    Excludes legacy project-level SemVer tags (v0.x.y) whose version
    numbers overlap with per-module SemVer and cause false positives in
    change detection.
    """
    try:
        result = subprocess.run(
            ["git", "tag", "--sort=-version:refname"],
            cwd=repo_root,
            capture_output=True,
            text=True,
            timeout=5,
        )
        if result.returncode == 0:
            return [
                t for t in result.stdout.strip().splitlines() if t and _is_calver_tag(t)
            ]
    except subprocess.SubprocessError:
        pass
    return []


def _git_show_at_tag(repo_root: Path, tag: str, filepath: str) -> str | None:
    """Return file content at a given git tag, or None if unavailable."""
    try:
        result = subprocess.run(
            ["git", "show", f"{tag}:{filepath}"],
            cwd=repo_root,
            capture_output=True,
            text=True,
            timeout=5,
        )
        return result.stdout if result.returncode == 0 else None
    except subprocess.SubprocessError:
        return None


def _parse_semver(version: str) -> tuple[int, ...]:
    """Parse a SemVer string into a comparable tuple."""
    return tuple(int(x) for x in version.split("."))


_VersionKey = tuple[tuple[int, ...], int, tuple[tuple[int, int, str], ...]]


def _parse_version(value: object) -> _VersionKey | None:
    """Parse a version into a SemVer-compatible sort key.

    Accepts an optional ``v`` prefix, prerelease identifiers, and build
    metadata.  The core must be dotted integers; anything else returns None.
    """
    text = str(value).strip()
    if text[:1] in {"v", "V"}:
        text = text[1:]
    text = text.split("+", 1)[0]
    core, separator, prerelease = text.partition("-")
    try:
        core_key = tuple(int(part) for part in core.split("."))
    except (TypeError, ValueError):
        return None
    if not core_key:
        return None
    if len(core_key) < 3:
        core_key = core_key + (0,) * (3 - len(core_key))
    if not separator:
        return (core_key, 1, ())
    identifiers: list[tuple[int, int, str]] = []
    for part in prerelease.split("."):
        if part.isdigit():
            identifiers.append((0, int(part), ""))
        else:
            identifiers.append((1, 0, part))
    return (core_key, 0, tuple(identifiers))


def _compare_versions(installed: object, latest: object) -> int | None:
    """Compare two versions, or return None when either cannot be parsed."""
    left = _parse_version(installed)
    right = _parse_version(latest)
    if left is None or right is None:
        return None
    return (left > right) - (left < right)


def _is_newer_version(installed: object, latest: object) -> bool:
    """Return whether the installed version is newer than the upstream one."""
    return _compare_versions(installed, latest) == 1


def _is_same_version(left: object, right: object) -> bool:
    """Return whether two versions are equal after SemVer normalization."""
    comparison = _compare_versions(left, right)
    if comparison is not None:
        return comparison == 0
    left_text = "" if left is None else str(left)
    right_text = "" if right is None else str(right)
    return bool(left_text) and left_text == right_text


def _find_changed_modules(repo_root: Path, modules: dict) -> dict[str, str]:
    """Detect which modules have been modified since their declared version tag.

    Searches all release tags (newest first) for one where the file has
    matching frontmatter version, then compares content hashes.

    If no tag matches the current version, checks whether the version was
    already bumped relative to the latest tagged version (prevents
    double-bumping when a manual bump precedes the release workflow).

    Returns:
        Dict mapping module name to status: "up-to-date", "modified", "new",
        or "error".
    """
    all_tags = _list_release_tags(repo_root)
    status_map: dict[str, str] = {}

    for mod_name, mod in sorted(modules.items()):
        version = mod["version"]
        primary_file = mod["primary_file"]

        # Search all release tags (newest first) for one where the file
        # has matching frontmatter version.
        tag_content = None
        for tag in all_tags:
            candidate = _git_show_at_tag(repo_root, tag, primary_file)
            if candidate is not None:
                tag_meta = _extract_frontmatter(candidate)
                if tag_meta.get("version") == version:
                    tag_content = candidate
                    break

        if tag_content is None:
            # No tag has this version — check if it was already bumped
            # (or reverted).  Search tags for the latest tagged version
            # of this module.  Any version difference (up *or* down)
            # means the version was intentionally changed.
            version_changed = False
            found_in_any_tag = False
            for tag in all_tags:
                candidate = _git_show_at_tag(repo_root, tag, primary_file)
                if candidate is not None:
                    found_in_any_tag = True
                    tag_meta = _extract_frontmatter(candidate)
                    tag_ver = tag_meta.get("version")
                    if tag_ver:
                        try:
                            if _parse_semver(version) != _parse_semver(tag_ver):
                                version_changed = True
                        except (ValueError, TypeError):
                            pass
                    break  # only check the latest tag
            if version_changed:
                status_map[mod_name] = "up-to-date"
            elif found_in_any_tag:
                status_map[mod_name] = "modified"
            elif version == "0.0.0":
                # Scaffold sentinel — never bumped
                status_map[mod_name] = "new"
            else:
                # Not in any tag but version is non-zero — user already
                # bumped manually before the first release.
                status_map[mod_name] = "up-to-date"
            continue

        tag_hash = _normalized_hash(tag_content)
        cur_hash = _normalized_hash(
            (repo_root / primary_file).read_text(encoding="utf-8")
        )
        status_map[mod_name] = "up-to-date" if tag_hash == cur_hash else "modified"
    return status_map


def _find_test_file(mod_name: str, modules: dict, repo_root: Path) -> Path | None:
    """Locate the correctness test file for a module."""
    primary = modules[mod_name].get("primary_file", modules[mod_name]["files"][0])
    mod_dir = repo_root / Path(primary).parent
    matches = sorted(mod_dir.glob("test_*_correctness.py"))
    return matches[0] if matches else None


# ── Manifest Generation ──

# Directories/files to skip when scanning for modules
_SKIP_DIRS = {
    "build",
    "dist",
    "docs_en",
    "docs_zh",
    "plans",
    "_scripts",
    ".git",
    ".github",
    "__pycache__",
    ".pytest_cache",
    ".ruff_cache",
    "site",
}


def _content_hash_from_string(source: str) -> str:
    """Return SHA-256 hex digest of *source* with the frontmatter block stripped.

    The ``# /// zerodep`` … ``# ///`` block is excluded so that metadata-only
    changes (version bumps, tier reclassification) do not alter the hash.
    """
    lines = source.splitlines(keepends=True)
    filtered: list[str] = []
    in_block = False
    for line in lines:
        stripped = line.strip()
        if stripped == "# /// zerodep":
            in_block = True
            continue
        if in_block and stripped == "# ///":
            in_block = False
            continue
        if not in_block:
            filtered.append(line)
    return hashlib.sha256("".join(filtered).encode("utf-8")).hexdigest()


def _content_hash(filepath: Path) -> str:
    """Return SHA-256 hex digest of *filepath* with the frontmatter block stripped."""
    return _content_hash_from_string(filepath.read_text(encoding="utf-8"))


def _git_last_updated(filepath: Path, repo_root: Path) -> str | None:
    """Return the ISO 8601 author-date of the last commit touching *filepath*."""
    try:
        result = subprocess.run(
            ["git", "log", "-1", "--format=%aI", "--", str(filepath)],
            cwd=repo_root,
            capture_output=True,
            text=True,
            timeout=5,
        )
        ts = result.stdout.strip()
        if not ts:
            return None
        # Git emits UTC as "Z" in some versions and "+00:00" in others;
        # canonicalize so regenerating the manifest is reproducible.
        try:
            return datetime.fromisoformat(ts.replace("Z", "+00:00")).isoformat()
        except ValueError:
            return ts
    except (subprocess.SubprocessError, FileNotFoundError):
        return None


def _find_module_py_files(directory: Path) -> list[Path]:
    """Return sorted non-test ``.py`` files in *directory*."""
    return sorted(
        f
        for f in directory.glob("*.py")
        if not f.name.startswith("test_")
        and not f.name.startswith("benchmark_")
        and f.name != "conftest.py"
    )


def _find_primary_file(py_files: list[Path], dir_name: str) -> Path:
    """Pick the primary module file from *py_files*.

    Prefers the file whose stem matches *dir_name*; falls back to the first
    file in the sorted list.
    """
    for f in py_files:
        if f.stem == dir_name:
            return f
    return py_files[0]


def _build_module_entry(primary: Path, py_files: list[Path], repo_root: Path) -> dict:
    """Build a manifest entry dict from the primary module file."""
    source = primary.read_text(encoding="utf-8")
    meta = _extract_frontmatter(source)
    return {
        "description": _extract_docstring_first_line(source) or "",
        "files": [str(f.relative_to(repo_root)) for f in py_files],
        "primary_file": str(primary.relative_to(repo_root)),
        "version": meta.get("version", "0.0.0"),
        "deps": meta.get("deps", []),
        "tier": meta.get("tier", ""),
        "category": meta.get("category", ""),
        "last_updated": _git_last_updated(primary, repo_root),
        "content_hash": _content_hash(primary),
    }


_PROJECT_SECTION_RE = re.compile(
    r"^\[project\]\s*$(.*?)(?=^\[|\Z)", re.MULTILINE | re.DOTALL
)
_PROJECT_NAME_RE = re.compile(r'^\s*name\s*=\s*"([^"]*)"', re.MULTILINE)


def _is_bootstrap_tree(directory: Path) -> bool:
    """True for a checkout that has no catalog yet.

    ``zerodep manifest`` creates ``manifest.json``, so requiring the file
    would make the command that generates the marker depend on it.  A tree
    carrying the CLI and its own ``pyproject.toml`` counts before the file
    exists; an installed CLI has no ``pyproject.toml`` beside it, so
    site-packages stays out.
    """
    if not (directory / "zerodep.py").is_file():
        return False
    try:
        text = (directory / "pyproject.toml").read_text(encoding="utf-8")
    except OSError:
        return False
    section = _PROJECT_SECTION_RE.search(text)
    if section is None:
        return False
    name = _PROJECT_NAME_RE.search(section.group(1))
    return name is not None and name.group(1) == "zerodep"


def _is_catalog_root(directory: Path) -> bool:
    """True when ``directory`` is a zerodep catalog.

    The filename alone proves nothing: WebExtensions, PWAs and npm packages
    all ship a ``manifest.json``, so the file must parse as a zerodep
    manifest and at least one module it lists must exist on disk.  A manifest
    whose modules are all absent describes some other tree and must not
    capture a command that merely runs below it, which is how a stray copy
    ended up being rewritten from 49 modules to none.
    """
    manifest = directory / MANIFEST_PATH
    if not manifest.is_file():
        return _is_bootstrap_tree(directory)
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    modules = data.get("modules") if isinstance(data, dict) else None
    if not isinstance(modules, dict):
        return False
    if not modules:
        return _is_bootstrap_tree(directory)
    for entry in modules.values():
        if not isinstance(entry, dict):
            continue
        # primary_file arrived in 2026.10.23.1; older catalogues list only
        # ``files``, and a checkout of those tags is still a catalogue.
        primary = entry.get("primary_file")
        if not isinstance(primary, str):
            files = entry.get("files")
            primary = files[0] if isinstance(files, list) and files else None
        if isinstance(primary, str) and (directory / primary).is_file():
            return True
    return False


def _nearest_catalog_root(start: Path) -> Path | None:
    """Return the nearest directory at or above ``start`` that is a catalog."""
    for directory in (start, *start.parents):
        if _is_catalog_root(directory):
            return directory
    return None


def _require_source_tree(command: str) -> Path:
    """Return the catalog root a source-inspecting command must operate on.

    The catalog root is the checkout containing ``manifest.json``.  Prefer the
    one containing the current directory, so an installed CLI can manage a
    checkout without ``python -m zerodep``; fall back to the directory holding
    this CLI, which is the catalog when the CLI runs from a checkout itself.

    Commands outside a catalog used to scan whatever directory the CLI lived
    in.  With an installed CLI that is ``site-packages``, where every package
    directory looks like a zerodep module, so the commands reported hundreds
    of unrelated modules instead of refusing.  ``manifest.json`` is the marker
    because it is the catalog itself: a directory that merely has a
    ``pyproject.toml`` is some other project, not this one.

    Args:
        command: subcommand name, used in the error message.

    Returns:
        The resolved catalog root.
    """
    cwd_root = _nearest_catalog_root(Path.cwd())
    cli_root = Path(__file__).resolve().parent
    # Same predicate as the CWD side, so a checkout of an old tag and a
    # checkout that has not generated its manifest yet both work when the CLI
    # is run from outside the tree.
    cli_root_is_catalog = _is_catalog_root(cli_root)

    if cwd_root is None and not cli_root_is_catalog:
        _die(
            f"{command} inspects the zerodep source tree, but no directory "
            f"above {Path.cwd()} holds a zerodep {MANIFEST_PATH} and this CLI "
            f"is not part of a checkout ({cli_root}).\n"
            f"  Run it from a checkout: cd /path/to/zerodep && "
            f"python -m zerodep {command}"
        )
    if cwd_root is not None and cli_root_is_catalog and cwd_root != cli_root:
        # Writing commands (manifest, bump, new) would silently edit a tree
        # the user may not have meant, so say which one is being used.
        _warn(
            f"using the catalog at {cwd_root}, not the one beside this CLI ({cli_root})"
        )
    return cwd_root if cwd_root is not None else cli_root


def _scan_modules(repo_root: Path) -> dict:
    """Scan repo recursively for module directories and extract metadata.

    A directory is considered a module if it contains non-test ``.py`` files.
    The module name is the leaf directory name (e.g. ``network/httpclient/``
    registers as ``httpclient``).  Intermediate grouping directories that
    contain no ``.py`` files are traversed but not registered.
    """
    modules: dict[str, dict] = {}

    def _walk(directory: Path) -> None:
        for entry in sorted(directory.iterdir()):
            if (
                not entry.is_dir()
                or entry.name.startswith(".")
                or entry.name in _SKIP_DIRS
            ):
                continue

            py_files = _find_module_py_files(entry)
            if py_files:
                mod_name = entry.name
                if mod_name in modules:
                    prev_dir = str(Path(modules[mod_name]["files"][0]).parent)
                    cur_dir = str(entry.relative_to(repo_root))
                    _warn(
                        f"duplicate module name {mod_name!r}: "
                        f"found in {prev_dir} and {cur_dir}, keeping first"
                    )
                else:
                    primary = _find_primary_file(py_files, entry.name)
                    modules[mod_name] = _build_module_entry(
                        primary, py_files, repo_root
                    )

            _walk(entry)

    _walk(repo_root)
    return modules


def _extract_frontmatter(source: str) -> dict[str, str | list]:
    """Extract metadata from ``# /// zerodep`` frontmatter block.

    Parses a PEP 723-style comment block::

        # /// zerodep
        # version = "0.2.0"
        # deps = ["httpclient"]
        # ///

    Returns:
        Dict with parsed key-value pairs (values via ``ast.literal_eval``).
    """
    result: dict[str, str | list] = {}
    in_block = False
    for line in source.splitlines():
        stripped = line.strip()
        if stripped == "# /// zerodep":
            in_block = True
            continue
        if stripped == "# ///" and in_block:
            break
        if in_block and stripped.startswith("# "):
            content = stripped[2:]
            if "=" in content:
                key, _, val = content.partition("=")
                key = key.strip()
                val = val.strip()
                try:
                    result[key] = ast.literal_eval(val)
                except (ValueError, SyntaxError):
                    result[key] = val
    return result


def _extract_docstring_first_line(source: str) -> str | None:
    """Extract the first line of the module docstring."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return None
    if (
        tree.body
        and isinstance(tree.body[0], ast.Expr)
        and isinstance(tree.body[0].value, ast.Constant)
        and isinstance(tree.body[0].value.value, str)
    ):
        first_line = tree.body[0].value.value.strip().split("\n")[0]
        # Remove trailing period/dash fragments
        return first_line.rstrip(".")
    return None


def _generate_manifest(repo_root: Path) -> dict:
    """Generate the full manifest dict.

    ``primary_file`` is published because ``content_hash`` covers that file
    only; consumers need it to know which file the hash describes.
    """
    return {
        "version": "1",
        "generated": datetime.now(timezone.utc).isoformat(),
        "modules": _scan_modules(repo_root),
    }


# ── Output Helpers ──


def _die(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def _warn(msg: str) -> None:
    print(f"warning: {msg}", file=sys.stderr)


def _ok(msg: str) -> None:
    print(msg)


# Module rename/replacement map: old_name -> new_name
_REPLACED_BY: dict[str, str] = {
    "jsonc": "jsonx",
}


# ── Config ──


_TOOL_ZERODEP_RE = re.compile(
    r"^\[tool\.zerodep\]\s*$"
    r"(.*?)"
    r"(?=^\[|\Z)",
    re.MULTILINE | re.DOTALL,
)
_KV_RE = re.compile(r'^([\w-]+)\s*=\s*"([^"]*)"', re.MULTILINE)


def _read_config() -> dict:
    """Read ``[tool.zerodep]`` from ``pyproject.toml`` in CWD, if available.

    Uses a lightweight regex parser instead of ``tomllib`` so the CLI
    stays zero-dependency and works on Python 3.10+.
    """
    pyproject = Path("pyproject.toml")
    if not pyproject.exists():
        return {}
    try:
        text = pyproject.read_text(encoding="utf-8")
    except OSError as exc:
        _warn(f"cannot read pyproject.toml: {exc}")
        return {}
    m = _TOOL_ZERODEP_RE.search(text)
    if not m:
        return {}
    return dict(_KV_RE.findall(m.group(1)))


def _resolve_dir(args: argparse.Namespace) -> str:
    """Return the target directory, falling back to ``[tool.zerodep]`` config.

    Parser defaults for ``-d/--dir`` should use ``default=None`` so this
    function can distinguish "user passed -d" from "default".
    """
    if args.dir is not None:
        return args.dir
    vendor_dir = _read_config().get("vendor-dir")
    if vendor_dir:
        return vendor_dir
    return "."


# ── Lock file ──

STATE_UP_TO_DATE = "up-to-date"
STATE_OUTDATED = "outdated"
STATE_MODIFIED = "locally-modified"
STATE_CONFLICT = "conflict"
STATE_MISSING = "missing"
STATE_REMOVED = "upstream-removed"
STATE_UNVERIFIED = "unverified"
STATE_NEWER = "newer-than-upstream"
STATE_VERSION_UNKNOWN = "version-uncomparable"


def _sha256_text(text: str) -> str:
    """Return the SHA-256 of the exact bytes written for a module file."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _lock_path(target: Path) -> Path:
    return target / LOCK_FILENAME


def _load_lock(target: Path) -> dict | None:
    """Load ``zerodep.lock.json`` from *target*, or None when absent."""
    path = _lock_path(target)
    if not path.exists():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        _die(f"cannot read {path}: {exc}")
    if not isinstance(data, dict) or data.get("lock_version") != LOCK_VERSION:
        _die(
            f"unsupported lock file {path} "
            f"(expected lock_version {LOCK_VERSION}); delete it and reinstall"
        )
    data.setdefault("modules", {})
    return data


def _save_lock(target: Path, lock: dict) -> None:
    """Write the lock atomically."""
    lock["source"] = {
        "repo": f"{REPO_OWNER}/{REPO_NAME}",
        "ref": lock.get("source", {}).get("ref", BRANCH),
    }
    path = _lock_path(target)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(lock, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    tmp.replace(path)


def _module_local_paths(mod_name: str, manifest: dict, target: Path) -> dict[str, Path]:
    """Map module-relative names to existing local paths (flat or nested)."""
    found: dict[str, Path] = {}
    for rel in manifest["modules"].get(mod_name, {}).get("files", []):
        filename = Path(rel).name
        for candidate in (target / filename, target / mod_name / filename):
            if candidate.exists():
                found[filename] = candidate
                break
    return found


def _bootstrap_entries(manifest: dict, target: Path) -> dict:
    """Build lock entries from modules already present in *target*.

    A lock may only record bytes that provably came from upstream, so a
    module is adopted only when its content matches the manifest exactly.
    Anything else -- an older copy, a locally patched copy, or an older copy
    that was also patched -- is left untracked: ``status`` reports it as
    ``unverified`` and ``update`` will not overwrite it without ``--force``.
    """
    entries: dict[str, dict] = {}
    modules = manifest["modules"]
    for mod_name, mod in sorted(modules.items()):
        paths = _module_local_paths(mod_name, manifest, target)
        if not paths:
            continue
        files: dict[str, str] = {}
        primary_text: str | None = None
        for filename, path in paths.items():
            try:
                text = path.read_text(encoding="utf-8")
            except OSError:
                continue
            files[path.relative_to(target).as_posix()] = _sha256_text(text)
            if _is_primary_file(filename, mod):
                primary_text = text
        if not files or primary_text is None:
            continue
        if _content_hash_from_string(primary_text) != mod.get("content_hash"):
            continue
        entries[mod_name] = {
            "version": mod.get("version", "?"),
            "upstream_hash": mod.get("content_hash"),
            "requested": True,
            "files": files,
        }
    return entries


def _state_rows(lock: dict | None, manifest: dict, target: Path) -> list[dict]:
    """Return per-module state rows, with or without a lock file."""
    if lock is None:
        return _state_rows_untracked(manifest, target)

    tracked = lock.get("modules", {})
    rows = _tracked_state_rows(tracked, manifest, target)
    # Modules the lock does not cover (legacy or deliberately unadopted
    # installs) stay visible through the version heuristic.
    rows.extend(_state_rows_untracked(manifest, target, skip=set(tracked)))
    return sorted(rows, key=lambda row: row["name"])


def _bundle_upstream_changes(entry: dict, modules: dict) -> tuple[bool, list[str]]:
    """Return whether a bundle's embedded modules changed upstream.

    The second value lists embedded modules that no longer exist in the
    manifest.  A bundle is a single installed unit, so a removed dependency
    makes the bundle stale rather than only that dependency.
    """
    bundle = entry.get("bundle")
    if not isinstance(bundle, dict):
        return False, []
    recorded = bundle.get("modules", {})
    changed = bundle.get("format") != BUNDLE_FORMAT_VERSION
    removed: list[str] = []
    for component, rec in recorded.items():
        latest = modules.get(component)
        if latest is None:
            removed.append(component)
            continue
        if latest.get("content_hash") != rec.get("upstream_hash"):
            changed = True
        if latest.get("version") != rec.get("version"):
            changed = True
    return changed, removed


def _tracked_state_rows(tracked: dict, manifest: dict, target: Path) -> list[dict]:
    """Return state rows for the modules recorded in the lock."""
    modules = manifest["modules"]
    rows: list[dict] = []
    for name, entry in sorted(tracked.items()):
        latest = modules.get(name, {})
        files = entry.get("files", {})
        missing = False
        modified = False
        for rel, recorded in files.items():
            path = _safe_target_path(target, rel)
            if path is None or not path.exists():
                missing = True
                continue
            try:
                current = _sha256_text(path.read_text(encoding="utf-8"))
            except OSError:
                missing = True
                continue
            if current != recorded:
                modified = True
        latest_hash = latest.get("content_hash")
        upstream = bool(latest_hash) and latest_hash != entry.get("upstream_hash")
        comparison = _compare_versions(entry.get("version"), latest.get("version"))
        bundle = entry.get("bundle")
        removed_components: list[str] = []
        if isinstance(bundle, dict):
            bundle_changed, removed_components = _bundle_upstream_changes(
                entry, modules
            )
            upstream = upstream or bundle_changed
        if name not in modules or removed_components:
            state = STATE_REMOVED
        elif upstream and modified:
            state = STATE_CONFLICT
        elif missing:
            state = STATE_MISSING
        elif upstream and comparison == 1:
            state = STATE_NEWER
        elif upstream and comparison is None:
            state = STATE_VERSION_UNKNOWN
        elif upstream:
            state = STATE_OUTDATED
        elif modified:
            state = STATE_MODIFIED
        else:
            state = STATE_UP_TO_DATE
        if isinstance(bundle, dict):
            missing_deps: list[str] = []
        else:
            missing_deps = [dep for dep in latest.get("deps", []) if dep not in tracked]
        row = {
            "name": name,
            "installed_version": entry.get("version"),
            "latest_version": latest.get("version"),
            "state": state,
            "requested": entry.get("requested", True),
            "tracked": True,
            "missing_deps": missing_deps,
        }
        if isinstance(bundle, dict):
            row["bundle"] = {
                "root": bundle.get("root", name),
                "file": bundle.get("file"),
                "modules": sorted(bundle.get("modules", {})),
                "removed_modules": removed_components,
            }
        rows.append(row)
    return rows


def _is_primary_file(name: str, mod: dict) -> bool:
    """Return whether *name* is the module's primary (frontmatter) file.

    A module's ``content_hash`` covers only its primary file, so secondary
    files must not be compared against it. Manifests older than the
    ``primary_file`` field cannot say which file that is; every file is then
    verified, which is correct for the single-file modules they describe.
    """
    primary = mod.get("primary_file")
    return not primary or Path(primary).name == Path(name).name


def _state_rows_untracked(
    manifest: dict, target: Path, *, skip: set[str] | None = None
) -> list[dict]:
    """Infer states by scanning *target* when no lock exists.

    Modules whose content matches upstream are up to date. Anything else is
    reported as ``unverified``: without a recorded baseline an older copy
    cannot be told apart from a locally edited one, so it is never called
    ``outdated`` (which would invite a silent overwrite). Modules named in
    *skip* are already covered by the lock and are left out.
    """
    modules = manifest["modules"]
    present = {n for n in modules if _module_local_paths(n, manifest, target)}
    rows: list[dict] = []
    for name, mod in sorted(modules.items()):
        if skip and name in skip:
            continue
        paths = _module_local_paths(name, manifest, target)
        if not paths:
            continue
        local_ver = "?"
        differs = False
        for filename, path in paths.items():
            if not _is_primary_file(filename, mod):
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except OSError:
                continue
            meta = _extract_frontmatter(text)
            local_ver = str(meta.get("version", local_ver))
            if _content_hash_from_string(text) != mod.get("content_hash"):
                differs = True
        upstream_ver = mod.get("version", "?")
        state = STATE_UNVERIFIED if differs else STATE_UP_TO_DATE
        missing_deps = [d for d in mod.get("deps", []) if d not in present]
        rows.append(
            {
                "name": name,
                "installed_version": local_ver,
                "latest_version": upstream_ver,
                "state": state,
                "requested": True,
                "tracked": False,
                "missing_deps": missing_deps,
            }
        )
    return rows


def _verify_payload(
    remote_path: str, text: str, mod: dict, ref: str, *, local: bool = False
) -> None:
    """Abort when a file does not match the manifest hash."""
    expected = mod.get("content_hash")
    if not expected or not _is_primary_file(remote_path, mod):
        return
    actual = _content_hash_from_string(text)
    if actual != expected:
        hint = " (local checkout is stale; run 'zerodep manifest')" if local else ""
        _die(
            f"integrity check failed for {remote_path} at {ref}: "
            f"expected {expected[:12]}…, got {actual[:12]}…{hint}"
        )


def _find_tracked_conflicts(
    file_plan: list[tuple[str, str, Path]],
    manifest: dict,
    tracked: dict,
    target: Path,
) -> list[Path]:
    """Return destinations whose bytes differ from the recorded baseline.

    Tracked modules are compared byte-for-byte against their recorded hash.
    For untracked modules (legacy installs without a lock) there is no
    baseline, so any file whose primary content differs from upstream is
    treated as an edit: an old file cannot be told apart from an old file
    that was also patched.
    """
    conflicts: list[Path] = []
    modules = manifest["modules"]
    for mod_name, _remote, dest in file_plan:
        if not dest.exists():
            continue
        text = dest.read_text(encoding="utf-8")
        entry = tracked.get(mod_name)
        if entry:
            rel = dest.relative_to(target).as_posix()
            recorded = entry.get("files", {}).get(rel)
            if recorded and _sha256_text(text) != recorded:
                conflicts.append(dest)
            continue
        upstream = modules.get(mod_name, {})
        if not _is_primary_file(Path(dest).name, upstream):
            continue
        if _content_hash_from_string(text) == upstream.get("content_hash"):
            continue
        # Without a recorded baseline an older file is indistinguishable from
        # an older file that was also edited, so any difference is a conflict.
        conflicts.append(dest)
    return conflicts


def _record_modules(
    lock: dict | None,
    manifest: dict,
    writes: dict[str, dict[str, str]],
    *,
    requested: set[str],
    ref: str,
    target: Path,
    bundles: dict[str, dict] | None = None,
    trims: dict[str, dict] | None = None,
) -> None:
    """Write or update the lock after installing *writes*."""
    if lock is None:
        lock = {
            "lock_version": LOCK_VERSION,
            "generated_by": f"zerodep {__version__}",
            "source": {"repo": f"{REPO_OWNER}/{REPO_NAME}", "ref": ref},
            "modules": _bootstrap_entries(manifest, target),
        }
        # Modules written by this run are recorded below, not adopted.
        for name in writes:
            lock["modules"].pop(name, None)
    # The stamp records the CLI that last wrote the lock; without refreshing
    # it, a lock created once by an old release keeps claiming that release
    # forever, even after every module has been updated by a newer one.
    lock["generated_by"] = f"zerodep {__version__}"
    lock["source"] = {"repo": f"{REPO_OWNER}/{REPO_NAME}", "ref": ref}
    modules_data = manifest["modules"]
    bundle_meta = bundles or {}
    trim_meta = trims or {}
    for name, files in writes.items():
        entry = lock["modules"].get(name, {})
        entry["version"] = modules_data[name].get("version")
        entry["upstream_hash"] = modules_data[name].get("content_hash")
        entry["files"] = files
        entry["requested"] = bool(entry.get("requested")) or name in requested
        if name in bundle_meta:
            entry["bundle"] = bundle_meta[name]
            entry.pop("trim", None)
        else:
            entry.pop("bundle", None)
            if name in trim_meta:
                entry["trim"] = trim_meta[name]
            else:
                entry.pop("trim", None)
        lock["modules"][name] = entry
    lock["source"] = {"repo": f"{REPO_OWNER}/{REPO_NAME}", "ref": ref}
    _save_lock(target, lock)


# ── Commands ──


def _module_summary(name: str, mod: dict) -> dict:
    """Return the machine-readable view of one module."""
    return {
        "name": name,
        "version": mod.get("version", "?"),
        "tier": mod.get("tier", ""),
        "category": mod.get("category", ""),
        "description": mod.get("description", ""),
        "deps": list(mod.get("deps", [])),
    }


def cmd_list(args: argparse.Namespace) -> None:
    """List available modules, optionally filtered by category."""
    manifest = _load_manifest(offline=args.offline, local=args.local, ref=args.ref)
    modules = manifest["modules"]
    category = args.category

    if category is not None:
        known = sorted({m.get("category", "") for m in modules.values()} - {""})
        if category not in known:
            _die(
                f"unknown category: {category!r}. "
                f"Available: {', '.join(known) or '(none)'}"
            )
        modules = {n: m for n, m in modules.items() if m.get("category") == category}

    if args.json_output:
        print(
            json.dumps(
                {
                    "modules": [
                        _module_summary(n, m) for n, m in sorted(modules.items())
                    ],
                    "count": len(modules),
                    "category": category,
                }
            )
        )
        return

    if not modules:
        if category is not None:
            _ok(f"No modules in category {category!r}.")
        else:
            _ok("No modules found.")
        return

    # Canonical category display order
    _CATEGORY_ORDER = [
        "network",
        "protocol",
        "serialization",
        "validation",
        "text",
        "config",
        "terminal",
        "crypto",
        "image",
        "process",
        "storage",
        "devtools",
    ]
    _CATEGORY_LABELS = {
        "network": "Network",
        "protocol": "Agent Protocols",
        "serialization": "Serialization",
        "validation": "Validation",
        "text": "Text & Search",
        "config": "Configuration",
        "terminal": "Terminal",
        "crypto": "Crypto",
        "image": "Image",
        "process": "Process",
        "storage": "Storage",
        "devtools": "Dev Tools",
    }

    # Group modules by category
    by_category: dict[str, list[str]] = {}
    for name, mod in modules.items():
        cat = mod.get("category", "")
        by_category.setdefault(cat, []).append(name)

    # Column widths
    name_w = max(len(n) for n in modules)
    ver_w = max(len(m.get("version", "")) for m in modules.values())
    tier_w = max(len(m.get("tier", "")) for m in modules.values())
    tier_w = max(tier_w, len("Tier"))

    # Ordered categories (known first, then unknown)
    ordered_cats = [c for c in _CATEGORY_ORDER if c in by_category]
    for c in sorted(by_category):
        if c not in ordered_cats:
            ordered_cats.append(c)

    cat_count = 0
    for cat in ordered_cats:
        names = sorted(by_category[cat])
        label = _CATEGORY_LABELS.get(cat, cat or "Uncategorized")
        if cat_count > 0:
            _ok("")
        _ok(f"  {label}")
        for name in names:
            mod = modules[name]
            ver = mod.get("version", "?")
            tier = mod.get("tier", "")
            desc = mod.get("description", "")
            max_desc = (
                shutil.get_terminal_size((80, 24)).columns
                - name_w
                - ver_w
                - tier_w
                - 16
            )
            if max_desc > 10 and len(desc) > max_desc:
                desc = desc[: max_desc - 3] + "..."
            _ok(f"    {name:<{name_w}}  {ver:<{ver_w}}  {tier:<{tier_w}}  {desc}")
        cat_count += 1

    cats_shown = len([c for c in ordered_cats if by_category.get(c)])
    _ok(f"\n  {len(modules)} modules available ({cats_shown} categories)")


def cmd_search(args: argparse.Namespace) -> None:
    """Search modules by name, description, category, tier, or dependency."""
    manifest = _load_manifest(offline=args.offline, local=args.local, ref=args.ref)
    terms = [term.lower() for term in args.terms]
    hits: dict[str, dict] = {}
    for name, mod in sorted(manifest["modules"].items()):
        fields = [
            name,
            mod.get("description", ""),
            mod.get("category", ""),
            mod.get("tier", ""),
            *mod.get("deps", []),
        ]
        haystack = " ".join(fields).lower()
        if all(term in haystack for term in terms):
            hits[name] = mod

    if args.json_output:
        print(
            json.dumps(
                {
                    "modules": [_module_summary(n, m) for n, m in hits.items()],
                    "count": len(hits),
                    "terms": args.terms,
                }
            )
        )
        return

    if not hits:
        _ok(f"No modules match {' '.join(args.terms)!r}.")
        return

    name_w = max(len(n) for n in hits)
    ver_w = max(len(m.get("version", "")) for m in hits.values())
    for name in hits:
        mod = hits[name]
        _ok(
            f"  {name:<{name_w}}  {mod.get('version', '?'):<{ver_w}}  "
            f"{mod.get('description', '')}"
        )
    _ok(f"\n  {len(hits)} module(s) matched")


def cmd_info(args: argparse.Namespace) -> None:
    """Show module details."""
    manifest = _load_manifest(offline=args.offline, local=args.local, ref=args.ref)
    modules = manifest["modules"]
    name = args.module

    if name not in modules:
        _die(f"unknown module: {name!r}. Run 'zerodep list' to see available modules.")

    mod = modules[name]
    _ok(f"Module:      {name}")
    _ok(f"Version:     {mod.get('version', '?')}")
    _ok(f"Category:    {mod.get('category', '(unknown)')}")
    _ok(f"Tier:        {mod.get('tier', '(unknown)')}")
    _ok(f"Description: {mod.get('description', '(none)')}")
    _ok(f"Files:       {', '.join(mod.get('files', []))}")

    deps = mod.get("deps", [])
    if deps:
        _ok(f"Dependencies: {', '.join(deps)}")
        # Show transitive deps
        all_deps = _resolve_deps([name], manifest)
        all_deps.remove(name)
        if all_deps:
            _ok(f"  (transitive: {', '.join(all_deps)})")
    else:
        _ok("Dependencies: none")


def cmd_add(args: argparse.Namespace) -> None:
    """Copy module files to target directory and record them in the lock."""
    manifest = _load_manifest(offline=args.offline, local=args.local, ref=args.ref)

    # Handle replaced modules: rewrite old names to their replacements
    rewritten: list[str] = []
    for mod in args.modules:
        replacement = _REPLACED_BY.get(mod)
        if replacement and replacement in manifest.get("modules", {}):
            _warn(
                f"'{mod}' has been renamed to '{replacement}'. "
                f"Installing '{replacement}' instead."
            )
            rewritten.append(replacement)
        else:
            rewritten.append(mod)
    args.modules = rewritten
    requested = set(rewritten)
    trim_symbols = _parse_trim_symbols(getattr(args, "trim", None))
    trim_roots = (
        {root: trim_symbols for root in dict.fromkeys(args.modules)}
        if trim_symbols
        else {}
    )

    # Resolve dependencies
    to_copy = _resolve_deps(args.modules, manifest, no_deps=args.no_deps)
    modules_data = manifest["modules"]

    # Determine target directory
    target = Path(_resolve_dir(args)).resolve()
    lock = _load_lock(target)
    tracked = (lock or {}).get("modules", {})

    bundle_plan: list[tuple[str, list[str], Path]] = []
    if getattr(args, "bundle", False):
        if args.no_deps:
            _die("--bundle cannot be combined with --no-deps")
        for root in dict.fromkeys(args.modules):
            order = _resolve_deps([root], manifest)
            bundle_plan.append(
                (root, order, _bundle_dest(root, target, nested=args.nested))
            )
        shared: dict[str, int] = {}
        for _root, order, _dest in bundle_plan:
            for dep in order[:-1]:
                shared[dep] = shared.get(dep, 0) + 1
        duplicated = sorted(name for name, count in shared.items() if count > 1)
        if duplicated:
            _warn(
                "multiple bundles embed the same dependencies: "
                f"{', '.join(duplicated)}; each bundle keeps its own copy"
            )
        file_plan = [
            (root, f"{root}/{root}.py", dest) for root, _order, dest in bundle_plan
        ]
    else:
        # Build file list, preserving the layout of already tracked modules
        file_plan = _plan_files(
            to_copy, manifest, target, nested=args.nested, lock=lock
        )
    if not file_plan:
        _ok("Nothing to copy.")
        return

    # Refuse to clobber files that were modified after the last install.
    conflicts = _find_tracked_conflicts(file_plan, manifest, tracked, target)
    if conflicts and not args.force:
        listing = "\n".join(f"  {p}" for p in conflicts)
        _die(
            "refusing to overwrite file(s) that differ from upstream:\n"
            f"{listing}\n"
            "  They may hold local edits. Use --force to replace them, or "
            "move your changes aside first."
        )

    _warn_flat_shadows(
        file_plan,
        target,
        lock,
        requested,
        bundled={root for root, _order, _dest in bundle_plan},
    )

    if args.dry_run:
        _print_add_plan(file_plan, requested, target)
        _ok(f"Would copy {len(file_plan)} file(s) (dry run)")
        return

    if not _confirm_add_plan(
        file_plan, requested, target, yes=args.yes, force=args.force
    ):
        return

    bundles: dict[str, dict] = {}
    trims: dict[str, dict] = {}
    if bundle_plan:
        writes, bundles = _write_bundles(
            bundle_plan,
            manifest,
            target,
            offline=args.offline,
            ref=args.ref,
            local=args.local,
            slices=trim_roots,
        )
    else:
        writes, trims = _write_files(
            file_plan,
            modules_data,
            target,
            offline=args.offline,
            ref=args.ref,
            local=args.local,
            trims=trim_roots,
        )
    if not args.no_lock:
        _record_modules(
            lock,
            manifest,
            writes,
            requested=requested,
            ref=args.ref,
            target=target,
            bundles=bundles,
            trims=trims,
        )

    _ok(f"Copied {sum(len(f) for f in writes.values())} file(s) to {target}")


def _warn_flat_shadows(
    file_plan: list[tuple[str, str, Path]],
    target: Path,
    lock: dict | None = None,
    requested: set[str] | None = None,
    bundled: set[str] | None = None,
) -> None:
    """Warn when a flat copy may shadow an importable top-level module.

    A file written directly into *target* is importable by stem whenever
    *target* is on ``sys.path`` ahead of the original (that is, a vendor
    directory or a checkout root).  If ``find_spec`` already resolves that
    stem elsewhere, the copy can replace it for every importer.

    The check is advisory: it never blocks the copy, and it runs before any
    file is written and independently of ``-y``, so a non-interactive
    install shows it too.
    """
    seen: set[str] = set()
    cli_root = Path(__file__).resolve().parent
    # Deliberately re-checked instead of taken from the caller's manifest
    # load: _is_catalog_root also recognizes a bootstrap tree without a
    # manifest, which the parsed manifest cannot answer.
    checkout_root = cli_root if _is_catalog_root(cli_root) else None
    tracked = (lock or {}).get("modules", {})
    bundle_roots = bundled or set()
    quoted = f'"{target}"'
    warned: list[tuple[str, Path, str, str]] = []
    for mod_name, _remote, dest in file_plan:
        if dest.parent != target:
            continue
        stem = dest.stem
        if stem in seen:
            continue
        seen.add(stem)
        try:
            spec = importlib.util.find_spec(stem)
        except (ImportError, ValueError):
            continue
        if spec is None:
            continue
        origin = spec.origin
        if origin is None:
            locations = list(spec.submodule_search_locations or ())
            if checkout_root is not None:
                # ``python zerodep.py`` puts the checkout first on sys.path,
                # so its module directories look like namespace packages.
                locations = [
                    loc
                    for loc in locations
                    if not Path(loc).resolve().is_relative_to(checkout_root)
                ]
            if not locations:
                continue
            origin = locations[0]
        try:
            if Path(origin).resolve() == dest.resolve():
                continue
        except OSError:
            pass
        warned.append((mod_name, dest, stem, origin))

    for mod_name, dest, stem, origin in warned:
        _warn(
            f"'{dest.name}' may shadow the importable module '{stem}' at "
            f"{origin}.\n"
            f"  When {target} comes before it on sys.path, 'import {stem}' "
            f"loads the copy, not that module."
        )
    if not warned:
        return

    # One consolidated remedy for the run.  Removing only one module leaves
    # the others tracked flat, and the lock keeps that layout, so the set
    # that must be removed is every requested module plus every warned
    # module the lock already tracks.
    if requested:
        remove = sorted(set(requested) | {name for name, _, _, _ in warned})
        # Only a module whose tracked layout is flat has to be removed for
        # --nested to take effect; dropping a nested one would churn files.
        remove = [
            name
            for name in remove
            if any(
                len(Path(rel).parts) == 1
                for rel in tracked.get(name, {}).get("files", {})
            )
        ]
        add = " ".join(sorted(requested))
        bundle_flag = (
            " --bundle" if any(name in bundle_roots for name in requested) else ""
        )
        if remove:
            remedy = (
                f"  Reinstall the set nested: 'zerodep remove "
                f"{' '.join(remove)} -d {quoted}', then 'zerodep add "
                f"{add}{bundle_flag} --nested -d {quoted}' (move local edits "
                f"aside first, or add --force to the remove command to discard "
                f"them)."
            )
        else:
            remedy = (
                f"  Use 'zerodep add {add}{bundle_flag} --nested -d {quoted}' "
                f"to copy into subdirectories."
            )
    else:
        mod_name = warned[0][0]
        bundle_flag = " --bundle" if mod_name in bundle_roots else ""
        locked_flat = any(
            len(Path(rel).parts) == 1
            for rel in tracked.get(mod_name, {}).get("files", {})
        )
        if locked_flat:
            remedy = (
                f"  Reinstall it nested: 'zerodep remove {mod_name} "
                f"-d {quoted}', then 'zerodep add {mod_name}{bundle_flag} "
                f"--nested -d {quoted}'."
            )
        else:
            remedy = (
                f"  Use 'zerodep add {mod_name}{bundle_flag} --nested "
                f"-d {quoted}' to copy into a subdirectory."
            )
    # A remedy block, not a warning of its own: print it without the
    # "warning:" prefix so it reads as advice attached to the lines above.
    print(
        remedy + "\n  Or rename the copied file and import it under that name.",
        file=sys.stderr,
    )


def _print_add_plan(
    file_plan: list[tuple[str, str, Path]],
    requested: set[str],
    target: Path,
) -> None:
    """Print the copy plan."""
    _ok("Will copy:")
    for mod_name, remote, dest in file_plan:
        label = mod_name if mod_name in requested else f"{mod_name} (dependency)"
        cwd = Path.cwd()
        shown = dest.relative_to(cwd) if dest.is_relative_to(cwd) else dest
        _ok(f"  {Path(remote).name:<25s} -> {shown}  [{label}]")
    _ok(f"Target: {target}")

    existing = [dest for _, _, dest in file_plan if dest.exists()]
    if existing:
        _warn(f"{len(existing)} file(s) will be overwritten")


def _confirm_add_plan(
    file_plan: list[tuple[str, str, Path]],
    requested: set[str],
    target: Path,
    *,
    yes: bool,
    force: bool,
) -> bool:
    """Print the copy plan and ask for confirmation; False means abort."""
    if yes:
        return True
    _print_add_plan(file_plan, requested, target)
    if force:
        return True
    answer = input("Continue? [Y/n] ").strip().lower()
    if answer and answer != "y":
        _ok("Aborted.")
        return False
    return True


def _select_update_candidates(
    args: argparse.Namespace,
    rows: dict[str, dict],
    lock: dict | None,
    manifest: dict,
) -> tuple[list[str], list[str], list[str]]:
    """Split the selection into candidates, skipped modules, and removed ones."""
    if args.update_all:
        if args.modules:
            _die("cannot use --all together with explicit module names")
        attention = {n for n, r in rows.items() if r["state"] != STATE_UP_TO_DATE}
        selected = (
            sorted(set(lock["modules"]) | attention) if lock else sorted(attention)
        )
    else:
        if not args.modules:
            _die("provide module names or use --all")
        selected = _resolve_deps(args.modules, manifest, no_deps=args.no_deps)

    # A module can disappear from the index after it was installed; skip it
    # instead of failing the whole update, and let `status` report it.
    removed = [n for n in selected if n not in manifest["modules"]]
    for name in removed:
        _warn(f"{name}: no longer published upstream; skipping")
    selected = [n for n in selected if n in manifest["modules"]]

    # Pull in dependencies that upstream added since the install.
    if not args.no_deps:
        selected = _resolve_deps(selected, manifest)

    # A bundled root already contains its dependency closure.  Do not treat
    # those embedded modules as separately installed modules, unless the user
    # named one explicitly or it is tracked as its own install.
    tracked = (lock or {}).get("modules", {})
    explicit = set(args.modules)
    embedded: set[str] = set()
    for name in selected:
        entry = tracked.get(name, {})
        if isinstance(entry.get("bundle"), dict):
            embedded.update(_resolve_deps([name], manifest))
            embedded.discard(name)
    selected = [
        name
        for name in selected
        if name not in embedded or name in explicit or name in tracked
    ]

    candidates: list[str] = []
    skipped: list[str] = []
    for name in selected:
        row = rows.get(name)
        if row is None:
            # Not installed yet: treat an explicit name as an install request.
            row = {
                "name": name,
                "installed_version": None,
                "latest_version": manifest["modules"].get(name, {}).get("version"),
                "state": STATE_MISSING,
            }
            rows[name] = row
        if row["state"] == STATE_UP_TO_DATE:
            continue
        if row["state"] in (
            STATE_MODIFIED,
            STATE_CONFLICT,
            STATE_UNVERIFIED,
            STATE_NEWER,
            STATE_VERSION_UNKNOWN,
        ) and (not args.force):
            skipped.append(name)
            continue
        candidates.append(name)
    return candidates, skipped, removed


def _print_update_diff(
    file_plan: list[tuple[str, str, Path]],
    modules_data: dict,
    *,
    offline: bool,
    ref: str,
    local: bool,
) -> None:
    """Write unified diffs for *file_plan* without touching the filesystem."""
    for name, remote, dest in file_plan:
        old = dest.read_text(encoding="utf-8") if dest.exists() else ""
        new = _prepare_file(
            remote, modules_data[name], offline=offline, ref=ref, local=local
        )
        sys.stdout.writelines(
            difflib.unified_diff(
                old.splitlines(keepends=True),
                new.splitlines(keepends=True),
                fromfile=str(dest),
                tofile=f"{dest} (upstream {ref})",
            )
        )


def _write_update_outputs(
    candidates: list[str],
    rows: dict[str, dict],
    manifest: dict,
    target: Path,
    lock: dict | None,
    *,
    nested: bool,
    offline: bool,
    ref: str,
    local: bool,
) -> tuple[dict[str, dict[str, str]], dict[str, dict]]:
    """Write update candidates, rebuilding bundle roots as bundles."""
    tracked = (lock or {}).get("modules", {})
    bundle_roots = [
        name
        for name in candidates
        if isinstance(tracked.get(name, {}).get("bundle"), dict)
    ]
    regular = [name for name in candidates if name not in bundle_roots]
    file_plan = _plan_files(regular, manifest, target, nested=nested, lock=lock)
    bundle_plan = [
        (
            root,
            _resolve_deps([root], manifest),
            _bundle_dest(root, target, nested=nested),
        )
        for root in bundle_roots
    ]
    trim_by_module: dict[str, list[str]] = {}
    for name in regular:
        trim = tracked.get(name, {}).get("trim")
        if isinstance(trim, dict) and trim.get("operations"):
            trim_by_module[name] = list(trim["operations"])
    bundle_slices: dict[str, list[str]] = {}
    for root in bundle_roots:
        bundle = tracked.get(root, {}).get("bundle")
        slice_info = bundle.get("slice") if isinstance(bundle, dict) else None
        if isinstance(slice_info, dict) and slice_info.get("operations"):
            bundle_slices[root] = list(slice_info["operations"])

    shadow_plan = file_plan + [
        (root, f"{root}/{root}.py", dest) for root, _order, dest in bundle_plan
    ]
    _warn_flat_shadows(
        shadow_plan,
        target,
        lock,
        set(candidates),
        bundled=set(bundle_roots),
    )

    writes: dict[str, dict[str, str]] = {}
    bundles: dict[str, dict] = {}
    trims_meta: dict[str, dict] = {}
    if regular:
        regular_writes, trims_meta = _write_files(
            file_plan,
            manifest["modules"],
            target,
            offline=offline,
            ref=ref,
            local=local,
            trims=trim_by_module,
        )
        writes.update(regular_writes)
    if bundle_plan:
        bundle_writes, bundles = _write_bundles(
            bundle_plan,
            manifest,
            target,
            offline=offline,
            ref=ref,
            local=local,
            slices=bundle_slices,
        )
        writes.update(bundle_writes)
    for name in candidates:
        row = rows[name]
        print(
            f"{name}: {row['installed_version'] or '—'} -> "
            f"{row['latest_version'] or '—'}  updated"
        )
    return writes, bundles, trims_meta


def cmd_update(args: argparse.Namespace) -> None:
    """Update modules, skipping anything modified locally."""
    target = Path(_resolve_dir(args)).resolve()
    manifest = _load_manifest(offline=args.offline, local=args.local, ref=args.ref)
    modules_data = manifest["modules"]
    lock = _load_lock(target)
    rows = {r["name"]: r for r in _state_rows(lock, manifest, target)}

    candidates, skipped, removed = _select_update_candidates(args, rows, lock, manifest)
    for name in skipped:
        row = rows[name]
        state = row["state"]
        if state == STATE_UNVERIFIED:
            hint = "run again with --force to adopt the upstream content"
        elif state == STATE_NEWER:
            hint = "use --force to downgrade to the upstream version"
        elif state == STATE_VERSION_UNKNOWN:
            hint = "cannot compare the versions; use --force to replace the local file"
        else:
            hint = "use --force to overwrite"
        _warn(
            f"{name}: skipped ({state}); locked "
            f"{row['installed_version'] or '—'} vs upstream "
            f"{row['latest_version'] or '—'} at {args.ref}; {hint}"
        )

    for name in candidates:
        row = rows[name]
        if row["state"] == STATE_OUTDATED and _is_same_version(
            row["installed_version"], row["latest_version"]
        ):
            detail = (
                "a bundled module changed upstream; rebuilding the bundle"
                if row.get("bundle")
                else "content differs; updating"
            )
            _warn(
                f"{name}: version {row['latest_version'] or '—'} matches upstream "
                f"at {args.ref}, but {detail}"
            )

    # Diffs are read-only, so preview everything that differs, including the
    # modules an update would currently refuse to touch.
    if args.diff:
        preview = [n for n in dict.fromkeys(candidates + skipped)]
        tracked = (lock or {}).get("modules", {})
        bundled = [
            name
            for name in preview
            if isinstance(tracked.get(name, {}).get("bundle"), dict)
        ]
        preview = [name for name in preview if name not in bundled]
        if preview:
            _print_update_diff(
                _plan_files(preview, manifest, target, nested=args.nested, lock=lock),
                modules_data,
                offline=args.offline,
                ref=args.ref,
                local=args.local,
            )
        for name in bundled:
            print(f"{name}: bundle would be rebuilt")
        return

    if args.check:
        if not (candidates or skipped or removed):
            _ok("All modules are up-to-date.")
            return
        for name in candidates:
            row = rows[name]
            print(
                f"{name}: {row['state']} "
                f"{row['installed_version'] or '—'} -> {row['latest_version'] or '—'}"
            )
        for name in removed:
            print(f"{name}: {STATE_REMOVED}")
        sys.exit(1)

    if not candidates:
        if skipped or removed:
            sys.exit(1)
        _ok("All modules are up-to-date.")
        return

    if args.dry_run:
        tracked = (lock or {}).get("modules", {})
        bundled = {
            name
            for name in candidates
            if isinstance(tracked.get(name, {}).get("bundle"), dict)
        }
        _warn_flat_shadows(
            _plan_files(candidates, manifest, target, nested=args.nested, lock=lock),
            target,
            lock,
            set(candidates),
            bundled=bundled,
        )
        for name in candidates:
            row = rows[name]
            print(
                f"{name}: {row['installed_version'] or '—'} -> "
                f"{row['latest_version'] or '—'}  would update"
            )
        _ok(f"Would update {len(candidates)} module(s) (dry run)")
        return

    writes, bundles, trims = _write_update_outputs(
        candidates,
        rows,
        manifest,
        target,
        lock,
        nested=args.nested,
        offline=args.offline,
        ref=args.ref,
        local=args.local,
    )

    if not args.no_lock:
        # Updating a module that was already installed keeps its status; a
        # module named on the command line counts as explicitly requested.
        installed = {n for n, r in rows.items() if r.get("installed_version")}
        _record_modules(
            lock,
            manifest,
            writes,
            requested=installed | set(args.modules),
            ref=args.ref,
            target=target,
            bundles=bundles,
            trims=trims,
        )

    _ok(f"Updated {len(writes)} module(s).")
    if skipped:
        sys.exit(1)


def cmd_status(args: argparse.Namespace) -> None:
    """Show installed modules, versions, and whether they changed locally."""
    target = Path(_resolve_dir(args)).resolve()
    manifest = _load_manifest(offline=args.offline, local=args.local, ref=args.ref)
    lock = _load_lock(target)
    rows = _state_rows(lock, manifest, target)

    if args.json_output:
        counts: dict[str, int] = {}
        for row in rows:
            counts[row["state"]] = counts.get(row["state"], 0) + 1
        print(json.dumps({"modules": rows, "counts": counts, "lock": lock is not None}))
    elif not rows:
        _ok(f"No zerodep modules found in {target}.")
    else:
        headers = ("Module", "Installed", "Latest", "State")
        data = [
            (
                r["name"],
                r["installed_version"] or "—",
                r["latest_version"] or "—",
                r["state"],
            )
            for r in rows
        ]
        widths = [max(len(headers[i]), *(len(d[i]) for d in data)) for i in range(4)]
        fmt = "  ".join(f"{{:<{w}}}" for w in widths)
        print(fmt.format(*headers))
        print(fmt.format(*("-" * w for w in widths)))
        for d in data:
            print(fmt.format(*d))
        for row in rows:
            for dep in row["missing_deps"]:
                _warn(f"{row['name']} depends on {dep}, which is not installed")
        if lock is None:
            _warn(
                "no zerodep.lock.json; states are inferred from file content "
                "(run 'zerodep add <module>' to record a baseline)"
            )

    for row in rows:
        if row["state"] == STATE_NEWER:
            _warn(
                f"{row['name']}: locked {row['installed_version'] or '—'} is newer "
                f"than upstream {row['latest_version'] or '—'} at {args.ref}; "
                "update will not downgrade without --force"
            )
        elif row["state"] == STATE_VERSION_UNKNOWN:
            _warn(
                f"{row['name']}: cannot compare locked "
                f"{row['installed_version'] or '—'} with upstream "
                f"{row['latest_version'] or '—'} at {args.ref}; update will not "
                "replace the local file without --force"
            )
        elif row["state"] == STATE_OUTDATED and _is_same_version(
            row["installed_version"], row["latest_version"]
        ):
            detail = (
                "a bundled module changed upstream; update will rebuild the bundle"
                if row.get("bundle")
                else "content differs; update will replace the local file"
            )
            _warn(
                f"{row['name']}: version {row['latest_version'] or '—'} matches "
                f"upstream at {args.ref}, but {detail}"
            )

    if args.exit_code and any(
        r["state"] != STATE_UP_TO_DATE or r["missing_deps"] for r in rows
    ):
        sys.exit(1)


def _unused_dependencies(lock: dict | None, modules: dict) -> list[str]:
    """Return non-requested modules no longer reachable from a requested one."""
    if not lock:
        return []
    tracked = lock.get("modules", {})
    needed: set[str] = set()
    stack = [name for name, entry in tracked.items() if entry.get("requested", True)]
    while stack:
        name = stack.pop()
        if name in needed:
            continue
        needed.add(name)
        for dep in modules.get(name, {}).get("deps", []):
            if dep in tracked:
                stack.append(dep)
    return sorted(name for name in tracked if name not in needed)


def _projected_lock(lock: dict | None, removed: set[str]) -> dict | None:
    """Return *lock* with *removed* modules dropped, without mutating it."""
    if lock is None:
        return None
    modules = {
        name: entry
        for name, entry in lock.get("modules", {}).items()
        if name not in removed
    }
    return {**lock, "modules": modules}


def _plan_removals(
    names: list[str],
    tracked: dict,
    manifest: dict,
    target: Path,
) -> tuple[list[tuple[str, Path]], list[Path], list[str]]:
    """Resolve the files to delete for *names*.

    Returns ``(plan, modified, unknown)`` where *modified* lists tracked files
    whose bytes no longer match the lock, and *unknown* names that are neither
    tracked nor present in the manifest layout.
    """
    plan: list[tuple[str, Path]] = []
    modified: list[Path] = []
    unknown: list[str] = []
    for name in dict.fromkeys(names):
        entry = tracked.get(name)
        if entry is not None:
            for rel, recorded in sorted(entry.get("files", {}).items()):
                path = _safe_target_path(target, rel)
                if path is None:
                    _die(f"lock entry for {name!r} points outside {target}: {rel}")
                if not path.exists():
                    continue
                plan.append((name, path))
                try:
                    current = _sha256_text(path.read_text(encoding="utf-8"))
                except OSError:
                    modified.append(path)
                    continue
                if current != recorded:
                    modified.append(path)
            continue
        # Untracked (legacy or hand-placed): fall back to the manifest layout.
        # Without a baseline, compare against upstream; a difference may be an
        # edit or an old copy, and either way it is not safe to delete silently.
        paths = _module_local_paths(name, manifest, target)
        if not paths:
            unknown.append(name)
            continue
        mod = manifest["modules"].get(name, {})
        for filename, path in paths.items():
            plan.append((name, path))
            if not _is_primary_file(filename, mod):
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except OSError:
                modified.append(path)
                continue
            if _content_hash_from_string(text) != mod.get("content_hash"):
                modified.append(path)
    return plan, modified, unknown


def _prune_lock_entries(
    lock: dict | None, plan: list[tuple[str, Path]], target: Path
) -> None:
    """Drop removed modules from the lock and save it.

    A module is dropped only when every planned file is actually gone, so a
    partial removal leaves the lock describing what is still on disk.
    """
    if lock is None:
        return
    by_module: dict[str, list[Path]] = {}
    for name, path in plan:
        by_module.setdefault(name, []).append(path)
    for name, paths in by_module.items():
        if all(not path.exists() for path in paths):
            lock["modules"].pop(name, None)
    _save_lock(target, lock)


def cmd_remove(args: argparse.Namespace) -> None:
    """Remove installed module files and keep the lock consistent."""
    manifest = _load_manifest(offline=args.offline, local=args.local, ref=args.ref)
    modules_data = manifest["modules"]
    target = Path(_resolve_dir(args)).resolve()
    lock = _load_lock(target)
    tracked = (lock or {}).get("modules", {})

    plan, modified, unknown = _plan_removals(args.modules, tracked, manifest, target)
    if unknown:
        _die(
            "not installed here: "
            + ", ".join(unknown)
            + " (check the target directory or 'zerodep status')"
        )
    if not plan:
        _ok("Nothing to remove.")
        return
    if modified and not args.force and not args.dry_run:
        listing = "\n".join(f"  {p}" for p in modified)
        _die(
            "refusing to delete locally modified file(s):\n"
            f"{listing}\n"
            "  Use --force if the edits should be discarded."
        )

    names = list(dict.fromkeys(name for name, _ in plan))
    rel_paths = [path.relative_to(target).as_posix() for _, path in plan]
    projected = _projected_lock(lock, set(names))
    unused = _unused_dependencies(projected, modules_data)
    remaining = set((projected or {}).get("modules", {}))
    dependents = sorted(
        other
        for other in remaining
        if set(modules_data.get(other, {}).get("deps", [])) & set(names)
    )
    if dependents:
        _warn(
            f"{', '.join(names)} is still required by {', '.join(dependents)}; "
            "those modules will fail to import"
        )

    if args.dry_run:
        if args.json_output:
            print(
                json.dumps(
                    {
                        "removed": names,
                        "files": rel_paths,
                        "unused_dependencies": unused,
                        "dry_run": True,
                    }
                )
            )
            return
        for name, path in plan:
            note = " (locally modified)" if path in modified else ""
            _ok(f"  would remove {path.relative_to(target).as_posix()}  [{name}]{note}")
        for dep in unused:
            _ok(f"  unused dependency: {dep}")
        _ok(f"Would remove {len(plan)} file(s) from {len(names)} module(s) (dry run)")
        return

    if args.json_output and not (args.yes or args.force):
        _die("--json needs --yes (or --force) to delete files")

    if not args.yes and not args.force:
        _ok("Will remove:")
        for name, path in plan:
            _ok(f"  {path.relative_to(target).as_posix()}  [{name}]")
        answer = input("Continue? [y/N] ").strip().lower()
        if answer not in ("y", "yes"):
            _ok("Aborted.")
            return

    failures: list[str] = []
    for _name, path in plan:
        try:
            path.unlink()
        except OSError as exc:
            failures.append(f"{path}: {exc}")

    _prune_lock_entries(lock, plan, target)
    if lock is None:
        _warn("no zerodep.lock.json; files removed without a recorded baseline")

    if args.json_output:
        print(
            json.dumps(
                {
                    "removed": names,
                    "files": rel_paths,
                    "unused_dependencies": unused,
                    "dry_run": False,
                }
            )
        )
        return

    if failures:
        _die("could not remove:\n" + "\n".join(f"  {line}" for line in failures))

    _ok(f"Removed {len(plan)} file(s) from {len(names)} module(s).")
    for dep in unused:
        _warn(f"unused dependency: {dep} (zerodep remove {dep})")


def _safe_target_path(target: Path, rel: str) -> Path | None:
    """Resolve *rel* under *target*, or None when it escapes the directory."""
    base = target.resolve()
    candidate = (base / rel).resolve()
    try:
        candidate.relative_to(base)
    except ValueError:
        return None
    return candidate


def _plan_module_files(
    mod_name: str,
    manifest: dict,
    target: Path,
    *,
    nested: bool,
    lock_entry: dict | None = None,
) -> list[tuple[str, Path]]:
    """Return ``(remote_path, destination)`` pairs for one module."""
    plan: list[tuple[str, Path]] = []
    tracked_files = (lock_entry or {}).get("files", {})
    for remote in manifest["modules"][mod_name].get("files", []):
        filename = Path(remote).name
        rel = next(
            (r for r in tracked_files if Path(r).name == filename),
            None,
        )
        if rel:
            dest = _safe_target_path(target, rel)
            if dest is None:
                _die(f"lock file path escapes {target}: {rel}")
        else:
            dest = target / mod_name / filename if nested else target / filename
        plan.append((remote, dest))
    return plan


def _plan_files(
    names: list[str],
    manifest: dict,
    target: Path,
    *,
    nested: bool,
    lock: dict | None,
) -> list[tuple[str, str, Path]]:
    """Return ``(module, remote_path, destination)`` triples for *names*."""
    tracked = (lock or {}).get("modules", {})
    plan: list[tuple[str, str, Path]] = []
    for name in names:
        for remote, dest in _plan_module_files(
            name, manifest, target, nested=nested, lock_entry=tracked.get(name)
        ):
            plan.append((name, remote, dest))
    return plan


def _prepare_file(
    remote_path: str,
    mod: dict,
    *,
    offline: bool,
    ref: str,
    local: bool,
) -> str:
    """Fetch, verify, and prepare a module file for writing.

    The returned text has the install note rewritten. A checkout is only
    used as the source for ``--local`` runs; otherwise the resolved *ref* is
    fetched, so the lock never records provenance the bytes do not have.
    Local files are hash-checked too: a stale manifest is an error, not a
    silent bypass.
    """
    local_file = Path(__file__).resolve().parent / remote_path
    if local and local_file.exists():
        text = local_file.read_text(encoding="utf-8")
        _verify_payload(remote_path, text, mod, ref, local=True)
    else:
        data = _fetch_with_fallback(remote_path, offline=offline, ref=ref)
        text = data.decode("utf-8")
        _verify_payload(remote_path, text, mod, ref)
    mod_name = remote_path.split("/")[0]
    generic = "Install/update via: https://zerodep.readthedocs.io/en/latest/guide/cli/"
    return text.replace(generic, f"Install/update via `zerodep add {mod_name}`")


def _module_python_source(name: str, modules_data: dict) -> str:
    """Return the one Python source file of *name* eligible for trimming."""
    files = [
        path for path in modules_data[name].get("files", []) if path.endswith(".py")
    ]
    if len(files) != 1:
        _die(
            f"cannot trim {name!r}: expected one Python source file, found {len(files)}"
        )
    return files[0]


def _write_files(
    file_plan: list[tuple[str, str, Path]],
    modules_data: dict,
    target: Path,
    *,
    offline: bool,
    ref: str,
    local: bool,
    trims: dict[str, list[str]] | None = None,
) -> tuple[dict[str, dict[str, str]], dict[str, dict]]:
    """Fetch and verify every file, then write them all.

    Nothing is written when any payload fails verification, so a rejected
    file cannot leave the module half-installed.  When *trims* maps a module
    to operation symbols, its primary Python source is sliced before writing.
    """
    prepared: list[tuple[str, Path, str]] = []
    trims_meta: dict[str, dict] = {}
    for name, remote, dest in file_plan:
        text = _prepare_file(
            remote, modules_data[name], offline=offline, ref=ref, local=local
        )
        if (
            trims
            and name in trims
            and remote == _module_python_source(name, modules_data)
        ):
            text, trim_meta = _trim_module_source(name, text, trims[name])
            trims_meta[name] = trim_meta
        prepared.append((name, dest, text))

    writes: dict[str, dict[str, str]] = {}
    for name, dest, text in prepared:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text, encoding="utf-8")
        rel = dest.relative_to(target).as_posix()
        writes.setdefault(name, {})[rel] = _sha256_text(text)
    return writes, trims_meta


def _bundle_dest(root: str, target: Path, *, nested: bool) -> Path:
    """Return the single output path for a bundled *root* module."""
    return target / root / f"{root}.py" if nested else target / f"{root}.py"


def _trim_target_names(target: ast.AST) -> set[str]:
    """Return simple names bound by an assignment target."""
    if isinstance(target, ast.Name):
        return {target.id}
    if isinstance(target, (ast.Tuple, ast.List)):
        names: set[str] = set()
        for elt in target.elts:
            names.update(_trim_target_names(elt))
        return names
    return set()


def _trim_stmt_defined_names(stmt: ast.stmt) -> set[str]:
    """Return names a top-level statement may bind in module scope."""
    names: set[str] = set()
    if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        return {stmt.name}
    if isinstance(stmt, ast.Assign):
        for target in stmt.targets:
            names.update(_trim_target_names(target))
        return names
    if isinstance(stmt, (ast.AnnAssign, ast.AugAssign)):
        return _trim_target_names(stmt.target)
    if isinstance(stmt, ast.Import):
        return {alias.asname or alias.name.split(".")[0] for alias in stmt.names}
    if isinstance(stmt, ast.ImportFrom):
        return {
            "*" if alias.name == "*" else (alias.asname or alias.name)
            for alias in stmt.names
        }
    for attr in ("body", "orelse", "finalbody"):
        body = getattr(stmt, attr, None)
        if isinstance(body, list):
            for child in body:
                if isinstance(child, ast.stmt):
                    names.update(_trim_stmt_defined_names(child))
    for handler in getattr(stmt, "handlers", []) or []:
        if isinstance(handler, ast.ExceptHandler):
            if isinstance(handler.name, str):
                names.add(handler.name)
            for child in handler.body:
                names.update(_trim_stmt_defined_names(child))
    for case in getattr(stmt, "cases", []) or []:
        for child in case.body:
            names.update(_trim_stmt_defined_names(child))
    return names


def _trim_literal_all(stmt: ast.stmt) -> tuple[bool, list[str] | None]:
    """Return whether *stmt* assigns ``__all__``, and its literal names."""
    if isinstance(stmt, ast.Assign):
        targets = stmt.targets
    elif isinstance(stmt, ast.AnnAssign):
        targets = [stmt.target]
    else:
        return False, None
    if not any(isinstance(t, ast.Name) and t.id == "__all__" for t in targets):
        return False, None
    value = getattr(stmt, "value", None)
    if isinstance(value, (ast.List, ast.Tuple)) and all(
        isinstance(elt, ast.Constant) and isinstance(elt.value, str)
        for elt in value.elts
    ):
        return True, [elt.value for elt in value.elts]
    return True, None


def _trim_is_main_guard(stmt: ast.stmt) -> bool:
    """Return whether *stmt* is a simple ``if __name__ == '__main__'``."""
    if not isinstance(stmt, ast.If) or not isinstance(stmt.test, ast.Compare):
        return False
    test = stmt.test
    if len(test.ops) != 1 or not isinstance(test.ops[0], ast.Eq):
        return False
    sides = [test.left, test.comparators[0]]
    has_name = any(
        isinstance(side, ast.Name) and side.id == "__name__" for side in sides
    )
    has_main = any(
        isinstance(side, ast.Constant) and side.value == "__main__" for side in sides
    )
    return has_name and has_main


def _trim_parse_module(module: str, source: str) -> dict:
    """Parse one module into top-level nodes and a name-definition map."""
    try:
        tree = ast.parse(source, filename=f"<zerodep-trim:{module}>")
    except SyntaxError as exc:
        _die(f"cannot trim {module!r}: cannot parse source: {exc}")
        raise SystemExit(1)  # for type checker; _die exits

    nodes: list[dict] = []
    defined: dict[str, list[int]] = {}
    all_literal: list[str] | None = None
    for index, stmt in enumerate(tree.body):
        defs = _trim_stmt_defined_names(stmt)
        refs = {
            node.id
            for node in ast.walk(stmt)
            if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load)
        }
        start = stmt.lineno
        for decorator in getattr(stmt, "decorator_list", []) or []:
            start = min(start, decorator.lineno)
        is_doc = (
            index == 0
            and isinstance(stmt, ast.Expr)
            and isinstance(stmt.value, ast.Constant)
            and isinstance(stmt.value.value, str)
        )
        is_future = isinstance(stmt, ast.ImportFrom) and stmt.module == "__future__"
        is_all, all_names = _trim_literal_all(stmt)
        if is_all and all_names is not None:
            all_literal = all_names
        main_guard = _trim_is_main_guard(stmt)
        always = bool(is_doc or is_future or (not defs and not main_guard))
        if is_all and all_names is not None:
            always = False
        if is_all and all_names is None:
            always = True
        info = {
            "node": stmt,
            "defs": defs,
            "refs": refs,
            "start": start,
            "end": stmt.end_lineno or stmt.lineno,
            "always": always,
            "all_assign": bool(is_all and all_names is not None),
        }
        nodes.append(info)
        for name in defs:
            if name != "*":
                defined.setdefault(name, []).append(index)
    return {
        "tree": tree,
        "nodes": nodes,
        "defined": defined,
        "all_literal": all_literal,
        "module": module,
    }


def _trim_reachable_nodes(info: dict, roots: list[str]) -> set[int]:
    """Return indices of top-level nodes reachable from *roots*."""
    module = info["module"]
    missing = [name for name in roots if name not in info["defined"]]
    if missing:
        available = ", ".join(
            sorted(name for name in info["defined"] if not name.startswith("_"))
        )
        _die(
            f"cannot trim {module!r}: unknown symbol(s) "
            f"{', '.join(repr(n) for n in missing)}; public top-level names: "
            f"{available or '(none)'}"
        )
    nodes = info["nodes"]
    kept: set[int] = set()
    queue: list[str] = list(roots)
    for index, node in enumerate(nodes):
        if node["always"]:
            kept.add(index)
            queue.extend(node["refs"])
    seen: set[str] = set()
    while queue:
        name = queue.pop()
        if name in seen:
            continue
        seen.add(name)
        for index in info["defined"].get(name, []):
            if index not in kept:
                kept.add(index)
                queue.extend(nodes[index]["refs"])
    return kept


def _trim_render_source(
    info: dict,
    kept: set[int],
    source: str,
) -> tuple[str, set[str], list[ast.stmt]]:
    """Remove every top-level node except *kept*; rewrite a literal __all__."""
    module = info["module"]
    nodes = info["nodes"]
    drop_lines: set[int] = set()
    kept_lines: set[int] = set()
    for index, node in enumerate(nodes):
        lines = set(range(node["start"], node["end"] + 1))
        if index in kept:
            if not node["all_assign"]:
                kept_lines.update(lines)
        else:
            drop_lines.update(lines)
    if info["all_literal"] is not None:
        for index, node in enumerate(nodes):
            if index in kept and node["all_assign"]:
                drop_lines.update(range(node["start"], node["end"] + 1))
    overlap = drop_lines & kept_lines
    if overlap:
        _die(
            f"cannot trim {module!r}: multiple top-level statements share "
            f"source line(s) {sorted(overlap)[:4]}"
        )

    lines = source.splitlines(keepends=True)
    text = "".join(
        line for number, line in enumerate(lines, 1) if number not in drop_lines
    )
    kept_names: set[str] = set()
    for index in kept:
        node = nodes[index]
        if not node["all_assign"]:
            kept_names.update(name for name in node["defs"] if name != "*")
    if info["all_literal"] is not None:
        exported = [name for name in info["all_literal"] if name in kept_names]
        if text and not text.endswith("\n"):
            text += "\n"
        text += f"\n__all__ = {exported!r}\n"
    try:
        ast.parse(text, filename=f"<zerodep-trim:{module}>")
    except SyntaxError as exc:
        _die(f"cannot trim {module!r}: trimmed source is invalid: {exc}")
        raise SystemExit(1)
    kept_statements: list[ast.stmt] = []
    for index in sorted(kept):
        node = nodes[index]
        if not node["all_assign"]:
            kept_statements.append(node["node"])
    return text, kept_names, kept_statements


def _trim_module_source(
    module: str, source: str, operations: list[str]
) -> tuple[str, dict]:
    """Trim one module to the slice reachable from *operations*."""
    info = _trim_parse_module(module, source)
    kept = _trim_reachable_nodes(info, operations)
    text, kept_names, _statements = _trim_render_source(info, kept, source)
    return text, {
        "operations": sorted(set(operations)),
        "kept": sorted(kept_names),
    }


def _trim_attribute_uses(
    kept_statements: list[ast.stmt],
    bound: str,
    parents: dict[int, ast.AST],
) -> set[str] | None:
    """Return attributes accessed through *bound*, or None if it is dynamic."""
    attrs: set[str] = set()
    for statement in kept_statements:
        for use in ast.walk(statement):
            if not (
                isinstance(use, ast.Name)
                and isinstance(use.ctx, ast.Load)
                and use.id == bound
            ):
                continue
            parent = parents.get(id(use))
            if isinstance(parent, ast.Attribute) and parent.value is use:
                attrs.add(parent.attr)
            else:
                return None
    return attrs


def _trim_parent_map(statements: list[ast.stmt]) -> dict[int, ast.AST]:
    """Map each node's ``id()`` to its parent node within *statements*."""
    parents: dict[int, ast.AST] = {}
    for statement in statements:
        for parent in ast.walk(statement):
            for child in ast.iter_child_nodes(parent):
                parents[id(child)] = parent
    return parents


def _trim_record_import_from(
    node: ast.ImportFrom,
    sibling_names: set[str],
    requirements: dict[str, set[str] | None],
) -> None:
    base = (node.module or "").split(".")[0]
    if base not in sibling_names:
        return
    star = node.module is None or any(alias.name == "*" for alias in node.names)
    names = None if star else {alias.name for alias in node.names}
    _trim_merge_requirement(requirements, base, names)


def _trim_record_import(
    node: ast.Import,
    sibling_names: set[str],
    kept_statements: list[ast.stmt],
    parents: dict[int, ast.AST],
    requirements: dict[str, set[str] | None],
) -> None:
    for alias in node.names:
        base = alias.name.split(".")[0]
        if base not in sibling_names:
            continue
        if "." in alias.name:
            _trim_merge_requirement(requirements, base, None)
            continue
        bound = alias.asname or base
        attrs = _trim_attribute_uses(kept_statements, bound, parents)
        _trim_merge_requirement(requirements, base, attrs if attrs else None)


def _trim_sibling_imports(
    kept_statements: list[ast.stmt],
    sibling_names: set[str],
) -> dict[str, set[str] | None]:
    """Collect sibling symbols referenced by *kept_statements*.

    A ``None`` value means the whole sibling module must be kept: either a
    star import or a module alias used without a statically known attribute.
    """
    requirements: dict[str, set[str] | None] = {}
    parents = _trim_parent_map(kept_statements)
    for statement in kept_statements:
        for node in ast.walk(statement):
            if isinstance(node, ast.ImportFrom):
                _trim_record_import_from(node, sibling_names, requirements)
            elif isinstance(node, ast.Import):
                _trim_record_import(
                    node, sibling_names, kept_statements, parents, requirements
                )
    return requirements


def _trim_merge_requirement(
    requirements: dict[str, set[str] | None],
    module: str,
    names: set[str] | None,
) -> bool:
    """Merge one requirement; return True when the requirement changed."""
    if module not in requirements:
        requirements[module] = None if names is None else set(names)
        return True
    current = requirements[module]
    if current is None:
        return False
    if names is None:
        requirements[module] = None
        return True
    merged = current | names
    if merged != current:
        requirements[module] = merged
        return True
    return False


def _trim_bundle_sources(
    root: str,
    order: list[str],
    sources: dict[str, str],
    operations: list[str],
) -> tuple[list[str], dict[str, str], dict]:
    """Trim a bundle's embedded modules to the operation-reachable closure."""
    infos = {name: _trim_parse_module(name, sources[name]) for name in order}
    required: dict[str, set[str] | None] = {root: set(operations)}
    rendered: dict[str, tuple[str, set[str], list[ast.stmt]]] = {}
    sibling_names = set(order)

    changed = True
    while changed:
        changed = False
        for name in reversed(order):
            if name not in required:
                continue
            info = infos[name]
            names = required[name]
            if names is None:
                kept = set(range(len(info["nodes"])))
                kept_statements = [
                    node["node"] for node in info["nodes"] if not node["all_assign"]
                ]
                kept_names = {
                    n for node in info["nodes"] for n in node["defs"] if n != "*"
                }
                text = sources[name]
            else:
                kept = _trim_reachable_nodes(info, sorted(names))
                text, kept_names, kept_statements = _trim_render_source(
                    info, kept, sources[name]
                )
            rendered[name] = (text, kept_names, kept_statements)
            siblings = sibling_names - {name}
            for dep, dep_names in _trim_sibling_imports(
                kept_statements, siblings
            ).items():
                if _trim_merge_requirement(required, dep, dep_names):
                    changed = True

    kept_order = [name for name in order if name in required]
    trimmed_sources = {name: rendered[name][0] for name in kept_order}
    meta: dict = {
        "operations": sorted(set(operations)),
        "modules": {
            name: {
                "kept": sorted(rendered[name][1]),
                "trimmed": required[name] is not None,
            }
            for name in kept_order
        },
    }
    return kept_order, trimmed_sources, meta


def _parse_trim_symbols(values: list[str] | None) -> list[str]:
    """Parse repeatable/comma-separated ``--trim`` values."""
    if not values:
        return []
    symbols: list[str] = []
    for raw in values:
        for part in raw.split(","):
            name = part.strip()
            if name:
                symbols.append(name)
    if not symbols:
        _die("--trim requires at least one symbol")
    return sorted(set(symbols))


def _bundle_source_path(name: str, manifest: dict) -> str:
    """Return the one Python source file for *name*; bundles need one file."""
    files = [
        path
        for path in manifest["modules"][name].get("files", [])
        if path.endswith(".py")
    ]
    if len(files) != 1:
        _die(
            f"cannot bundle {name!r}: expected one Python source file, "
            f"found {len(files)}"
        )
    return files[0]


def _bundle_import_mapping(root: str, order: list[str]) -> dict[str, str]:
    """Map bundled module names to private synthetic module names."""
    return {
        name: f"_zd_{root}__{name}".replace("-", "_") for name in order if name != root
    }


def _rewrite_bundle_imports(
    source: str,
    filename: str,
    mapping: dict[str, str],
) -> str:
    """Rewrite imports of bundled siblings to synthetic module names.

    The rewrite changes only the module token in ``import`` and
    ``from ... import`` statements.  It keeps every other byte and every
    line number intact, so tracebacks still point at the original source
    line in the bundle's embedded copy.
    """
    tree = ast.parse(source, filename=filename)
    lines = source.splitlines(keepends=True)
    offsets = [0]
    for line in lines:
        offsets.append(offsets[-1] + len(line))

    edits: list[tuple[int, int, str]] = []

    def add(start: int, end: int, text: str) -> None:
        edits.append((start, end, text))

    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            module = node.module
            if module in mapping:
                line = lines[node.lineno - 1]
                index = line.find(module, node.col_offset)
                if index < 0:
                    _die(f"cannot locate import module in {filename}:{node.lineno}")
                start = offsets[node.lineno - 1] + index
                add(start, start + len(module), mapping[module])
            elif module and module.split(".")[0] in mapping:
                _die(
                    f"cannot bundle nested import {module!r} in {filename}:"
                    f"{node.lineno}"
                )
        elif isinstance(node, ast.Import):
            for alias in node.names:
                component = alias.name.split(".")[0]
                if component not in mapping:
                    continue
                if alias.name != component:
                    _die(
                        f"cannot bundle nested import {alias.name!r} in "
                        f"{filename}:{alias.lineno}"
                    )
                start = offsets[alias.lineno - 1] + alias.col_offset
                add(start, start + len(component), mapping[component])
                if alias.asname is None:
                    add(
                        start + len(component),
                        start + len(component),
                        f" as {component}",
                    )

    for start, end, text in sorted(edits, reverse=True):
        source = source[:start] + text + source[end:]
    return source


def _render_bundle(
    root: str,
    order: list[str],
    sources: dict[str, str],
    manifest: dict,
    *,
    file_rel: str,
    trim_operations: list[str] | None = None,
) -> tuple[str, dict]:
    """Render one importable single-file bundle and its lock metadata."""
    trim_meta: dict | None = None
    if trim_operations:
        order, sources, trim_meta = _trim_bundle_sources(
            root, order, sources, trim_operations
        )
    mapping = _bundle_import_mapping(root, order)
    rewritten = {
        name: _rewrite_bundle_imports(
            sources[name],
            f"<zerodep-bundle:{root}:{name}>",
            mapping,
        )
        for name in order
    }
    module_meta: dict[str, dict] = {}
    for name in order:
        entry: dict = {
            "version": manifest["modules"][name].get("version"),
            "upstream_hash": manifest["modules"][name].get("content_hash"),
            "source": _bundle_source_path(name, manifest),
        }
        if trim_meta is not None:
            entry.update(trim_meta["modules"][name])
        module_meta[name] = entry
    meta = {
        "format": BUNDLE_FORMAT_VERSION,
        "root": root,
        "file": file_rel,
        "modules": module_meta,
    }
    if trim_meta is not None:
        meta["slice"] = trim_meta
    source_lines = ",\n".join(f"    {name!r}: {rewritten[name]!r}" for name in order)
    text = f"""# Generated by zerodep bundle. Do not edit; rebuild with:
#   zerodep add {root} --bundle --force
# zerodep-bundle: {json.dumps(meta, sort_keys=True)}

from __future__ import annotations

import linecache as _zd_linecache
import sys as _zd_sys
import types as _zd_types

_ZD_META = {meta!r}
_ZD_ROOT = {root!r}
_ZD_FILE = __file__
_ZD_ORDER = {order!r}
_ZD_SYNTH = {mapping!r}
_ZD_SOURCES = {{
{source_lines},
}}


def _zd_load(name, source):
    filename = f"<zerodep:{{_ZD_ROOT}}:{{name}}>"
    _zd_linecache.cache[filename] = (
        len(source),
        None,
        source.splitlines(True),
        filename,
    )
    module = _zd_types.ModuleType(_ZD_SYNTH[name])
    module.__file__ = _ZD_FILE
    module.__package__ = ""
    module.__loader__ = None
    module.__spec__ = None
    _zd_sys.modules[_ZD_SYNTH[name]] = module
    exec(compile(source, filename, "exec"), module.__dict__)


for _zd_name in _ZD_ORDER:
    if _zd_name != _ZD_ROOT:
        _zd_load(_zd_name, _ZD_SOURCES[_zd_name])

_zd_root_filename = f"<zerodep:{{_ZD_ROOT}}>"
_zd_root_source = _ZD_SOURCES[_ZD_ROOT]
_zd_linecache.cache[_zd_root_filename] = (
    len(_zd_root_source),
    None,
    _zd_root_source.splitlines(True),
    _zd_root_filename,
)
exec(compile(_zd_root_source, _zd_root_filename, "exec"), globals())

del _zd_name, _zd_root_filename, _zd_root_source
"""
    return text, meta


def _write_bundles(
    plan: list[tuple[str, list[str], Path]],
    manifest: dict,
    target: Path,
    *,
    offline: bool,
    ref: str,
    local: bool,
    slices: dict[str, list[str]] | None = None,
) -> tuple[dict[str, dict[str, str]], dict[str, dict]]:
    """Fetch, verify, render, and write bundled modules.

    Every source is fetched and checked before the first bundle is written,
    so a failed integrity check leaves the target unchanged.
    """
    prepared: list[tuple[str, Path, str, dict]] = []
    for root, order, dest in plan:
        sources: dict[str, str] = {}
        for name in order:
            remote = _bundle_source_path(name, manifest)
            sources[name] = _prepare_file(
                remote,
                manifest["modules"][name],
                offline=offline,
                ref=ref,
                local=local,
            )
        file_rel = dest.relative_to(target).as_posix()
        text, meta = _render_bundle(
            root,
            order,
            sources,
            manifest,
            file_rel=file_rel,
            trim_operations=(slices or {}).get(root),
        )
        prepared.append((root, dest, text, meta))

    writes: dict[str, dict[str, str]] = {}
    bundles: dict[str, dict] = {}
    for root, dest, text, meta in prepared:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text, encoding="utf-8")
        file_rel = dest.relative_to(target).as_posix()
        writes.setdefault(root, {})[file_rel] = _sha256_text(text)
        bundles[root] = meta
    return writes, bundles


def cmd_manifest(args: argparse.Namespace) -> None:
    """Regenerate manifest.json, or verify it with ``--check``."""
    repo_root = _require_source_tree("manifest")
    if getattr(args, "check", False):
        ok, detail = _manifest_consistency(repo_root)
        if not ok:
            _die(detail)
        _ok(detail)
        return
    manifest = _generate_manifest(repo_root)
    if not manifest["modules"]:
        # Writing here would replace a real catalog with an empty one; the
        # resolved root passed the guard, so the tree simply has no modules.
        _die(f"refusing to write an empty {MANIFEST_PATH}: no modules in {repo_root}")

    out_path = repo_root / MANIFEST_PATH
    out_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    n = len(manifest["modules"])
    _ok(f"Generated {MANIFEST_PATH} with {n} modules")

    # Show deps summary
    deps_mods = {
        name: mod["deps"]
        for name, mod in manifest["modules"].items()
        if mod.get("deps")
    }
    if deps_mods:
        _ok("Modules with dependencies:")
        for name, deps in sorted(deps_mods.items()):
            _ok(f"  {name} -> {', '.join(deps)}")


def _bump_frontmatter_version(filepath: Path, level: str) -> tuple[str, str]:
    """Bump the version in a module's frontmatter block.

    Args:
        filepath: Path to the module file.
        level: One of "patch", "minor", "major".

    Returns:
        Tuple of (old_version, new_version).

    Raises:
        ValueError: If no version is found in frontmatter.
    """
    text = filepath.read_text(encoding="utf-8")
    m = re.search(r'^(# version = ")(\d+)\.(\d+)\.(\d+)(")', text, re.MULTILINE)
    if not m:
        raise ValueError(f"no version found in {filepath}")

    major, minor, patch = int(m.group(2)), int(m.group(3)), int(m.group(4))
    old_ver = f"{major}.{minor}.{patch}"

    if old_ver == "0.0.0":
        # Scaffold sentinel — first bump always goes to 0.1.0
        new_ver = "0.1.0"
    elif level == "major":
        new_ver = f"{major + 1}.0.0"
    elif level == "minor":
        new_ver = f"{major}.{minor + 1}.0"
    else:
        new_ver = f"{major}.{minor}.{patch + 1}"

    text = text.replace(
        f"{m.group(1)}{old_ver}{m.group(5)}",
        f"{m.group(1)}{new_ver}{m.group(5)}",
        1,
    )
    text = _sync_dunder_version(text, new_ver)
    filepath.write_text(text, encoding="utf-8")
    return old_ver, new_ver


_DUNDER_VERSION_RE = re.compile(
    r'^(__version__\s*=\s*")(\d+\.\d+\.\d+)(")', re.MULTILINE
)


def _sync_dunder_version(text: str, new_ver: str) -> str:
    """Rewrite a module-level ``__version__ = "X.Y.Z"`` to match *new_ver*.

    A handful of modules (``mcp``, ``a2a``, ``jsonrpc``, ...) also carry a
    plain ``__version__`` constant for their own wire protocol, separate
    from the frontmatter ``zerodep bump`` otherwise owns exclusively. Left
    alone, it silently drifts from the frontmatter on every bump that
    doesn't also hand-edit it -- which is exactly what happened to all
    three. A module without this line is returned unchanged.
    """
    m = _DUNDER_VERSION_RE.search(text)
    if m is None:
        return text
    return text[: m.start()] + f"{m.group(1)}{new_ver}{m.group(3)}" + text[m.end() :]


def cmd_bump(args: argparse.Namespace) -> None:
    """Bump module versions in frontmatter."""
    repo_root = _require_source_tree("bump")
    modules = _scan_modules(repo_root)
    if not modules:
        _die("no modules found")

    # Determine bump level
    if getattr(args, "major", False):
        level = "major"
    elif getattr(args, "minor", False):
        level = "minor"
    else:
        level = "patch"

    # Determine which modules to bump
    if args.modules:
        targets = args.modules
        for t in targets:
            if t not in modules:
                _die(f"unknown module: {t}")
    else:
        status_map = _find_changed_modules(repo_root, modules)
        targets = [m for m, s in status_map.items() if s in ("modified", "new")]
        if not targets:
            _ok("all modules up-to-date, nothing to bump")
            return

    # Bump each module
    rows: list[tuple[str, str, str]] = []
    for mod_name in sorted(targets):
        primary = repo_root / modules[mod_name].get(
            "primary_file", modules[mod_name]["files"][0]
        )
        try:
            old_ver, new_ver = _bump_frontmatter_version(primary, level)
        except ValueError as e:
            _warn(f"skipping {mod_name}: {e}")
            continue
        rows.append((mod_name, old_ver, new_ver))

    # Print summary
    if not rows:
        _ok("no modules were bumped")
        return

    headers = ("Module", "Old", "New")
    widths = [max(len(headers[i]), *(len(r[i]) for r in rows)) for i in range(3)]
    fmt = "  ".join(f"{{:<{w}}}" for w in widths)
    print(fmt.format(*headers))
    print(fmt.format(*("-" * w for w in widths)))
    for row in rows:
        print(fmt.format(*row))

    _ok(f"bumped {len(rows)} module(s) ({level})")

    # Regenerate manifest
    _ok("regenerating manifest.json ...")
    cmd_manifest(args)


def _scan_outdated(manifest: dict, scan_dir: Path) -> list[tuple[str, str, str, str]]:
    """Scan *scan_dir* for vendored zerodep modules and return status rows.

    Each row is ``(module_name, local_version, latest_version, status)``
    where *status* is ``"up-to-date"``, ``"outdated"``, or
    ``"renamed → <new_name>"``.
    """
    modules_data = manifest.get("modules", {})
    rows: list[tuple[str, str, str, str]] = []

    for mod_name, mod in sorted(modules_data.items()):
        upstream_hash = mod.get("content_hash")
        if not upstream_hash:
            continue
        for rel_path in mod.get("files", []):
            filename = Path(rel_path).name
            local_file = scan_dir / filename
            if not local_file.exists():
                continue
            local_hash = _content_hash(local_file)
            local_meta = _extract_frontmatter(local_file.read_text(encoding="utf-8"))
            local_ver = local_meta.get("version", "?")
            upstream_ver = mod.get("version", "?")
            if local_hash == upstream_hash:
                status = "up-to-date"
            else:
                status = "outdated"
            rows.append((mod_name, local_ver, upstream_ver, status))

    for old_name, new_name in sorted(_REPLACED_BY.items()):
        old_mod = modules_data.get(old_name)
        fallback = [f"{old_name}/{old_name}.py"]
        old_files = old_mod.get("files", fallback) if old_mod else fallback
        for rel_path in old_files:
            filename = Path(rel_path).name
            local_file = scan_dir / filename
            if local_file.exists():
                rows.append((old_name, "—", "—", f"renamed → {new_name}"))
                break

    return rows


def cmd_outdated(args: argparse.Namespace) -> None:
    """Check local zerodep files against the upstream manifest for changes."""
    manifest = _load_manifest(local=args.local, offline=args.offline, ref=args.ref)
    scan_dir = Path(_resolve_dir(args)).resolve()
    lock = _load_lock(scan_dir)
    rows = [
        (
            r["name"],
            r["installed_version"] or "—",
            r["latest_version"] or "—",
            r["state"],
        )
        for r in _state_rows(lock, manifest, scan_dir)
    ]
    # Renamed modules are not tracked by the lock; keep reporting them.
    rows.extend(
        row
        for row in _scan_outdated(manifest, scan_dir)
        if row[3].startswith("renamed")
    )

    if not rows:
        if args.json_output:
            print(json.dumps({"modules": [], "outdated_count": 0}))
        else:
            _ok(f"No zerodep modules found in {scan_dir}.")
        return

    informational = {STATE_NEWER, STATE_VERSION_UNKNOWN}
    has_outdated = any(r[3] != "up-to-date" and r[3] not in informational for r in rows)

    if args.json_output:
        modules = [
            {
                "name": r[0],
                "local_version": r[1] if r[1] != "—" else None,
                "latest_version": r[2] if r[2] != "—" else None,
                "status": r[3],
            }
            for r in rows
        ]
        outdated_count = sum(
            1 for r in rows if r[3] != "up-to-date" and r[3] not in informational
        )
        print(json.dumps({"modules": modules, "outdated_count": outdated_count}))
    else:
        headers = ("Module", "Local Ver", "Latest Ver", "Status")
        widths = [max(len(headers[i]), *(len(r[i]) for r in rows)) for i in range(4)]
        fmt = "  ".join(f"{{:<{w}}}" for w in widths)
        print(fmt.format(*headers))
        print(fmt.format(*("-" * w for w in widths)))
        for row in rows:
            print(fmt.format(*row))

        for row in rows:
            if row[3].startswith("renamed"):
                new_name = row[3].split("→ ")[1].strip()
                _warn(
                    f"'{row[0]}' has been renamed to '{new_name}'. "
                    f"Run `zerodep add {new_name}` and remove the old file."
                )

    for name, local, latest, status in rows:
        if status == STATE_NEWER:
            _warn(
                f"{name}: locked {local} is newer than upstream {latest} at "
                f"{args.ref}; not an update"
            )
        elif status == STATE_VERSION_UNKNOWN:
            _warn(
                f"{name}: cannot compare locked {local} with upstream {latest} "
                f"at {args.ref}; not updating"
            )

    if args.exit_code and has_outdated:
        sys.exit(1)


def _normalized_hash(source: str) -> str:
    """Content hash with extra normalization for cross-era comparison.

    Strips the frontmatter block (like ``_content_hash_from_string``), then
    additionally removes artifacts of the v0.1.0 → v0.2.0 frontmatter
    migration so that pre- and post-migration files of functionally identical
    code produce the same hash:

    * Leading blank lines (visual separator after ``# ///`` end marker).
    * In-code ``__version__ = "..."`` lines (moved into frontmatter).
    """
    lines = source.splitlines(keepends=True)
    filtered: list[str] = []
    in_block = False
    for line in lines:
        stripped = line.strip()
        if stripped == "# /// zerodep":
            in_block = True
            continue
        if in_block and stripped == "# ///":
            in_block = False
            continue
        if not in_block:
            # Skip __version__ = "..." lines (migrated to frontmatter)
            if re.match(r'^__version__\s*=\s*["\']', stripped):
                continue
            filtered.append(line)
    text = "".join(filtered).lstrip("\n")
    # Collapse runs of blank lines left by removed __version__ / frontmatter
    text = re.sub(r"\n{3,}", "\n\n", text)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


_VALID_CATEGORIES = (
    "network",
    "protocol",
    "serialization",
    "validation",
    "text",
    "config",
    "terminal",
    "crypto",
    "image",
    "process",
    "storage",
    "devtools",
)

_VALID_TIERS = ("simple", "medium", "subsystem")

_NOTE_URL = "Install/update via: https://zerodep.readthedocs.io/en/latest/guide/cli/"


def _new_scaffold(args: argparse.Namespace, year: int) -> str:
    """Generate module content from scratch (empty scaffold)."""
    deps_str = json.dumps(args.deps) if args.deps else "[]"
    return (
        f"# /// zerodep\n"
        f'# version = "0.0.0"\n'
        f"# deps = {deps_str}\n"
        f'# tier = "{args.tier}"\n'
        f'# category = "{args.category}"\n'
        f'# note = "{_NOTE_URL}"\n'
        f"# ///\n"
        f'"""<One-line description>.\n'
        f"\n"
        f"<Extended description>.\n"
        f"\n"
        f"Part of zerodep: https://github.com/Oaklight/zerodep\n"
        f"Copyright (c) {year} Peng Ding. MIT License.\n"
        f'"""\n'
        f"\n"
        f"from __future__ import annotations\n"
        f"\n"
        f"__all__: list[str] = []\n"
    )


def _scan_third_party_imports(source: str) -> set[str]:
    """Extract third-party import names from Python source (inline, no deps)."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return set()
    stdlib = getattr(sys, "stdlib_module_names", frozenset())
    imports: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                if top not in stdlib:
                    imports.add(top)
        elif isinstance(node, ast.ImportFrom) and node.module:
            top = node.module.split(".")[0]
            if top not in stdlib:
                imports.add(top)
    return imports


def _inject_frontmatter(source: str, frontmatter: str) -> str:
    """Insert frontmatter block after shebang/encoding lines, if any."""
    lines = source.split("\n")
    insert_at = 0
    for i, line in enumerate(lines):
        stripped = line.strip()
        if i == 0 and stripped.startswith("#!"):
            insert_at = i + 1
        elif stripped.startswith("# -*-") or stripped.startswith("# coding"):
            insert_at = i + 1
        else:
            break
    before = "\n".join(lines[:insert_at])
    after = "\n".join(lines[insert_at:])
    parts = [p for p in (before, frontmatter, after) if p]
    return "\n".join(parts)


def _new_from_file(args: argparse.Namespace, year: int) -> str:
    """Generate module content from an existing Python file."""
    src_path = Path(args.from_file).resolve()

    if not src_path.exists():
        _die(f"source file not found: {src_path}")
    if src_path.suffix != ".py":
        _die(f"source file must be a .py file: {src_path}")

    source = src_path.read_text(encoding="utf-8")

    # Validate syntax
    try:
        ast.parse(source)
    except SyntaxError as exc:
        _die(f"syntax error in {src_path}: {exc}")

    # Check for third-party imports
    third_party = _scan_third_party_imports(source)
    if third_party:
        _warn(
            f"third-party imports detected: {', '.join(sorted(third_party))}\n"
            f"  zerodep modules must use only stdlib. "
            f"Remove or replace these before release."
        )

    # Check if source already has zerodep frontmatter
    existing_fm = _extract_frontmatter(source)
    if existing_fm:
        # Use existing frontmatter, CLI args override if explicitly set
        _ok(f"found existing frontmatter in {src_path.name}")
        # Override with CLI args only when user explicitly specified them
        # (argparse defaults: category="utility", tier="simple", deps=[])
        if args.category != "utility":
            existing_fm["category"] = args.category
        if args.tier != "simple":
            existing_fm["tier"] = args.tier
        if args.deps:
            existing_fm["deps"] = args.deps
        return source

    # No frontmatter — inject one
    deps_str = json.dumps(args.deps) if args.deps else "[]"
    frontmatter = (
        f"# /// zerodep\n"
        f'# version = "0.0.0"\n'
        f"# deps = {deps_str}\n"
        f'# tier = "{args.tier}"\n'
        f'# category = "{args.category}"\n'
        f'# note = "{_NOTE_URL}"\n'
        f"# ///"
    )
    return _inject_frontmatter(source, frontmatter)


def cmd_new(args: argparse.Namespace) -> None:
    """Scaffold a new module directory with template files."""
    repo_root = _require_source_tree("new")
    name = args.name

    # Validate module name
    if not re.fullmatch(r"[a-z][a-z0-9_]*", name):
        _die(
            f"invalid module name '{name}' (use lowercase letters, digits, underscores)"
        )

    mod_dir = repo_root / name
    if mod_dir.exists():
        _die(f"directory '{name}/' already exists")

    year = datetime.now().year

    if args.from_file:
        module_content = _new_from_file(args, year)
    else:
        module_content = _new_scaffold(args, year)

    # Test file template
    test_content = (
        f'"""Correctness tests for zerodep {name} module."""\n'
        f"\n"
        f"import os\n"
        f"import sys\n"
        f"\n"
        f"import pytest  # noqa: F401\n"
        f"\n"
        f"sys.path.insert(0, os.path.dirname(__file__))\n"
        f"\n"
        f"# from {name} import ...\n"
        f"\n"
        f"\n"
        f"class TestBasic:\n"
        f'    """Basic functionality tests."""\n'
        f"\n"
        f"    def test_placeholder(self):\n"
        f"        pass\n"
    )

    mod_dir.mkdir()
    (mod_dir / f"{name}.py").write_text(module_content, encoding="utf-8")
    (mod_dir / f"test_{name}_correctness.py").write_text(test_content, encoding="utf-8")

    _ok(f"created {name}/")
    _ok(f"  {name}/{name}.py")
    _ok(f"  {name}/test_{name}_correctness.py")

    # Regenerate manifest
    _ok("regenerating manifest.json ...")
    cmd_manifest(args)


def _dunder_version_drift(repo_root: Path, modules: dict) -> list[tuple[str, str, str]]:
    """Return ``(module, frontmatter_version, dunder_version)`` for every
    module whose ``__version__`` constant disagrees with its frontmatter.

    Independent of git history, unlike :func:`_find_changed_modules`: a
    module's own files are the only input, so this is cheap enough for a
    pre-commit hook on every run, not just a release check.
    """
    drifted: list[tuple[str, str, str]] = []
    for mod_name, mod in sorted(modules.items()):
        primary = repo_root / mod.get("primary_file", mod["files"][0])
        text = primary.read_text(encoding="utf-8")
        m = _DUNDER_VERSION_RE.search(text)
        if m is None:
            continue
        dunder_ver = m.group(2)
        frontmatter_ver = mod["version"]
        if dunder_ver != frontmatter_ver:
            drifted.append((mod_name, frontmatter_ver, dunder_ver))
    return drifted


def cmd_version_check(args: argparse.Namespace) -> None:
    """Check which modules have been modified since their declared version."""
    repo_root = _require_source_tree("version-check")
    modules = _scan_modules(repo_root)
    if not modules:
        _die("no modules found")

    if getattr(args, "dunder", False):
        drifted = _dunder_version_drift(repo_root, modules)
        cli_version = _read_declared_version(repo_root)
        cli_file = repo_root / "zerodep.py"
        if cli_version is not None and cli_file.exists():
            m = _DUNDER_VERSION_RE.search(cli_file.read_text(encoding="utf-8"))
            # zerodep.py has no frontmatter of its own -- the Release
            # workflow sed's its __version__ to match the CalVer release
            # tag directly, same source of truth as pyproject.toml's own
            # `version = "..."`, so compare against that instead of a
            # module frontmatter line.
            if m is not None and m.group(2) != cli_version:
                drifted.append(("zerodep.py (CLI)", cli_version, m.group(2)))
        if not drifted:
            _ok("no __version__/frontmatter drift")
            return
        headers = ("Module", "Declared", "__version__")
        rows = [(name, fm, dv) for name, fm, dv in drifted]
        widths = [max(len(headers[i]), *(len(r[i]) for r in rows)) for i in range(3)]
        fmt = "  ".join(f"{{:<{w}}}" for w in widths)
        print(fmt.format(*headers))
        print(fmt.format(*("-" * w for w in widths)))
        for row in rows:
            print(fmt.format(*row))
        _die(
            f"{len(drifted)} module(s)/file(s) have a __version__ constant "
            "that disagrees with its declared version (frontmatter for a "
            "module, pyproject.toml for zerodep.py itself); `zerodep bump` "
            "keeps a module's two fields in sync going forward, so this "
            "should only happen after a hand edit"
        )

    status_map = _find_changed_modules(repo_root, modules)
    display = {
        "up-to-date": "up-to-date",
        "modified": "modified (needs version bump)",
        "new": "new (needs version bump)",
        "error": "error",
    }

    rows: list[tuple[str, str, str]] = []
    for mod_name in sorted(status_map):
        version = modules[mod_name]["version"]
        rows.append((mod_name, version, display[status_map[mod_name]]))

    # Print table
    headers = ("Module", "Version", "Status")
    widths = [max(len(headers[i]), *(len(r[i]) for r in rows)) for i in range(3)]
    fmt = "  ".join(f"{{:<{w}}}" for w in widths)
    print(fmt.format(*headers))
    print(fmt.format(*("-" * w for w in widths)))

    needs_bump = 0
    for row in rows:
        print(fmt.format(*row))
        if status_map[row[0]] in ("modified", "new"):
            needs_bump += 1

    if needs_bump:
        _warn(f"{needs_bump} module(s) need a version bump")
        if getattr(args, "strict", False):
            sys.exit(1)
    else:
        _ok("all modules up-to-date")


def _read_declared_version(repo_root: Path) -> str | None:
    """Return the project version declared in ``pyproject.toml``, if any."""
    pyproject = repo_root / "pyproject.toml"
    if not pyproject.exists():
        return None
    m = re.search(
        r'^version\s*=\s*"([^"]+)"',
        pyproject.read_text(encoding="utf-8"),
        re.MULTILINE,
    )
    return m.group(1) if m else None


_CALVER_RE = re.compile(r"^\d{4}\.\d{1,2}\.\d{1,2}(?:\.\d+)?$")

# Fields that describe the source tree. ``last_updated`` per module and the
# top-level ``generated`` come from commit timestamps, so a squashed or
# rewritten history changes them without the manifest being stale.
_MANIFEST_SOURCE_FIELDS = (
    "description",
    "files",
    "primary_file",
    "version",
    "deps",
    "tier",
    "category",
    "content_hash",
)


def _manifest_consistency(repo_root: Path) -> tuple[bool, str]:
    """Compare ``manifest.json`` with the module source tree.

    Shared by ``release-check`` and ``manifest --check`` so both report the
    same verdict from the same hashes.  Neither writes the file.

    Args:
        repo_root: Catalog root containing ``manifest.json``.

    Returns:
        ``(ok, detail)``.  ``detail`` is the message shown to the user; on
        failure it names the command that regenerates the file.
    """
    manifest_path = repo_root / MANIFEST_PATH
    if not manifest_path.exists():
        return False, f"{MANIFEST_PATH} is missing; run make manifest"
    try:
        on_disk = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return False, f"{MANIFEST_PATH} is unreadable: {exc}"
    expected = _generate_manifest(repo_root)
    same_layout = on_disk.get("version") == expected.get("version")
    same_modules = _manifest_source_view(on_disk) == _manifest_source_view(expected)
    if same_layout and same_modules:
        return True, f"{MANIFEST_PATH} matches the source tree"
    return False, f"{MANIFEST_PATH} is stale; run make manifest"


def _manifest_source_view(manifest: dict) -> dict[str, dict]:
    """Return only the manifest fields that describe the source tree."""
    view: dict[str, dict] = {}
    for name, entry in manifest.get("modules", {}).items():
        if not isinstance(entry, dict):
            view[name] = entry
            continue
        view[name] = {key: entry.get(key) for key in _MANIFEST_SOURCE_FIELDS}
    return view


def _run_docs_index_check(repo_root: Path) -> tuple[str, str]:
    """Run the module-index generator in check mode.

    Returns:
        ``(status, detail)`` where status is ``"ok"``, ``"fail"`` or ``"skip"``.
    """
    script = repo_root / "_scripts" / "generate_module_index.py"
    out_en = repo_root / "docs_en" / "docs" / "modules" / "index.md"
    out_zh = repo_root / "docs_zh" / "docs" / "modules" / "index.md"
    if not script.exists() or not out_en.exists() or not out_zh.exists():
        return "skip", "docs worktrees are not mounted"
    args = [sys.executable, str(script), "--check"]
    for mkdocs in (
        repo_root / "docs_en" / "mkdocs.yml",
        repo_root / "docs_zh" / "mkdocs.yml",
    ):
        if mkdocs.exists():
            args += ["--mkdocs", str(mkdocs)]
    proc = subprocess.run(
        args,
        cwd=repo_root,
        capture_output=True,
        text=True,
    )
    if proc.returncode == 0:
        return "ok", "docs module index matches the manifest"
    detail = (proc.stdout + proc.stderr).strip().splitlines()
    return "fail", (
        detail[-1] if detail else "docs module index is stale; run make docs-index"
    )


def _working_tree_status(repo_root: Path) -> tuple[str, str]:
    """Report tracked modifications in the working tree."""
    try:
        proc = subprocess.run(
            ["git", "status", "--porcelain", "--untracked-files=no"],
            cwd=repo_root,
            capture_output=True,
            text=True,
        )
    except OSError:
        return "skip", "git is not available"
    if proc.returncode != 0:
        return "skip", "not a git checkout"
    changed = [line for line in proc.stdout.splitlines() if line.strip()]
    if changed:
        return "fail", f"{len(changed)} tracked file(s) uncommitted: " + ", ".join(
            line[3:] for line in changed[:5]
        ) + (" …" if len(changed) > 5 else "")
    return "ok", "no uncommitted tracked changes"


# ── Release-check helpers ──

_BENCH_EXTRA_ALIASES = {"httpclient": "bench-http", "sparse_search": "bench-search"}
# Benchmarks that intentionally live outside the aggregate `make benchmark`.
_BENCHMARKS_OUTSIDE_AGGREGATE = {"test_cold_start.py": "benchmark-cold-start"}
_OPTIONAL_IMPORT_HANDLERS = {
    "ImportError",
    "ModuleNotFoundError",
    "Exception",
    "BaseException",
}


def _mentions_version_info(test: ast.AST) -> bool:
    """Return True when an ``if`` test looks at ``sys.version_info``."""
    return any(
        (isinstance(node, ast.Attribute) and node.attr == "version_info")
        or (isinstance(node, ast.Name) and node.id == "version_info")
        for node in ast.walk(test)
    )


def _handler_catches_import_error(handler: ast.ExceptHandler) -> bool:
    """Return True for ``except ImportError`` and friends."""
    if handler.type is None:
        return True
    types = handler.type.elts if isinstance(handler.type, ast.Tuple) else [handler.type]
    return any(
        (isinstance(node, ast.Name) and node.id in _OPTIONAL_IMPORT_HANDLERS)
        or (isinstance(node, ast.Attribute) and node.attr in _OPTIONAL_IMPORT_HANDLERS)
        for node in types
    )


def _handler_reraises(handler: ast.ExceptHandler) -> bool:
    """Return True when the handler re-raises, i.e. failure is fatal."""
    return any(isinstance(node, ast.Raise) for node in ast.walk(handler))


def _mentions_type_checking(test: ast.AST) -> bool:
    """Return True when an ``if`` tests ``TYPE_CHECKING``."""
    return any(
        (isinstance(node, ast.Attribute) and node.attr == "TYPE_CHECKING")
        or (isinstance(node, ast.Name) and node.id == "TYPE_CHECKING")
        for node in ast.walk(test)
    )


def _version_gate_body_is_legacy(test: ast.AST) -> bool:
    """Return True when the ``if`` body targets *older* Python versions."""
    if not isinstance(test, ast.Compare) or not _mentions_version_info(test):
        return False
    return any(isinstance(op, (ast.Lt, ast.LtE, ast.NotEq)) for op in test.ops)


def _conditional_import_modes(test: ast.AST, opt: bool) -> tuple[bool, bool] | None:
    """Return ``(body_optional, else_optional)`` for import-relevant ``if``s.

    ``None`` means the ``if`` carries no optionality information. A
    ``TYPE_CHECKING`` block is never a runtime dependency; for a
    ``sys.version_info`` gate, the branch for the running interpreter is a
    real dependency and the older-Python fallback is a compatibility shim.
    """
    if _mentions_type_checking(test):
        return True, True
    if _mentions_version_info(test):
        if _version_gate_body_is_legacy(test):
            return True, opt
        return opt, True
    return None


def _dynamic_import_name(node: ast.Call) -> str | None:
    """Return the constant module name of an ``importlib``/``__import__`` call."""
    func = node.func
    dynamic = (
        isinstance(func, ast.Name)
        and func.id == "__import__"
        or isinstance(func, ast.Attribute)
        and func.attr == "import_module"
        and isinstance(func.value, ast.Name)
        and func.value.id == "importlib"
    )
    if not dynamic or not node.args:
        return None
    first = node.args[0]
    if isinstance(first, ast.Constant) and isinstance(first.value, str):
        return first.value.split(".")[0]
    return None


def _parse_imports(source: str) -> tuple[set[str], set[str]]:
    """Return ``(hard, optional)`` top-level imports of *source*.

    An import is optional when it sits under ``except ImportError`` or under a
    ``sys.version_info`` branch: the module still works without it.
    """
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return set(), set()

    hard: set[str] = set()
    optional: set[str] = set()

    def add(node: ast.AST, bucket: set[str]) -> None:
        if isinstance(node, ast.Import):
            bucket.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            bucket.add(node.module.split(".")[0])

    def walk(node: ast.AST, opt: bool) -> None:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            add(node, optional if opt else hard)
            return
        if isinstance(node, ast.Call):
            name = _dynamic_import_name(node)
            if name:
                (optional if opt else hard).add(name)
        if isinstance(node, ast.Try):
            guarded = any(
                _handler_catches_import_error(handler)
                and not _handler_reraises(handler)
                for handler in node.handlers
            )
            for stmt in node.body:
                walk(stmt, opt or guarded)
            for stmt in node.orelse + node.finalbody:
                walk(stmt, opt)
            for handler in node.handlers:
                for stmt in handler.body:
                    walk(stmt, opt)
            return
        if isinstance(node, ast.If):
            modes = _conditional_import_modes(node.test, opt)
            if modes is not None:
                for stmt in node.body:
                    walk(stmt, modes[0])
                for stmt in node.orelse:
                    walk(stmt, modes[1])
                return
        for child in ast.iter_child_nodes(node):
            walk(child, opt)

    walk(tree, False)
    return hard, optional


def _module_imports(repo_root: Path, mod: dict) -> set[str]:
    """Return the top-level imports across every file of one module."""
    found: set[str] = set()
    for rel in mod.get("files", []):
        try:
            source = (repo_root / rel).read_text(encoding="utf-8")
        except OSError:
            continue
        hard, optional = _parse_imports(source)
        found |= hard | optional
    return found


def _stdlib_names() -> set[str]:
    return set(getattr(sys, "stdlib_module_names", frozenset()))


def _run_stdlib_check(repo_root: Path, modules: dict) -> tuple[str, str]:
    """Every module source must import only the stdlib and sibling modules."""
    stdlib = _stdlib_names()
    allowed = set(modules) | set(_REPLACED_BY)
    violations: list[str] = []
    notes: list[str] = []
    for name, mod in sorted(modules.items()):
        for rel in mod.get("files", []):
            try:
                source = (repo_root / rel).read_text(encoding="utf-8")
            except OSError:
                continue
            hard, optional = _parse_imports(source)
            bad = hard - stdlib - allowed
            if bad:
                violations.append(f"{rel}: {', '.join(sorted(bad))}")
            extra = optional - stdlib - allowed
            if extra:
                notes.append(f"{rel}: {', '.join(sorted(extra))}")
    if violations:
        return (
            "fail",
            f"{len(violations)} file(s) import third-party code: "
            + "; ".join(violations[:3]),
        )
    detail = f"{len(modules)} module(s) import only the stdlib and siblings"
    if notes:
        detail += f" (optional: {'; '.join(notes[:2])})"
    return "ok", detail


def _run_dependency_check(repo_root: Path, modules: dict) -> tuple[str, str]:
    """Frontmatter deps must match the sibling modules actually imported."""
    names = set(modules) - _stdlib_names()
    problems: list[str] = []
    for name, mod in sorted(modules.items()):
        imported = _module_imports(repo_root, mod)
        actual = (imported & names) - {name}
        declared = set(mod.get("deps", [])) - {name}
        undeclared = actual - declared
        unused = declared - actual
        if undeclared:
            problems.append(
                f"{name} imports {', '.join(sorted(undeclared))} undeclared"
            )
        if unused:
            problems.append(f"{name} declares unimported {', '.join(sorted(unused))}")
    if problems:
        return "fail", "; ".join(problems[:4])
    return "ok", "frontmatter deps match the sibling imports"


def _pyproject_extras(repo_root: Path) -> set[str]:
    """Return the names of ``[project.optional-dependencies]`` extras."""
    try:
        text = (repo_root / "pyproject.toml").read_text(encoding="utf-8")
    except OSError:
        return set()
    section = re.search(
        r"\[project\.optional-dependencies\](.*?)(?=\n\[|\Z)", text, re.S
    )
    if not section:
        return set()
    return set(re.findall(r"^([A-Za-z0-9_-]+)\s*=\s*\[", section.group(1), re.M))


def _run_bench_extra_check(repo_root: Path, modules: dict) -> tuple[str, str]:
    """Benchmarks with a reference library need an extra that installs it."""
    extras = _pyproject_extras(repo_root)
    module_names = set(modules)
    stdlib = _stdlib_names()
    toon_pin = ""
    pin_file = repo_root / "requirements-bench-toon.txt"
    if pin_file.exists():
        toon_pin = pin_file.read_text(encoding="utf-8")

    missing: list[str] = []
    benchmarks = sorted(repo_root.glob("*/test_*_benchmark.py"))
    for bench in benchmarks:
        name = bench.parent.name
        try:
            source = bench.read_text(encoding="utf-8")
        except OSError:
            continue
        hard, _optional = _parse_imports(source)
        third_party = hard - stdlib - module_names - {"pytest", "pytest_benchmark"}
        if not third_party:
            continue
        extra = _BENCH_EXTRA_ALIASES.get(name, f"bench-{name}")
        if extra in extras:
            continue
        if name == "toon" and "toon-format" in toon_pin:
            continue
        missing.append(f"{name} ({', '.join(sorted(third_party))})")

    bench_modules = {bench.parent.name for bench in benchmarks}
    reverse_alias = {extra: name for name, extra in _BENCH_EXTRA_ALIASES.items()}
    stale = []
    for extra in sorted(extras):
        if not extra.startswith("bench-"):
            continue
        name = reverse_alias.get(extra, extra.removeprefix("bench-"))
        if name not in bench_modules:
            stale.append(extra)

    if missing or stale:
        parts = []
        if missing:
            parts.append("no extra for " + "; ".join(missing))
        if stale:
            parts.append("extra without a benchmark: " + ", ".join(stale))
        return "fail", "; ".join(parts)
    return "ok", f"{len(extras)} bench-* extra(s) match the benchmarks"


def _makefile_recipes(repo_root: Path) -> tuple[dict[str, set[str]], set[str]]:
    """Map each Makefile target to the test files its recipe mentions.

    Targets whose recipe builds the file list from make variables are returned
    in the second set: their contents cannot be checked statically.
    """
    try:
        lines = (repo_root / "Makefile").read_text(encoding="utf-8").splitlines()
    except OSError:
        return {}, set()
    recipes: dict[str, set[str]] = {}
    dynamic: set[str] = set()
    current: list[str] = []
    for line in lines:
        if line and not line[0].isspace():
            lhs = line.split(":", 1)[0].strip() if ":" in line else ""
            # Multi-target rules (`test lint: ...`) and double-colon rules.
            current = [
                token
                for token in lhs.split()
                if re.fullmatch(r"[A-Za-z0-9_.-]+", token)
            ]
            continue
        if not current or not line.strip():
            continue
        variables = set(re.findall(r"\$[({]([A-Za-z0-9_]+)[)}]", line))
        if variables - {"PYTEST", "PYTHON"}:
            dynamic.update(current)
            continue
        for target in current:
            recipes.setdefault(target, set()).update(
                token
                for token in line.split()
                if token.endswith(".py") and "test_" in token
            )
    return recipes, dynamic


def _run_makefile_wiring_check(repo_root: Path) -> tuple[str, str]:
    """Every test file must be reachable from the Makefile."""
    recipes, dynamic = _makefile_recipes(repo_root)
    if not recipes and not dynamic:
        return "skip", "no Makefile found"
    if {"test", "benchmark"} & dynamic:
        return "skip", "make test/benchmark is assembled from make variables"

    actual = {
        path.relative_to(repo_root).as_posix()
        for pattern in ("*/test_*.py", "test_*.py")
        for path in repo_root.glob(pattern)
        if "__pycache__" not in path.parts
    }
    benchmarks = {path for path in actual if path.endswith("_benchmark.py")}
    special = set(_BENCHMARKS_OUTSIDE_AGGREGATE) & actual
    correctness = actual - benchmarks - special

    in_test = recipes.get("test", set())
    in_bench = recipes.get("benchmark", set())

    problems: list[str] = []
    missing_tests = sorted(correctness - in_test)
    if missing_tests:
        problems.append(f"not in make test: {', '.join(missing_tests)}")
    missing_bench = sorted(benchmarks - in_bench)
    if missing_bench:
        problems.append(f"not in make benchmark: {', '.join(missing_bench)}")
    for name, target in _BENCHMARKS_OUTSIDE_AGGREGATE.items():
        if name in actual and name not in recipes.get(target, set()):
            problems.append(f"{name} is not in make {target}")
    stale = sorted((in_test | in_bench) - actual)
    if stale:
        problems.append(f"listed but absent: {', '.join(stale)}")

    if problems:
        return "fail", "; ".join(problems)
    return "ok", (
        f"{len(correctness)} test(s) in make test, "
        f"{len(benchmarks)} benchmark(s) in make benchmark"
    )


def _run_command_check(
    cmd: list[str],
    cwd: Path,
    *,
    ok_detail: str,
    fail_detail: str,
) -> tuple[str, str]:
    """Run *cmd* and turn its result into a check row."""
    try:
        proc = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    except FileNotFoundError:
        return "fail", f"{cmd[0]} is not installed"
    if proc.returncode == 0:
        return "ok", ok_detail
    tail = (proc.stdout + proc.stderr).strip().splitlines()[-20:]
    if tail:
        print("\n".join(tail), file=sys.stderr)
    last = tail[-1] if tail else f"exit {proc.returncode}"
    return "fail", f"{fail_detail}: {last}"


def _run_lint_check(repo_root: Path) -> tuple[str, str]:
    """Delegate linting to pre-commit, the same hooks CI runs."""
    return _run_command_check(
        ["pre-commit", "run", "--all-files"],
        repo_root,
        ok_detail="pre-commit hooks pass",
        fail_detail="pre-commit hooks failed",
    )


def _run_tests_check(repo_root: Path, modules: dict, selection: str) -> tuple[str, str]:
    """Run correctness tests, optionally limited to comma-separated modules."""
    if selection:
        names = [part.strip() for part in selection.split(",") if part.strip()]
        unknown = [name for name in names if name not in modules]
        if unknown:
            return "fail", f"unknown module(s): {', '.join(unknown)}"
        files: list[Path] = []
        untested: list[str] = []
        for name in names:
            found = sorted(
                path
                for path in (repo_root / name).glob("test_*.py")
                if not path.name.endswith("_benchmark.py")
            )
            if not found:
                untested.append(name)
            files.extend(found)
        if untested:
            return "fail", f"no correctness tests for: {', '.join(untested)}"
        detail = f"{len(files)} test file(s) for {', '.join(names)}"
    else:
        files = sorted(
            path
            for pattern in ("*/test_*.py", "test_*.py")
            for path in repo_root.glob(pattern)
            if not path.name.endswith("_benchmark.py")
            and path.name not in _BENCHMARKS_OUTSIDE_AGGREGATE
        )
        detail = f"{len(files)} correctness test file(s)"

    return _run_command_check(
        [sys.executable, "-m", "pytest", *map(str, files), "-q", "-rs"],
        repo_root,
        ok_detail=f"{detail} passed",
        fail_detail="tests failed",
    )


def cmd_release_check(args: argparse.Namespace) -> None:
    """Run the checks that must pass before a release is tagged."""
    repo_root = _require_source_tree("release-check")
    results: list[tuple[str, str, str]] = []

    modules = _scan_modules(repo_root)
    if not modules:
        _die("no modules found")
    status_map = _find_changed_modules(repo_root, modules)
    stale = sorted(
        name for name, status in status_map.items() if status in ("modified", "new")
    )
    if stale:
        results.append(
            (
                "module-versions",
                "fail",
                f"{len(stale)} module(s) need a bump: {', '.join(stale)}",
            )
        )
    else:
        results.append(
            (
                "module-versions",
                "ok",
                f"{len(modules)} modules match their declared versions",
            )
        )

    manifest_ok, manifest_detail = _manifest_consistency(repo_root)
    results.append(("manifest", "ok" if manifest_ok else "fail", manifest_detail))

    project_version = _read_declared_version(repo_root)
    if project_version is None:
        results.append(
            ("project-version", "fail", "pyproject.toml declares no version")
        )
    elif project_version != __version__:
        results.append(
            (
                "project-version",
                "fail",
                f"pyproject.toml has {project_version}, zerodep.py has {__version__}",
            )
        )
    elif not _CALVER_RE.match(project_version):
        results.append(
            (
                "project-version",
                "fail",
                f"{project_version} is not CalVer (YYYY.M.D or YYYY.M.D.N)",
            )
        )
    else:
        results.append(
            (
                "project-version",
                "ok",
                f"{project_version} is CalVer and matches zerodep.py",
            )
        )

    requested = getattr(args, "version", None)
    if requested is not None:
        if not _CALVER_RE.match(requested):
            results.append(
                (
                    "release-version",
                    "fail",
                    f"{requested} is not CalVer (YYYY.M.D or YYYY.M.D.N)",
                )
            )
        else:
            tags = subprocess.run(
                ["git", "tag", "-l", f"v{requested}"],
                cwd=repo_root,
                capture_output=True,
                text=True,
            )
            if tags.returncode == 0 and tags.stdout.strip():
                results.append(
                    (
                        "release-version",
                        "fail",
                        f"tag v{requested} already exists; re-run with an "
                        f"existing version to republish instead",
                    )
                )
            else:
                results.append(
                    ("release-version", "ok", f"v{requested} is free to tag")
                )

    results.append(("stdlib-imports", *_run_stdlib_check(repo_root, modules)))
    results.append(("dependencies", *_run_dependency_check(repo_root, modules)))
    results.append(("benchmark-extras", *_run_bench_extra_check(repo_root, modules)))
    results.append(("makefile-wiring", *_run_makefile_wiring_check(repo_root)))
    results.append(("docs-index", *_run_docs_index_check(repo_root)))

    if getattr(args, "with_lint", False):
        results.append(("lint", *_run_lint_check(repo_root)))
    if getattr(args, "with_tests", None) is not None:
        results.append(
            ("tests", *_run_tests_check(repo_root, modules, args.with_tests))
        )

    if getattr(args, "allow_dirty", False):
        results.append(("working-tree", "skip", "--allow-dirty"))
    else:
        results.append(("working-tree", *_working_tree_status(repo_root)))

    headers = ("Check", "Result", "Detail")
    widths = [max(len(headers[i]), *(len(r[i]) for r in results)) for i in range(3)]
    fmt = "  ".join(f"{{:<{w}}}" for w in widths)
    print(fmt.format(*headers))
    print(fmt.format(*("-" * w for w in widths)))
    for row in results:
        print(fmt.format(*row))

    failed = [name for name, status, _ in results if status == "fail"]
    if failed:
        _warn(f"{len(failed)} release check(s) failed: {', '.join(failed)}")
        sys.exit(1)
    _ok("release-check passed")


def cmd_dep_graph(args: argparse.Namespace) -> None:
    """Show module dependency relationships."""
    repo_root = _require_source_tree("dep-graph")
    modules = _scan_modules(repo_root)
    if not modules:
        _die("no modules found")

    reverse_deps = _build_reverse_deps(modules)

    if args.module:
        # Single module detail view
        name = args.module
        if name not in modules:
            _die(
                f"unknown module: {name!r}. "
                "Run 'zerodep list' to see available modules."
            )
        mod = modules[name]
        deps = mod.get("deps", [])
        rev = reverse_deps.get(name, [])
        trans = _transitive_dependents({name}, reverse_deps) - {name}

        print(f"Module: {name} (v{mod['version']})")
        print(f"  Depends on: {', '.join(sorted(deps)) or '(none)'}")
        print(f"  Depended on by: {', '.join(sorted(rev)) or '(none)'}")
        if trans:
            print(f"  Transitively affects: {', '.join(sorted(trans))}")
        return

    # Table view: show all modules that participate in any dependency
    rows: list[tuple[str, str, str]] = []
    for mod_name in sorted(modules):
        deps = modules[mod_name].get("deps", [])
        rev = reverse_deps.get(mod_name, [])
        if not deps and not rev:
            continue
        rows.append(
            (
                mod_name,
                ", ".join(sorted(deps)) or "(none)",
                ", ".join(sorted(rev)) or "(none)",
            )
        )

    if not rows:
        _ok("no inter-module dependencies found")
        return

    headers = ("Module", "Depends on", "Depended on by")
    widths = [max(len(headers[i]), *(len(r[i]) for r in rows)) for i in range(3)]
    fmt = "  ".join(f"{{:<{w}}}" for w in widths)
    print(fmt.format(*headers))
    print(fmt.format(*("-" * w for w in widths)))
    for row in rows:
        print(fmt.format(*row))


def _determine_changed(
    args: argparse.Namespace, modules: dict, repo_root: Path
) -> set[str]:
    """Return the set of module names to treat as changed.

    If explicit modules are given on the CLI they are validated and returned;
    otherwise auto-detection via git is used.
    """
    if args.modules:
        for name in args.modules:
            if name not in modules:
                _die(
                    f"unknown module: {name!r}. "
                    "Run 'zerodep list' to see available modules."
                )
        return set(args.modules)
    status_map = _find_changed_modules(repo_root, modules)
    return {m for m, s in status_map.items() if s in ("modified", "new")}


def _run_module_test(mod_name: str, modules: dict, repo_root: Path) -> tuple[str, str]:
    """Run the test suite for a single module.

    Returns:
        ``(outcome, detail)`` where *outcome* is one of
        ``"pass"``, ``"FAIL"``, ``"skip"``, or ``"error"``.
    """
    test_file = _find_test_file(mod_name, modules, repo_root)
    if test_file is None:
        return ("skip", "no test file")

    try:
        result = subprocess.run(
            [sys.executable, "-m", "pytest", str(test_file), "-x", "--tb=short", "-q"],
            cwd=repo_root,
            capture_output=True,
            text=True,
            timeout=120,
        )
    except subprocess.TimeoutExpired:
        return ("FAIL", "timeout (120s)")
    except subprocess.SubprocessError as e:
        return ("error", str(e))

    if result.returncode == 0:
        return ("pass", "")
    summary = result.stdout.strip().split("\n")[-1] if result.stdout else ""
    return ("FAIL", summary)


def _print_test_report(results: list[tuple[str, str, str, str]]) -> None:
    """Print a formatted test-results table and summary line."""
    headers = ("Module", "Changed", "Test", "Detail")
    widths = [max(len(headers[i]), *(len(r[i]) for r in results)) for i in range(4)]
    fmt = "  ".join(f"{{:<{w}}}" for w in widths)
    print(fmt.format(*headers))
    print(fmt.format(*("-" * w for w in widths)))
    for row in results:
        print(fmt.format(*row))

    passed = sum(1 for r in results if r[2] == "pass")
    failed = sum(1 for r in results if r[2] == "FAIL")
    skipped = sum(1 for r in results if r[2] == "skip")
    print()
    parts = [f"{passed} passed"]
    if failed:
        parts.append(f"{failed} failed")
    if skipped:
        parts.append(f"{skipped} skipped")
    print(", ".join(parts))


def cmd_dep_check(args: argparse.Namespace) -> None:
    """Test changed modules and their downstream dependents."""
    repo_root = _require_source_tree("dep-check")
    modules = _scan_modules(repo_root)
    if not modules:
        _die("no modules found")

    changed = _determine_changed(args, modules, repo_root)
    if not changed:
        _ok("all modules up-to-date, nothing to check")
        return

    reverse_deps = _build_reverse_deps(modules)
    affected = _transitive_dependents(changed, reverse_deps)
    downstream = affected - changed

    print(f"Changed modules: {', '.join(sorted(changed))}")
    if downstream:
        print(f"Affected downstream: {', '.join(sorted(downstream))}")
    print(f"Total modules to test: {len(affected)}")
    print()

    results: list[tuple[str, str, str, str]] = []
    for mod_name in sorted(affected):
        is_changed = "yes" if mod_name in changed else "no"
        outcome, detail = _run_module_test(mod_name, modules, repo_root)
        results.append((mod_name, is_changed, outcome, detail))

    _print_test_report(results)
    if any(r[2] == "FAIL" for r in results):
        sys.exit(1)


def cmd_version(args: argparse.Namespace) -> None:
    """Print version."""
    _ok(f"zerodep {__version__}")


# ── Genie integration ──


#: Entry-point group an installed package may declare for a zerodep command.
_COMMAND_ENTRY_POINT_GROUP = "zerodep.commands"


def _version_key(value: str) -> tuple[int, ...]:
    """Turn a dotted numeric version into a comparable tuple."""
    return tuple(int(part) for part in re.findall(r"\d+", value or ""))


def _installed_genie_entry() -> metadata.EntryPoint | None:
    """Return the newest installed ``genie`` command entry point, if any."""
    try:
        entries = metadata.entry_points(group=_COMMAND_ENTRY_POINT_GROUP)
    except Exception:  # noqa: BLE001 - broken metadata must not stop the CLI
        return None
    newest: tuple[tuple[int, ...], metadata.EntryPoint] | None = None
    for entry in entries:
        if entry.name != "genie":
            continue
        dist = getattr(entry, "dist", None)
        version = getattr(dist, "version", "") if dist is not None else ""
        key = _version_key(version)
        if newest is None or key > newest[0]:
            newest = (key, entry)
    return newest[1] if newest is not None else None


def _genie_script_path() -> Path | None:
    """Locate a source checkout of genie.py without importing it.

    ``ZERODEP_GENIE_PATH`` is handled by the caller. Otherwise look for a
    sibling checkout.
    """
    here = Path(__file__).resolve().parent
    for candidate in (
        here.parent / "zerodep-genie" / "genie.py",
        here / "zerodep-genie" / "genie.py",
    ):
        if candidate.is_file():
            return candidate
    return None


def _load_genie_module(path: Path) -> ModuleType:
    """Load genie.py from *path* with its repository root importable."""
    root = str(path.parent)
    added = root not in sys.path
    if added:
        sys.path.insert(0, root)
    try:
        spec = importlib.util.spec_from_file_location("_zerodep_genie", path)
        if spec is None or spec.loader is None:
            raise ImportError(f"cannot create a module spec for {path}")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
    finally:
        if added:
            try:
                sys.path.remove(root)
            except ValueError:
                pass


def _genie_remainder(raw: list[str]) -> list[str] | None:
    """Return the args after a top-level ``genie`` command, if present.

    Global zerodep options may precede it. Returns None when the first
    positional is some other command, when help is requested, or when ``--``
    ends option parsing.
    """
    index = 0
    while index < len(raw):
        token = raw[index]
        if token in ("-h", "--help", "--"):
            return None
        if token == "--ref":
            index += 2
            continue
        if token.startswith("-"):
            index += 1
            continue
        if token == "genie":
            return raw[index + 1 :]
        return None
    return None


def _main_from_path(path: Path) -> object | None:
    """Load ``main`` from a genie.py checkout, exiting on failure."""
    if not path.is_file():
        print(f"error: zerodep-genie CLI not found: {path}", file=sys.stderr)
        sys.exit(2)
    try:
        module = _load_genie_module(path)
    except (ImportError, OSError) as exc:
        print(f"error: cannot load {path}: {exc}", file=sys.stderr)
        sys.exit(2)
    return getattr(module, "main", None)


def cmd_genie(args: argparse.Namespace) -> None:
    """Run the newest installed genie, or a source checkout as a fallback."""
    override = os.environ.get("ZERODEP_GENIE_PATH")
    if override:
        main_fn = _main_from_path(Path(override).expanduser())
    else:
        entry = _installed_genie_entry()
        if entry is not None:
            try:
                main_fn = entry.load()
            except Exception as exc:  # noqa: BLE001 - report any load failure
                print(
                    f"error: cannot load installed genie ({entry.value}): {exc}",
                    file=sys.stderr,
                )
                sys.exit(2)
        else:
            path = _genie_script_path()
            if path is None:
                print(
                    "error: zerodep-genie CLI not found; install "
                    "zerodep-genie or set ZERODEP_GENIE_PATH to genie.py",
                    file=sys.stderr,
                )
                sys.exit(2)
            main_fn = _main_from_path(path)
    if not callable(main_fn):
        print("error: zerodep-genie entry point is not callable", file=sys.stderr)
        sys.exit(2)
    main_fn(args.genie_args)


# ── CLI Entry Point ──


def main(argv: list[str] | None = None) -> None:
    """CLI dispatcher."""
    raw = list(sys.argv[1:] if argv is None else argv)
    genie_args = _genie_remainder(raw)
    if genie_args is not None:
        cmd_genie(argparse.Namespace(genie_args=genie_args))
        return

    parser = argparse.ArgumentParser(
        prog="zerodep",
        description="Copy zero-dependency Python modules into your project.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""\
            examples:
              zerodep list                   List all available modules
              zerodep info sse               Show module details and deps
              zerodep add scheduler          Copy scheduler.py to current dir
              zerodep add sse retry -d lib/  Copy sse + httpclient + retry to lib/
              zerodep add sse --nested       Copy into sse/ and httpclient/ subdirs
              zerodep add sse --no-deps      Copy only sse.py, skip httpclient
              zerodep status                 Show installed modules and state
              zerodep remove sse             Remove a module and update the lock
              zerodep list --category text   List modules in one category
              zerodep search http            Search names and descriptions
              zerodep add sse --dry-run      Show what would be copied
              zerodep update --diff          Preview upstream changes
              zerodep --ref master add sse  Install from a branch or commit
              zerodep new mymodule           Scaffold a new module
              zerodep bump                   Auto-bump changed module versions
              zerodep bump --minor yaml      Bump a specific module (minor)
              zerodep manifest               Regenerate manifest.json
              zerodep version-check          Check for modules needing a bump
              zerodep release-check          Run the pre-release checks
              zerodep dep-graph              Show all module dependencies
              zerodep dep-graph yaml         Show dependencies for yaml module
              zerodep dep-check              Test changed modules + dependents
              zerodep dep-check yaml config  Test specific modules + dependents
              zerodep genie --help          Run the zerodep-genie CLI
        """),
    )
    parser.add_argument(
        "--offline",
        action="store_true",
        help="use only cached files, no network",
    )
    parser.add_argument(
        "--local",
        action="store_true",
        help="use local manifest.json instead of fetching from remote",
    )
    parser.add_argument(
        "--ref",
        default=None,
        help="source ref: release tag, branch, or commit "
        "(default: latest release, cached for 1h)",
    )

    sub = parser.add_subparsers(dest="command")

    # list
    p_list = sub.add_parser("list", help="list available modules")
    p_list.add_argument(
        "--category", default=None, help="only show modules in this category"
    )
    p_list.add_argument(
        "--json",
        dest="json_output",
        action="store_true",
        help="output JSON instead of a table",
    )

    # search
    p_search = sub.add_parser(
        "search", help="search modules by name, description, or metadata"
    )
    p_search.add_argument("terms", nargs="+", help="terms; all must match")
    p_search.add_argument(
        "--json",
        dest="json_output",
        action="store_true",
        help="output JSON instead of a table",
    )

    # remove
    p_remove = sub.add_parser("remove", help="remove installed modules")
    p_remove.add_argument("modules", nargs="+", help="module names to remove")
    p_remove.add_argument(
        "-d",
        "--dir",
        default=None,
        help="target directory (default: from pyproject.toml or .)",
    )
    p_remove.add_argument("-y", "--yes", action="store_true", help="skip confirmation")
    p_remove.add_argument(
        "-f",
        "--force",
        action="store_true",
        help="delete files that were modified locally",
    )
    p_remove.add_argument(
        "--dry-run", action="store_true", help="show what would be removed"
    )
    p_remove.add_argument(
        "--json",
        dest="json_output",
        action="store_true",
        help="output JSON instead of a table",
    )

    # info
    p_info = sub.add_parser("info", help="show module details")
    p_info.add_argument("module", help="module name")

    # add
    p_add = sub.add_parser("add", help="copy modules to your project")
    p_add.add_argument("modules", nargs="+", help="module names to copy")
    p_add.add_argument(
        "-d",
        "--dir",
        default=None,
        help="target directory (default: from pyproject.toml or .)",
    )
    p_add.add_argument(
        "--nested", action="store_true", help="use subdirectories per module"
    )
    p_add.add_argument("--no-deps", action="store_true", help="skip dependencies")
    p_add.add_argument(
        "--bundle",
        action="store_true",
        help="emit one self-contained file per requested module, including deps",
    )
    p_add.add_argument(
        "--trim",
        action="append",
        metavar="SYMBOL",
        default=None,
        help=(
            "keep only definitions reachable from SYMBOL (repeatable or "
            "comma-separated); with --bundle trims the embedded closure"
        ),
    )
    p_add.add_argument("-y", "--yes", action="store_true", help="skip confirmation")
    p_add.add_argument(
        "-f", "--force", action="store_true", help="overwrite without prompt"
    )
    p_add.add_argument(
        "--no-lock",
        action="store_true",
        help="do not write zerodep.lock.json",
    )
    p_add.add_argument(
        "--dry-run", action="store_true", help="show the plan without copying"
    )

    # update
    p_update = sub.add_parser("update", help="update existing modules")
    p_update.add_argument(
        "modules", nargs="*", default=[], help="module names to update"
    )
    p_update.add_argument(
        "-d",
        "--dir",
        default=None,
        help="target directory (default: from pyproject.toml or .)",
    )
    p_update.add_argument(
        "--nested", action="store_true", help="use subdirectories per module"
    )
    p_update.add_argument("--no-deps", action="store_true", help="skip dependencies")
    p_update.add_argument(
        "--all",
        dest="update_all",
        action="store_true",
        help="update all outdated modules",
    )
    p_update.add_argument(
        "-f",
        "--force",
        action="store_true",
        help="also overwrite local edits or downgrade a newer install",
    )
    p_update.add_argument(
        "--diff",
        action="store_true",
        help="show the changes without writing anything",
    )
    p_update.add_argument(
        "--check",
        action="store_true",
        help="exit 1 when any selected module needs attention",
    )
    p_update.add_argument(
        "--no-lock",
        action="store_true",
        help="do not write zerodep.lock.json",
    )
    p_update.add_argument(
        "--dry-run", action="store_true", help="show what would be updated"
    )

    # status
    p_status = sub.add_parser(
        "status", help="show installed modules and whether they changed locally"
    )
    p_status.add_argument(
        "-d",
        "--dir",
        default=None,
        help="target directory (default: from pyproject.toml or .)",
    )
    p_status.add_argument(
        "--json",
        dest="json_output",
        action="store_true",
        help="output JSON instead of table",
    )
    p_status.add_argument(
        "--exit-code",
        action="store_true",
        help="exit 1 when any module is not up-to-date",
    )

    # new
    p_new = sub.add_parser("new", help="scaffold a new module")
    p_new.add_argument("name", help="module name (lowercase, e.g. mymodule)")
    p_new.add_argument(
        "--category",
        default="utility",
        choices=_VALID_CATEGORIES,
        help="module category (default: utility)",
    )
    p_new.add_argument(
        "--tier",
        default="simple",
        choices=_VALID_TIERS,
        help="module tier (default: simple)",
    )
    p_new.add_argument("--deps", nargs="*", default=[], help="module dependencies")
    p_new.add_argument(
        "--from",
        dest="from_file",
        default=None,
        metavar="FILE",
        help="create module from existing Python file",
    )

    # bump
    p_bump = sub.add_parser("bump", help="bump module versions")
    p_bump.add_argument(
        "modules",
        nargs="*",
        default=[],
        help="modules to bump (default: auto-detect changed)",
    )
    bump_level = p_bump.add_mutually_exclusive_group()
    bump_level.add_argument(
        "--patch", action="store_true", default=True, help="patch bump (default)"
    )
    bump_level.add_argument("--minor", action="store_true", help="minor bump")
    bump_level.add_argument("--major", action="store_true", help="major bump")

    # outdated
    p_outdated = sub.add_parser(
        "outdated", help="check local files for upstream changes"
    )
    p_outdated.add_argument(
        "-d",
        "--dir",
        default=None,
        help="target directory (default: from pyproject.toml or .)",
    )
    p_outdated.add_argument(
        "--json",
        dest="json_output",
        action="store_true",
        help="output JSON instead of table",
    )
    p_outdated.add_argument(
        "--exit-code",
        action="store_true",
        help="exit 1 if outdated or renamed modules found",
    )

    # manifest
    p_manifest = sub.add_parser("manifest", help="regenerate manifest.json from source")
    p_manifest.add_argument(
        "--check",
        action="store_true",
        help="verify manifest.json is current without rewriting it",
    )

    # version-check
    p_vcheck = sub.add_parser(
        "version-check", help="check modules for uncommitted version bumps"
    )
    p_vcheck.add_argument(
        "--strict",
        action="store_true",
        help="exit with code 1 if any module needs a bump",
    )
    p_vcheck.add_argument(
        "--dunder",
        action="store_true",
        help=(
            "check only for __version__/frontmatter drift (fast, no git "
            "history needed); ignores --strict and ignores the usual "
            "needs-a-bump check"
        ),
    )

    # release-check
    p_rcheck = sub.add_parser(
        "release-check",
        help="run the pre-release checks (versions, manifest, deps, docs index, tree)",
    )
    p_rcheck.add_argument(
        "--allow-dirty",
        action="store_true",
        help="skip the uncommitted-changes check",
    )
    p_rcheck.add_argument(
        "--version",
        default=None,
        help="version that will be tagged; must be CalVer and not already tagged",
    )
    p_rcheck.add_argument(
        "--with-lint",
        action="store_true",
        help="also run the pre-commit hooks",
    )
    p_rcheck.add_argument(
        "--with-tests",
        nargs="?",
        const="",
        default=None,
        metavar="MODULES",
        help="also run tests; MODULES is an optional comma-separated list "
        "(default: every module)",
    )

    # dep-graph
    p_depgraph = sub.add_parser("dep-graph", help="show module dependency graph")
    p_depgraph.add_argument(
        "module", nargs="?", default=None, help="specific module (default: all)"
    )

    # dep-check
    p_depcheck = sub.add_parser(
        "dep-check", help="test changed modules and their dependents"
    )
    p_depcheck.add_argument(
        "modules", nargs="*", default=[], help="modules to check (default: auto-detect)"
    )

    # version
    sub.add_parser("version", help="show version")

    # genie
    sub.add_parser("genie", help="run the zerodep-genie pipeline")

    args = parser.parse_args(raw)

    if args.command is None:
        parser.print_help()
        sys.exit(0)

    # ``zerodep -- genie`` reaches argparse as a positional; reject it here
    # instead of falling through to a missing dispatch entry.
    if args.command == "genie":
        parser.error("'genie' must appear before '--'")

    # Only commands that read the remote index need a resolvable ref; the
    # repo-maintenance commands must work offline and without network latency.
    if args.command in {
        "list",
        "search",
        "info",
        "add",
        "update",
        "remove",
        "status",
        "outdated",
    }:
        args.ref = _resolve_ref(args.ref, offline=args.offline, local=args.local)
    else:
        args.ref = args.ref or BRANCH

    commands = {
        "list": cmd_list,
        "search": cmd_search,
        "info": cmd_info,
        "add": cmd_add,
        "update": cmd_update,
        "remove": cmd_remove,
        "status": cmd_status,
        "new": cmd_new,
        "bump": cmd_bump,
        "outdated": cmd_outdated,
        "manifest": cmd_manifest,
        "version-check": cmd_version_check,
        "release-check": cmd_release_check,
        "dep-graph": cmd_dep_graph,
        "dep-check": cmd_dep_check,
        "version": cmd_version,
    }
    commands[args.command](args)


if __name__ == "__main__":
    main()
