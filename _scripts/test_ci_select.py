"""Tests for the CI changed-module selector in ``ci_select.py``."""

import importlib.util
import json
import subprocess
from pathlib import Path

import pytest

_SCRIPT = Path(__file__).resolve().with_name("ci_select.py")
_SPEC = importlib.util.spec_from_file_location("ci_select", _SCRIPT)
assert _SPEC is not None and _SPEC.loader is not None
ci_select = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(ci_select)


def _write_repo(root, modules=None, tests=None):
    """Write a minimal repo layout and return the test-file list."""
    if modules is None:
        modules = {
            "mod": {"deps": []},
            "user": {"deps": ["mod"]},
            "other": {"deps": []},
        }
    (root / "manifest.json").write_text(json.dumps({"modules": modules}))
    (root / "pyproject.toml").write_text(
        "[project.optional-dependencies]\n"
        'bench-mod = ["x==1"]\n'
        'bench-http = ["httpx==1"]\n'
        'bench-search = ["rank-bm25==1"]\n'
        'bench-semantic_search = ["faiss==1"]\n'
    )
    if tests is None:
        tests = [
            "test_cli.py",
            "mod/test_mod.py",
            "user/test_user.py",
            "other/test_other.py",
        ]
        tests += ["mod/test_extra_%02d.py" % i for i in range(60)]
    for name in tests:
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("")
    recipe = "test:\n\t$(PYTEST) " + " ".join(tests) + " -v -rs\n"
    (root / "Makefile").write_text(recipe)
    return tests


def test_changed_module_includes_transitive_dependents():
    modules = {"a", "b", "c", "d"}
    deps = {"a": [], "b": ["a"], "c": ["b"], "d": []}
    tests = [
        "a/test_a.py",
        "b/test_b.py",
        "c/test_c.py",
        "d/test_d.py",
        "test_cli.py",
    ]

    result = ci_select.build_selection(["a/a.py"], modules, deps, tests, set())

    assert result["full"] is False
    assert result["modules"] == ["a", "b", "c"]
    assert result["tests"] == ["a/test_a.py", "b/test_b.py", "c/test_c.py"]
    assert result["extras"] == []


@pytest.mark.parametrize(
    "path",
    [
        "zerodep.py",
        "pyproject.toml",
        "Makefile",
        "manifest.json",
        "conftest.py",
        "mod/conftest.py",
        "requirements-bench-toon.txt",
        ".pre-commit-config.yaml",
        ".github/workflows/ci.yml",
        "_scripts/generate_module_index.py",
        "test_cli.py",
        "test_cold_start.py",
    ],
)
def test_shared_files_force_full_selection(path):
    result = ci_select.build_selection(
        [path], {"mod"}, {"mod": []}, ["mod/test_mod.py"], {"bench-mod"}
    )

    assert result["full"] is True
    assert result["tests"] == ["mod/test_mod.py"]
    assert result["extras"] == [ci_select.ALL_EXTRAS]
    assert result["modules"] == ["mod"]


def test_unknown_top_level_path_forces_full_selection():
    result = ci_select.build_selection(
        ["random/file.py"], {"mod"}, {"mod": []}, ["mod/test_mod.py"], set()
    )

    assert result["full"] is True


def test_docs_only_returns_empty_selection():
    changed = [
        "docs_en/guide.md",
        "docs_zh/guide.md",
        "README.md",
        "LICENSE",
        ".gitignore",
    ]

    result = ci_select.build_selection(
        changed, {"mod"}, {"mod": []}, ["mod/test_mod.py"], {"bench-mod"}
    )

    assert result == {
        "full": False,
        "tests": [],
        "extras": [],
        "modules": [],
    }


def test_docs_do_not_mask_module_change():
    result = ci_select.build_selection(
        ["docs_en/guide.md", "mod/mod.py"],
        {"mod"},
        {"mod": []},
        ["mod/test_mod.py"],
        {"bench-mod"},
    )

    assert result["full"] is False
    assert result["tests"] == ["mod/test_mod.py"]


def test_empty_diff_fails_open_to_full():
    result = ci_select.build_selection(
        [], {"mod"}, {"mod": []}, ["mod/test_mod.py"], set()
    )

    assert result["full"] is True
    assert result["tests"] == ["mod/test_mod.py"]


def test_module_change_without_matching_tests_fails_open(capsys):
    result = ci_select.build_selection(
        ["lonely/lonely.py"],
        {"lonely"},
        {"lonely": []},
        ["mod/test_mod.py"],
        set(),
    )

    assert result["full"] is True
    assert result["tests"] == ["mod/test_mod.py"]
    assert "no tests matched" in capsys.readouterr().err


def test_alias_extras_map_non_bench_named_modules():
    available = {"bench-http", "bench-search", "bench-semantic_search"}

    extras = ci_select.select_extras(
        {"httpclient", "sparse_search", "semantic_search"}, available
    )

    assert extras == ["bench-http", "bench-semantic_search", "bench-search"]


def test_direct_bench_extra_is_preferred_over_alias():
    extras = ci_select.select_extras({"httpclient"}, {"bench-http", "bench-httpclient"})

    assert extras == ["bench-httpclient"]


def test_unknown_module_has_no_extra():
    assert ci_select.select_extras({"mystery"}, {"bench-mod"}) == []


def test_parse_makefile_recipe_stops_at_next_target():
    text = (
        ".PHONY: test\n"
        "\n"
        "test:\n"
        "\t$(PYTEST) test_cli.py a2a/test_a2a.py -v -rs\n"
        "\n"
        "test-other:\n"
        "\t$(PYTEST) other/test_other.py -v\n"
    )

    assert ci_select.parse_makefile_test_files(text) == [
        "test_cli.py",
        "a2a/test_a2a.py",
    ]


def test_short_makefile_falls_back_to_directory_glob(tmp_path):
    (tmp_path / "Makefile").write_text("test:\n\t$(PYTEST) mod/test_mod.py -v\n")
    (tmp_path / "mod").mkdir()
    (tmp_path / "mod" / "test_mod.py").write_text("")
    (tmp_path / "mod" / "test_mod_benchmark.py").write_text("")

    assert ci_select.discover_test_files(str(tmp_path)) == ["mod/test_mod.py"]


def test_parse_extra_names_reads_only_the_dependency_section():
    text = (
        "[project.optional-dependencies]\n"
        "bench-a = [\n"
        '    "x==1",\n'
        "]\n"
        'dev = ["y"]\n'
        "\n"
        "[tool.other]\n"
        "bench-z = []\n"
    )

    assert ci_select.parse_extra_names(text) == {"bench-a", "dev"}


def test_alias_extras_exist_in_the_real_pyproject():
    root = Path(__file__).resolve().parent.parent
    available = ci_select.load_extra_names(str(root / "pyproject.toml"))

    assert {"bench-http", "bench-search", "bench-semantic_search"} <= available


def test_git_success_selects_changed_module(tmp_path):
    _write_repo(tmp_path)

    def runner(command, cwd):
        return subprocess.CompletedProcess(command, 0, "mod/mod.py\n", "")

    selection = ci_select.select(str(tmp_path), base="origin/master", runner=runner)

    assert selection["full"] is False
    assert selection["modules"] == ["mod", "user"]
    assert "mod/test_mod.py" in selection["tests"]
    assert "user/test_user.py" in selection["tests"]
    assert "other/test_other.py" not in selection["tests"]
    assert "test_cli.py" not in selection["tests"]
    assert selection["extras"] == ["bench-mod"]


def test_git_diff_includes_deleted_paths(tmp_path):
    _write_repo(tmp_path)
    calls = []

    def runner(command, cwd):
        calls.append(command)
        return subprocess.CompletedProcess(command, 0, "mod/mod.py\n", "")

    ci_select.select(str(tmp_path), base="origin/master", runner=runner)

    assert "--diff-filter" not in calls[0]


def test_git_failure_fails_open_to_full(tmp_path, capsys):
    tests = _write_repo(tmp_path)
    calls = []

    def failing_runner(command, cwd):
        calls.append((command, cwd))
        return subprocess.CompletedProcess(command, 128, "", "fatal: bad revision")

    selection = ci_select.select(
        str(tmp_path), base="origin/master", runner=failing_runner
    )

    assert selection["full"] is True
    assert selection["tests"] == tests
    assert selection["extras"] == [ci_select.ALL_EXTRAS]
    assert calls[0][0][-1] == "origin/master...HEAD"
    assert "using the full suite" in capsys.readouterr().err


def test_main_full_json(tmp_path, capsys):
    tests = _write_repo(tmp_path)

    code = ci_select.main(["--full", "--mode", "json", "--repo-root", str(tmp_path)])

    assert code == 0
    data = json.loads(capsys.readouterr().out)
    assert data["full"] is True
    assert data["tests"] == tests


# ---------------------------------------------------------------------------
# Matrix selection (``--mode matrix``)
# ---------------------------------------------------------------------------

FULL_MATRIX = ["3.10", "3.11", "3.12", "3.13"]
REDUCED_MATRIX = ["3.10", "3.12"]

CI_ONLY_PATHS = [
    ".github/workflows/ci.yml",
    ".github/workflows/lint-test.yml",
    ".github/workflows/release.yml",
    ".github/workflows/benchmark.yml",
    ".github/labels.yml",
    "_scripts/ci_select.py",
]

NON_CI_PATHS = [
    "mod/mod.py",
    "pyproject.toml",
    "zerodep.py",
    "manifest.json",
    "conftest.py",
    "test_cli.py",
    # These define how the suite runs or which reference library it pins:
    # a reduced matrix cannot validate them.
    "Makefile",
    ".pre-commit-config.yaml",
    "requirements-bench-toon.txt",
]


def _fixed_runner(stdout, returncode=0, stderr=""):
    """Return a git runner that always reports *stdout*."""

    def runner(command, cwd):
        return subprocess.CompletedProcess(command, returncode, stdout, stderr)

    return runner


@pytest.mark.parametrize("path", CI_ONLY_PATHS)
def test_ci_only_change_keeps_reduced_matrix(tmp_path, path):
    _write_repo(tmp_path)

    matrix = ci_select.select_matrix(str(tmp_path), runner=_fixed_runner(path + "\n"))

    assert matrix == REDUCED_MATRIX


def test_docs_only_change_keeps_reduced_matrix(tmp_path):
    _write_repo(tmp_path)

    matrix = ci_select.select_matrix(
        str(tmp_path),
        runner=_fixed_runner("docs_en/guide.md\ndocs_zh/guide.md\nREADME.md\n"),
    )

    assert matrix == REDUCED_MATRIX


@pytest.mark.parametrize("path", NON_CI_PATHS)
def test_non_ci_change_keeps_full_matrix(tmp_path, path):
    _write_repo(tmp_path)

    matrix = ci_select.select_matrix(str(tmp_path), runner=_fixed_runner(path + "\n"))

    assert matrix == FULL_MATRIX


def test_mixed_ci_and_module_change_keeps_full_matrix(tmp_path):
    _write_repo(tmp_path)

    matrix = ci_select.select_matrix(
        str(tmp_path), runner=_fixed_runner("Makefile\nmod/mod.py\n")
    )

    assert matrix == FULL_MATRIX


def test_empty_diff_keeps_full_matrix(tmp_path):
    _write_repo(tmp_path)

    matrix = ci_select.select_matrix(str(tmp_path), runner=_fixed_runner(""))

    assert matrix == FULL_MATRIX


def test_git_failure_keeps_full_matrix(tmp_path, capsys):
    _write_repo(tmp_path)

    matrix = ci_select.select_matrix(
        str(tmp_path),
        runner=_fixed_runner("", returncode=128, stderr="fatal: bad revision"),
    )

    assert matrix == FULL_MATRIX
    assert "using the full suite" in capsys.readouterr().err


def test_unreadable_manifest_keeps_full_matrix(tmp_path):
    # No manifest.json: an unreadable manifest is ambiguous, so fail open.
    matrix = ci_select.select_matrix(str(tmp_path), runner=_fixed_runner("Makefile\n"))

    assert matrix == FULL_MATRIX


def test_matrix_full_flag_returns_full_matrix(tmp_path):
    _write_repo(tmp_path)

    matrix = ci_select.select_matrix(
        str(tmp_path), force_full=True, runner=_fixed_runner("Makefile\n")
    )

    assert matrix == FULL_MATRIX


def test_main_matrix_output_is_json(tmp_path, capsys):
    _write_repo(tmp_path)

    code = ci_select.main(["--full", "--mode", "matrix", "--repo-root", str(tmp_path)])

    assert code == 0
    assert json.loads(capsys.readouterr().out) == FULL_MATRIX


def test_malformed_modules_entry_falls_back_to_full_matrix(tmp_path):
    _write_repo(tmp_path, modules=[])

    matrix = ci_select.select_matrix(
        str(tmp_path), runner=_fixed_runner("mcp/mcp.py\n")
    )

    assert matrix == FULL_MATRIX


def test_malformed_module_entry_falls_back_to_full_matrix(tmp_path):
    _write_repo(tmp_path, modules={"mcp": "not-a-dict"})

    matrix = ci_select.select_matrix(
        str(tmp_path), runner=_fixed_runner("mcp/mcp.py\n")
    )

    assert matrix == FULL_MATRIX
