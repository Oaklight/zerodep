"""Tests for CLI enhancements: --json, --exit-code, update --all, config."""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

import zerodep as zcli

CLI = str(Path(__file__).parent / "zerodep.py")


def run_cli(
    *args: str,
    cwd: str | Path | None = None,
    env: dict[str, str] | None = None,
) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, CLI, "--local", *args],
        capture_output=True,
        text=True,
        cwd=cwd,
        env={**os.environ, **(env or {})},
    )


# ── _read_config ──


def test_read_config_from_pyproject(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    pyproject = tmp_path / "pyproject.toml"
    pyproject.write_text('[tool.zerodep]\nvendor-dir = "_vendor"\n', encoding="utf-8")
    r = run_cli("outdated", "--json", cwd=tmp_path)
    assert r.returncode == 0
    data = json.loads(r.stdout)
    assert "modules" in data
    assert "outdated_count" in data


def test_read_config_no_pyproject(tmp_path: Path):
    r = run_cli("outdated", "--json", cwd=tmp_path)
    assert r.returncode == 0
    data = json.loads(r.stdout)
    assert data["modules"] == []


def test_read_config_malformed_toml(tmp_path: Path):
    pyproject = tmp_path / "pyproject.toml"
    pyproject.write_text("this is not valid toml {{{\n", encoding="utf-8")
    r = run_cli("outdated", "--json", cwd=tmp_path)
    assert r.returncode == 0
    data = json.loads(r.stdout)
    assert data["modules"] == []


def test_read_config_no_zerodep_section(tmp_path: Path):
    pyproject = tmp_path / "pyproject.toml"
    pyproject.write_text('[tool.ruff]\ntarget-version = "py310"\n', encoding="utf-8")
    r = run_cli("outdated", "--json", cwd=tmp_path)
    assert r.returncode == 0
    data = json.loads(r.stdout)
    assert data["modules"] == []


# ── outdated --json ──


def test_outdated_json_structure(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    r = run_cli("outdated", "--json", "-d", str(vendor))
    assert r.returncode == 0
    data = json.loads(r.stdout)
    assert isinstance(data["modules"], list)
    assert isinstance(data["outdated_count"], int)


def test_outdated_json_module_fields(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    # Copy a real vendored file to test with
    src = Path(__file__).parent / "yaml" / "yaml.py"
    if src.exists():
        (vendor / "yaml.py").write_text(
            src.read_text(encoding="utf-8"), encoding="utf-8"
        )
        r = run_cli("outdated", "--json", "-d", str(vendor))
        data = json.loads(r.stdout)
        if data["modules"]:
            mod = data["modules"][0]
            assert "name" in mod
            assert "local_version" in mod
            assert "latest_version" in mod
            assert "status" in mod


# ── outdated --exit-code ──


def test_exit_code_zero_when_up_to_date(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    src = Path(__file__).parent / "yaml" / "yaml.py"
    if src.exists():
        (vendor / "yaml.py").write_text(
            src.read_text(encoding="utf-8"), encoding="utf-8"
        )
        r = run_cli("outdated", "--exit-code", "-d", str(vendor))
        assert r.returncode == 0


def test_exit_code_one_when_outdated(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    # Write a fake yaml.py with old version and different content
    (vendor / "yaml.py").write_text(
        '# /// zerodep\n# version = "0.0.1"\n# deps = []\n# ///\npass\n',
        encoding="utf-8",
    )
    r = run_cli("outdated", "--exit-code", "-d", str(vendor))
    assert r.returncode == 1


# ── update --all ──


def test_update_all_nothing_outdated(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    src = Path(__file__).parent / "yaml" / "yaml.py"
    if src.exists():
        (vendor / "yaml.py").write_text(
            src.read_text(encoding="utf-8"), encoding="utf-8"
        )
        r = run_cli("update", "--all", "-d", str(vendor))
        assert r.returncode == 0
        assert "up-to-date" in r.stdout.lower()


def test_update_no_args_errors():
    r = run_cli("update")
    assert r.returncode == 1
    assert "--all" in r.stderr


def test_update_all_with_modules_errors():
    r = run_cli("update", "--all", "yaml")
    assert r.returncode == 1
    assert "cannot use --all" in r.stderr


# ── lock file + status ──


def _install(vendor: Path, *modules: str) -> None:
    vendor.mkdir(exist_ok=True)
    r = run_cli("add", *modules, "-d", str(vendor), "-y")
    assert r.returncode == 0, r.stderr


def _install_bundle(vendor: Path, *modules: str) -> None:
    vendor.mkdir(exist_ok=True)
    r = run_cli("add", *modules, "--bundle", "-d", str(vendor), "-y")
    assert r.returncode == 0, r.stderr


def _run_python(cwd: Path, code: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-c", code],
        capture_output=True,
        text=True,
        cwd=cwd,
    )


def _read_lock(vendor: Path) -> dict:
    return json.loads((vendor / "zerodep.lock.json").read_text(encoding="utf-8"))


def _write_lock(vendor: Path, data: dict) -> None:
    (vendor / "zerodep.lock.json").write_text(
        json.dumps(data, indent=2, sort_keys=True), encoding="utf-8"
    )


FAKE_OLD_YAML = '# /// zerodep\n# version = "0.0.1"\n# deps = []\n# ///\npass\n'


def test_add_writes_lock_and_marks_dependencies(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install(vendor, "sse")
    lock = _read_lock(vendor)
    assert lock["lock_version"] == 1
    assert lock["source"]["ref"] == "master"
    assert lock["modules"]["sse"]["requested"] is True
    assert lock["modules"]["httpclient"]["requested"] is False
    recorded = lock["modules"]["sse"]["files"]["sse.py"]
    assert len(recorded) == 64


def test_add_no_lock_skips_lock_file(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    r = run_cli("add", "yaml", "-d", str(vendor), "-y", "--no-lock")
    assert r.returncode == 0, r.stderr
    assert not (vendor / "zerodep.lock.json").exists()


# ── bundled add ──


def test_add_bundle_writes_one_file_and_records_components(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install_bundle(vendor, "sse")

    assert (vendor / "sse.py").exists()
    assert not (vendor / "httpclient.py").exists()

    lock = _read_lock(vendor)
    entry = lock["modules"]["sse"]
    assert set(entry["bundle"]["modules"]) == {"sse", "httpclient"}
    assert set(entry["files"]) == {"sse.py"}

    r = _run_python(
        vendor,
        "import sys, sse; "
        "assert sse.SSEClient; "
        "assert 'httpclient' not in sys.modules; "
        "assert '_zd_sse__httpclient' in sys.modules; "
        "print('ok')",
    )
    assert r.returncode == 0, r.stderr
    assert r.stdout.strip() == "ok"


def test_add_bundle_rejects_no_deps(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    r = run_cli("add", "sse", "--bundle", "--no-deps", "-d", str(vendor), "-y")
    assert r.returncode == 1
    assert "--bundle cannot be combined with --no-deps" in r.stderr


def test_bundle_update_check_detects_dependency_change_and_rebuilds(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install_bundle(vendor, "sse")

    lock = _read_lock(vendor)
    lock["modules"]["sse"]["bundle"]["modules"]["httpclient"]["upstream_hash"] = (
        "0" * 64
    )
    _write_lock(vendor, lock)

    r = run_cli("update", "--check", "sse", "-d", str(vendor))
    assert r.returncode == 1
    assert "sse: outdated" in r.stdout
    assert "httpclient: missing" not in r.stdout

    r = run_cli("update", "sse", "-d", str(vendor))
    assert r.returncode == 0, r.stderr

    r = run_cli("update", "--check", "sse", "-d", str(vendor))
    assert r.returncode == 0, r.stdout

    manifest = json.loads((Path(__file__).parent / "manifest.json").read_text())
    upstream = manifest["modules"]["httpclient"]["content_hash"]
    lock = _read_lock(vendor)
    recorded = lock["modules"]["sse"]["bundle"]["modules"]["httpclient"]
    assert recorded["upstream_hash"] == upstream
    assert not (vendor / "httpclient.py").exists()


def test_bundle_update_restores_a_missing_file(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install_bundle(vendor, "sse")
    (vendor / "sse.py").unlink()

    r = run_cli("update", "--check", "sse", "-d", str(vendor))
    assert r.returncode == 1
    assert "missing" in r.stdout

    r = run_cli("update", "sse", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    assert (vendor / "sse.py").exists()


def test_two_bundles_embed_separate_copies_of_a_shared_dependency(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install_bundle(vendor, "acp", "a2a")

    lock = _read_lock(vendor)
    assert "jsonrpc" in lock["modules"]["acp"]["bundle"]["modules"]
    assert "jsonrpc" in lock["modules"]["a2a"]["bundle"]["modules"]
    assert not (vendor / "jsonrpc.py").exists()

    r = _run_python(
        vendor,
        "import acp, a2a; "
        "assert acp.JSONRPCError is not a2a.JSONRPCError; "
        "print(acp.JSONRPCError.__module__, a2a.JSONRPCError.__module__)",
    )
    assert r.returncode == 0, r.stderr
    assert r.stdout.split() == ["_zd_acp__jsonrpc", "_zd_a2a__jsonrpc"]


# ── --trim operation reachable slice ──


def test_add_trim_without_bundle_slices_only_requested_module(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    r = run_cli("add", "sse", "--trim", "encode_event", "-d", str(vendor), "-y")
    assert r.returncode == 0, r.stderr

    source = (vendor / "sse.py").read_text(encoding="utf-8")
    assert "def encode_event(" in source
    assert "class SSEClient" not in source
    assert (vendor / "httpclient.py").exists()

    lock = _read_lock(vendor)
    entry = lock["modules"]["sse"]
    assert entry["trim"]["operations"] == ["encode_event"]
    assert "bundle" not in entry
    assert "trim" not in lock["modules"]["httpclient"]

    r = _run_python(
        vendor,
        "import sse; "
        "assert sse.encode_event('hello').startswith('data: hello'); "
        "assert not hasattr(sse, 'SSEClient'); "
        "print('ok')",
    )
    assert r.returncode == 0, r.stderr
    assert r.stdout.strip() == "ok"


def test_add_bundle_trim_drops_unreachable_dependency(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    r = run_cli(
        "add",
        "sse",
        "--bundle",
        "--trim",
        "encode_event",
        "-d",
        str(vendor),
        "-y",
    )
    assert r.returncode == 0, r.stderr
    assert (vendor / "sse.py").exists()
    assert not (vendor / "httpclient.py").exists()

    lock = _read_lock(vendor)
    bundle = lock["modules"]["sse"]["bundle"]
    assert set(bundle["modules"]) == {"sse"}
    assert bundle["slice"]["operations"] == ["encode_event"]
    assert bundle["modules"]["sse"]["trimmed"] is True

    r = _run_python(
        vendor,
        "import sse; "
        "assert sse.encode_event('hello').startswith('data: hello'); "
        "assert not hasattr(sse, 'SSEClient'); "
        "print('ok')",
    )
    assert r.returncode == 0, r.stderr
    assert r.stdout.strip() == "ok"


def test_add_bundle_trim_slices_embedded_dependency(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    r = run_cli(
        "add",
        "sse",
        "--bundle",
        "--trim",
        "SSEClient",
        "-d",
        str(vendor),
        "-y",
    )
    assert r.returncode == 0, r.stderr

    lock = _read_lock(vendor)
    bundle = lock["modules"]["sse"]["bundle"]
    assert set(bundle["modules"]) == {"sse", "httpclient"}
    assert bundle["slice"]["operations"] == ["SSEClient"]
    assert bundle["modules"]["httpclient"]["trimmed"] is True
    assert "get" in bundle["modules"]["httpclient"]["kept"]

    r = _run_python(
        vendor,
        "import sse; "
        "assert sse.SSEClient; "
        "assert not hasattr(sse, 'EventSource'); "
        "print('ok')",
    )
    assert r.returncode == 0, r.stderr
    assert r.stdout.strip() == "ok"


def test_add_trim_accepts_multiple_symbols(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    r = run_cli(
        "add",
        "sse",
        "--trim",
        "encode_event,EventSource",
        "-d",
        str(vendor),
        "-y",
    )
    assert r.returncode == 0, r.stderr
    source = (vendor / "sse.py").read_text(encoding="utf-8")
    assert "def encode_event(" in source
    assert "class EventSource" in source
    assert "class AsyncEventSource" not in source
    lock = _read_lock(vendor)
    assert lock["modules"]["sse"]["trim"]["operations"] == [
        "EventSource",
        "encode_event",
    ]


def test_add_trim_unknown_symbol_fails_without_writing(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    r = run_cli("add", "sse", "--trim", "NoSuchSymbol", "-d", str(vendor), "-y")
    assert r.returncode == 1
    assert "unknown symbol" in r.stderr
    assert "NoSuchSymbol" in r.stderr
    assert not (vendor / "sse.py").exists()


def test_update_preserves_trim_slice(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    r = run_cli("add", "sse", "--trim", "encode_event", "-d", str(vendor), "-y")
    assert r.returncode == 0, r.stderr
    (vendor / "sse.py").unlink()

    r = run_cli("update", "sse", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    source = (vendor / "sse.py").read_text(encoding="utf-8")
    assert "def encode_event(" in source
    assert "class SSEClient" not in source
    lock = _read_lock(vendor)
    assert lock["modules"]["sse"]["trim"]["operations"] == ["encode_event"]


def test_update_preserves_bundle_trim_slice(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    r = run_cli(
        "add",
        "sse",
        "--bundle",
        "--trim",
        "encode_event",
        "-d",
        str(vendor),
        "-y",
    )
    assert r.returncode == 0, r.stderr
    (vendor / "sse.py").unlink()

    r = run_cli("update", "sse", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    r = _run_python(
        vendor,
        "import sse; "
        "assert sse.encode_event('hello').startswith('data: hello'); "
        "assert not hasattr(sse, 'SSEClient'); "
        "print('ok')",
    )
    assert r.returncode == 0, r.stderr
    assert r.stdout.strip() == "ok"
    lock = _read_lock(vendor)
    bundle = lock["modules"]["sse"]["bundle"]
    assert bundle["slice"]["operations"] == ["encode_event"]
    assert set(bundle["modules"]) == {"sse"}


def test_add_warns_when_a_flat_copy_may_shadow_an_importable_module(tmp_path: Path):
    lib = tmp_path / "lib"
    lib.mkdir()
    (lib / "sse.py").write_text("", encoding="utf-8")
    shadow_env = {"PYTHONPATH": str(lib)}

    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    r = run_cli("add", "sse", "-d", str(vendor), "-y", env=shadow_env)
    assert r.returncode == 0, r.stderr
    assert "'sse.py' may shadow the importable module 'sse'" in r.stderr
    assert str(lib / "sse.py") in r.stderr
    assert "zerodep add sse --nested" in r.stderr
    assert "rename the copied file" in r.stderr
    assert (vendor / "sse.py").exists()

    nested = tmp_path / "_nested"
    nested.mkdir()
    r = run_cli("add", "sse", "-d", str(nested), "-y", "--nested", env=shadow_env)
    assert r.returncode == 0, r.stderr
    assert "may shadow" not in r.stderr
    assert (nested / "sse" / "sse.py").exists()


def test_add_tracked_flat_module_suggests_remove_then_nested(tmp_path: Path):
    lib = tmp_path / "lib"
    lib.mkdir()
    (lib / "sse.py").write_text("", encoding="utf-8")
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    r = run_cli("add", "sse", "-d", str(vendor), "-y")
    assert r.returncode == 0, r.stderr

    # The lock keeps the flat layout, so --nested alone cannot fix it.
    r = run_cli("add", "sse", "-d", str(vendor), "-y", env={"PYTHONPATH": str(lib)})
    assert r.returncode == 0, r.stderr
    assert "Reinstall the set nested" in r.stderr
    assert "zerodep remove sse" in r.stderr
    assert "zerodep add sse --nested -d" in r.stderr


def test_add_warns_for_a_dependency_that_may_shadow(tmp_path: Path):
    lib = tmp_path / "lib"
    lib.mkdir()
    (lib / "httpclient.py").write_text("", encoding="utf-8")
    vendor = tmp_path / "_vendor"
    vendor.mkdir()

    r = run_cli("add", "sse", "-d", str(vendor), "-y", env={"PYTHONPATH": str(lib)})
    assert r.returncode == 0, r.stderr
    assert "'httpclient.py' may shadow the importable module 'httpclient'" in r.stderr
    # The dependency is not tracked yet, so adding the requested module
    # nested is the actionable remedy.
    assert "zerodep add sse --nested" in r.stderr


def test_the_suggested_remedy_clears_the_warning(tmp_path: Path):
    """Apply the printed remove/add sequence and check the warning is gone."""
    lib = tmp_path / "lib"
    lib.mkdir()
    (lib / "sse.py").write_text("", encoding="utf-8")
    (lib / "httpclient.py").write_text("", encoding="utf-8")
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    shadow_env = {"PYTHONPATH": str(lib)}

    r = run_cli("add", "sse", "-d", str(vendor), "-y")
    assert r.returncode == 0, r.stderr
    r = run_cli("add", "sse", "-d", str(vendor), "-y", env=shadow_env)
    assert r.returncode == 0, r.stderr
    assert "Reinstall the set nested" in r.stderr
    assert "zerodep remove httpclient sse" in r.stderr
    assert "zerodep add sse --nested" in r.stderr
    assert "add --force to the remove command" in r.stderr
    # The remedy is advice, not a second warning line.
    assert "warning: Reinstall" not in r.stderr

    r = run_cli("remove", "sse", "httpclient", "-d", str(vendor), "-y")
    assert r.returncode == 0, r.stderr
    r = run_cli("add", "sse", "-d", str(vendor), "-y", "--nested", env=shadow_env)
    assert r.returncode == 0, r.stderr
    assert "may shadow" not in r.stderr
    assert (vendor / "sse" / "sse.py").exists()
    assert (vendor / "httpclient" / "httpclient.py").exists()


def test_add_dry_run_warns_and_writes_nothing(tmp_path: Path):
    lib = tmp_path / "lib"
    lib.mkdir()
    (lib / "sse.py").write_text("", encoding="utf-8")
    vendor = tmp_path / "_vendor"
    vendor.mkdir()

    r = run_cli(
        "add", "sse", "-d", str(vendor), "--dry-run", env={"PYTHONPATH": str(lib)}
    )
    assert r.returncode == 0, r.stderr
    assert "'sse.py' may shadow the importable module 'sse'" in r.stderr
    assert not (vendor / "sse.py").exists()


def test_shadow_warning_skips_the_file_being_written(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
):
    import zerodep

    dest = tmp_path / "sse.py"
    dest.write_text("", encoding="utf-8")

    class _Spec:
        origin = str(dest)

    monkeypatch.setattr(zerodep.importlib.util, "find_spec", lambda name: _Spec())
    zerodep._warn_flat_shadows([("sse", "sse/sse.py", dest)], tmp_path)
    assert capsys.readouterr().err == ""


def test_shadow_warning_skips_an_unimportable_stem(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
):
    import zerodep

    dest = tmp_path / "sse.py"
    monkeypatch.setattr(zerodep.importlib.util, "find_spec", lambda name: None)
    zerodep._warn_flat_shadows([("sse", "sse/sse.py", dest)], tmp_path)
    assert capsys.readouterr().err == ""


def test_shadow_warning_ignores_the_checkout_as_a_namespace_package(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
):
    import zerodep

    dest = tmp_path / "sse.py"

    class _Spec:
        origin = None

    def spec_for(name):
        spec = _Spec()
        # ``python zerodep.py`` makes the checkout's module directories
        # namespace-package portions; they are not installed modules.
        spec.submodule_search_locations = [str(Path(zerodep.__file__).parent / name)]
        return spec

    # Do not depend on the ambient tree being a catalog: a wheel install
    # would not set the flag and this test would fail there.
    monkeypatch.setattr(zerodep, "_is_catalog_root", lambda path: True)
    monkeypatch.setattr(zerodep.importlib.util, "find_spec", spec_for)
    zerodep._warn_flat_shadows([("sse", "sse/sse.py", dest)], tmp_path)
    assert capsys.readouterr().err == ""


def test_shadow_warning_includes_a_flat_dependency_in_the_remove_list(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
):
    import zerodep

    dest = tmp_path / "httpclient.py"
    lib = tmp_path / "lib"
    lib.mkdir()
    (lib / "httpclient.py").write_text("", encoding="utf-8")

    class _Spec:
        origin = str(lib / "httpclient.py")

    monkeypatch.setattr(zerodep.importlib.util, "find_spec", lambda name: _Spec())
    lock = {"modules": {"httpclient": {"files": {"httpclient.py": "0" * 64}}}}
    # sse was requested; httpclient came in as its dependency.
    zerodep._warn_flat_shadows(
        [("httpclient", "httpclient/httpclient.py", dest)],
        tmp_path,
        lock,
        {"sse"},
    )
    err = capsys.readouterr().err
    # The dependency is tracked flat, so it joins the remove list; the add
    # names the requested module, which is what the user asked for.
    assert "Reinstall the set nested" in err
    assert "zerodep remove httpclient" in err
    assert "zerodep add sse --nested" in err


def test_shadow_warning_reinstalls_the_requested_set_when_it_is_flat(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
):
    import zerodep

    dest = tmp_path / "httpclient.py"
    lib = tmp_path / "lib"
    lib.mkdir()
    (lib / "httpclient.py").write_text("", encoding="utf-8")

    class _Spec:
        origin = str(lib / "httpclient.py")

    monkeypatch.setattr(zerodep.importlib.util, "find_spec", lambda name: _Spec())
    lock = {
        "modules": {
            "httpclient": {"files": {"httpclient.py": "0" * 64}},
            "sse": {"files": {"sse.py": "0" * 64}},
        }
    }
    zerodep._warn_flat_shadows(
        [("httpclient", "httpclient/httpclient.py", dest)],
        tmp_path,
        lock,
        {"sse"},
    )
    err = capsys.readouterr().err
    assert "Reinstall the set nested" in err
    assert "zerodep remove httpclient sse" in err
    assert "zerodep add sse --nested" in err


def test_shadow_warning_leaves_a_nested_requested_module_out_of_remove(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
):
    import zerodep

    dest = tmp_path / "httpclient.py"
    lib = tmp_path / "lib"
    lib.mkdir()
    (lib / "httpclient.py").write_text("", encoding="utf-8")

    class _Spec:
        origin = str(lib / "httpclient.py")

    monkeypatch.setattr(zerodep.importlib.util, "find_spec", lambda name: _Spec())
    lock = {
        "modules": {
            "httpclient": {"files": {"httpclient.py": "0" * 64}},
            # config is already nested and does not need to move.
            "config": {"files": {"config/config.py": "0" * 64}},
        }
    }
    zerodep._warn_flat_shadows(
        [("httpclient", "httpclient/httpclient.py", dest)],
        tmp_path,
        lock,
        {"config"},
    )
    err = capsys.readouterr().err
    assert "zerodep remove httpclient -d" in err
    assert "zerodep remove httpclient config" not in err
    assert "zerodep add config --nested" in err


def test_shadow_warning_reports_a_namespace_package_outside_the_checkout(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
):
    import zerodep

    dest = tmp_path / "sse.py"
    lib = tmp_path / "lib"
    lib.mkdir()
    portion = lib / "sse"
    portion.mkdir()

    class _Spec:
        origin = None
        submodule_search_locations = [str(portion)]

    monkeypatch.setattr(zerodep.importlib.util, "find_spec", lambda name: _Spec())
    zerodep._warn_flat_shadows([("sse", "sse/sse.py", dest)], tmp_path)
    err = capsys.readouterr().err
    assert "may shadow the importable module 'sse'" in err
    assert str(portion) in err


def test_status_json_reports_tracked_state(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install(vendor, "yaml")
    r = run_cli("status", "--json", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    data = json.loads(r.stdout)
    assert data["lock"] is True
    row = data["modules"][0]
    assert row["name"] == "yaml"
    assert row["state"] == "up-to-date"
    assert row["tracked"] is True


def test_status_without_lock_reports_unverified(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    (vendor / "yaml.py").write_text(
        (Path(__file__).parent / "yaml" / "yaml.py").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    r = run_cli("status", "--json", "-d", str(vendor))
    data = json.loads(r.stdout)
    assert data["lock"] is False
    assert data["modules"][0]["state"] == "up-to-date"
    with (vendor / "yaml.py").open("a", encoding="utf-8") as fh:
        fh.write("# local patch\n")
    r = run_cli("status", "--json", "--exit-code", "-d", str(vendor))
    assert r.returncode == 1
    data = json.loads(r.stdout)
    # No baseline: an edited file is indistinguishable from an old one.
    assert data["modules"][0]["state"] == "unverified"


def test_add_refuses_to_clobber_tracked_edit(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install(vendor, "yaml")
    with (vendor / "yaml.py").open("a", encoding="utf-8") as fh:
        fh.write("# local patch\n")
    r = run_cli("add", "yaml", "-d", str(vendor), "-y")
    assert r.returncode == 1
    assert "differ from upstream" in r.stderr
    assert "# local patch" in (vendor / "yaml.py").read_text(encoding="utf-8")
    r = run_cli("add", "yaml", "-d", str(vendor), "-y", "--force")
    assert r.returncode == 0, r.stderr
    assert "# local patch" not in (vendor / "yaml.py").read_text(encoding="utf-8")


def test_add_refuses_to_clobber_untracked_edit(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    (vendor / "yaml.py").write_text(
        (Path(__file__).parent / "yaml" / "yaml.py").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    with (vendor / "yaml.py").open("a", encoding="utf-8") as fh:
        fh.write("# local patch\n")
    r = run_cli("add", "yaml", "-d", str(vendor), "-y")
    assert r.returncode == 1
    assert "differ from upstream" in r.stderr


def test_add_refuses_older_untracked_edit(tmp_path: Path):
    # Without a baseline an old file and an old+edited file look the same, so
    # the older version must not be used as permission to overwrite.
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    (vendor / "yaml.py").write_text(FAKE_OLD_YAML + "# local patch\n", encoding="utf-8")
    r = run_cli("add", "yaml", "-d", str(vendor), "-y")
    assert r.returncode == 1
    assert "differ from upstream" in r.stderr
    assert "# local patch" in (vendor / "yaml.py").read_text(encoding="utf-8")


def test_update_skips_locally_modified_and_exits_one(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install(vendor, "yaml")
    with (vendor / "yaml.py").open("a", encoding="utf-8") as fh:
        fh.write("# local patch\n")

    r = run_cli("update", "--all", "-d", str(vendor))
    assert r.returncode == 1
    assert "skipped (locally-modified)" in r.stderr
    assert "# local patch" in (vendor / "yaml.py").read_text(encoding="utf-8")


def test_update_force_overwrites_local_edit(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install(vendor, "yaml")
    with (vendor / "yaml.py").open("a", encoding="utf-8") as fh:
        fh.write("# local patch\n")
    lock = _read_lock(vendor)
    lock["modules"]["yaml"]["upstream_hash"] = "0" * 64
    lock["modules"]["yaml"]["version"] = "0.0.1"
    _write_lock(vendor, lock)

    r = run_cli("update", "--all", "--force", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    assert "# local patch" not in (vendor / "yaml.py").read_text(encoding="utf-8")
    r = run_cli("status", "--json", "-d", str(vendor))
    assert json.loads(r.stdout)["modules"][0]["state"] == "up-to-date"


def test_update_does_not_downgrade_newer_install(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install(vendor, "yaml")
    lock = _read_lock(vendor)
    latest = lock["modules"]["yaml"]["version"]
    lock["modules"]["yaml"]["version"] = "99.0.0"
    lock["modules"]["yaml"]["upstream_hash"] = "0" * 64
    _write_lock(vendor, lock)
    before = (vendor / "yaml.py").read_text(encoding="utf-8")

    r = run_cli("status", "--json", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    row = json.loads(r.stdout)["modules"][0]
    assert row["installed_version"] == "99.0.0"
    assert row["latest_version"] == latest
    assert row["state"] == "newer-than-upstream"
    assert f"locked 99.0.0 is newer than upstream {latest} at master" in r.stderr

    r = run_cli("outdated", "--json", "--exit-code", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    data = json.loads(r.stdout)
    assert data["outdated_count"] == 0
    assert data["modules"][0]["status"] == "newer-than-upstream"
    assert f"locked 99.0.0 is newer than upstream {latest} at master" in r.stderr

    r = run_cli("update", "--all", "-d", str(vendor))
    assert r.returncode == 1
    assert "skipped (newer-than-upstream)" in r.stderr
    assert f"locked 99.0.0 vs upstream {latest} at master" in r.stderr
    assert "downgrade" in r.stderr
    assert (vendor / "yaml.py").read_text(encoding="utf-8") == before

    r = run_cli("update", "--all", "--force", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    assert _read_lock(vendor)["modules"]["yaml"]["version"] == latest
    assert _status_rows(vendor)["yaml"]["state"] == "up-to-date"


def test_newer_version_with_identical_content_stays_up_to_date(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install(vendor, "yaml")
    lock = _read_lock(vendor)
    lock["modules"]["yaml"]["version"] = "99.0.0"
    _write_lock(vendor, lock)

    assert _status_rows(vendor)["yaml"]["state"] == "up-to-date"


def test_same_version_hash_diff_is_still_outdated(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install(vendor, "yaml")
    lock = _read_lock(vendor)
    version = lock["modules"]["yaml"]["version"]
    lock["modules"]["yaml"]["upstream_hash"] = "0" * 64
    _write_lock(vendor, lock)

    r = run_cli("status", "--json", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    row = json.loads(r.stdout)["modules"][0]
    assert row["installed_version"] == version
    assert row["latest_version"] == version
    assert row["state"] == "outdated"
    assert (
        f"version {version} matches upstream at master, but content differs" in r.stderr
    )

    r = run_cli("update", "--all", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    assert (
        f"version {version} matches upstream at master, but content differs; updating"
        in r.stderr
    )
    assert _status_rows(vendor)["yaml"]["state"] == "up-to-date"


def test_missing_newer_lock_is_reinstalled(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install(vendor, "yaml")
    lock = _read_lock(vendor)
    lock["modules"]["yaml"]["version"] = "99.0.0"
    lock["modules"]["yaml"]["upstream_hash"] = "0" * 64
    _write_lock(vendor, lock)
    (vendor / "yaml.py").unlink()

    assert _status_rows(vendor)["yaml"]["state"] == "missing"

    r = run_cli("update", "--all", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    assert (vendor / "yaml.py").exists()
    assert _status_rows(vendor)["yaml"]["state"] == "up-to-date"


def test_version_ordering_handles_semver_forms():
    zerodep = _import_cli()
    assert zerodep._is_newer_version("v0.3.1", "0.3.0")
    assert zerodep._is_newer_version("0.3.1-rc1", "0.3.0")
    assert not zerodep._is_newer_version("0.3.0", "0.3.1-rc1")
    assert zerodep._is_newer_version("1.0.0", "1.0.0-rc1")
    assert not zerodep._is_newer_version("1.0.0+meta", "1.0.0")
    assert zerodep._is_newer_version("0.10.0", "0.9.0")
    assert not zerodep._is_newer_version("0.9.0", "0.10.0")
    assert zerodep._is_newer_version("0.3.1-rc.10", "0.3.1-rc.2")
    assert not zerodep._is_newer_version("0.3.1-rc.2", "0.3.1-rc.10")


def test_same_version_normalizes_padding_and_absence():
    zerodep = _import_cli()
    assert zerodep._is_same_version("1.0.0", "1.0")
    assert zerodep._is_same_version("v1.2.3+build", "1.2.3")
    assert not zerodep._is_same_version(None, None)
    assert not zerodep._is_same_version("", "")


def test_unparseable_version_is_not_auto_replaced(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install(vendor, "yaml")
    lock = _read_lock(vendor)
    lock["modules"]["yaml"]["version"] = "not-a-version"
    lock["modules"]["yaml"]["upstream_hash"] = "0" * 64
    _write_lock(vendor, lock)
    before = (vendor / "yaml.py").read_text(encoding="utf-8")

    r = run_cli("status", "--json", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    assert json.loads(r.stdout)["modules"][0]["state"] == "version-uncomparable"
    assert "cannot compare locked not-a-version" in r.stderr

    r = run_cli("update", "--all", "-d", str(vendor))
    assert r.returncode == 1
    assert "skipped (version-uncomparable)" in r.stderr
    assert (vendor / "yaml.py").read_text(encoding="utf-8") == before

    r = run_cli("update", "--all", "--force", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    assert _status_rows(vendor)["yaml"]["state"] == "up-to-date"


def test_is_newer_version_ignores_unparseable_versions():
    zerodep = _import_cli()
    assert zerodep._is_newer_version("0.3.1", "0.3.0")
    assert not zerodep._is_newer_version("0.3.0", "0.3.1")
    assert not zerodep._is_newer_version("0.3.0", "0.3.0")
    assert not zerodep._is_newer_version("?", "0.3.1")
    assert not zerodep._is_newer_version(None, "0.3.1")


def test_update_diff_writes_nothing(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    (vendor / "yaml.py").write_text(FAKE_OLD_YAML, encoding="utf-8")
    r = run_cli("update", "yaml", "--diff", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    assert "---" in r.stdout and "+++" in r.stdout
    assert (vendor / "yaml.py").read_text(encoding="utf-8") == FAKE_OLD_YAML
    assert not (vendor / "zerodep.lock.json").exists()


def test_update_check_flags_unverified_legacy_module(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    (vendor / "yaml.py").write_text(FAKE_OLD_YAML, encoding="utf-8")
    r = run_cli("update", "yaml", "--check", "-d", str(vendor))
    assert r.returncode == 1
    assert "skipped (unverified)" in r.stderr
    assert (vendor / "yaml.py").read_text(encoding="utf-8") == FAKE_OLD_YAML


def test_update_records_lock_for_untracked_module(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    (vendor / "yaml.py").write_text(FAKE_OLD_YAML, encoding="utf-8")
    r = run_cli("update", "yaml", "--force", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    lock = _read_lock(vendor)
    assert "yaml" in lock["modules"]
    assert lock["modules"]["yaml"]["requested"] is True
    r = run_cli("status", "--json", "-d", str(vendor))
    assert json.loads(r.stdout)["modules"][0]["state"] == "up-to-date"


# ── integrity + ref resolution (unit) ──


def _import_cli():
    import zerodep

    return zerodep


def test_integrity_check_rejects_tampered_payload():
    zerodep = _import_cli()
    mod = zerodep._load_manifest(local=True)["modules"]["yaml"]
    try:
        zerodep._verify_payload("yaml/yaml.py", "tampered", mod, "master")
    except SystemExit as exc:  # _die exits with status 1
        assert exc.code == 1
    else:  # pragma: no cover - explicit failure path
        raise AssertionError("tampered payload was accepted")


def test_integrity_check_accepts_matching_payload():
    zerodep = _import_cli()
    manifest = zerodep._load_manifest(local=True)
    mod = manifest["modules"]["yaml"]
    text = (Path(__file__).parent / "yaml" / "yaml.py").read_text(encoding="utf-8")
    zerodep._verify_payload("yaml/yaml.py", text, mod, "master")


def test_resolve_ref_prefers_explicit_and_local():
    zerodep = _import_cli()
    assert zerodep._resolve_ref("v1.2.3") == "v1.2.3"
    assert zerodep._resolve_ref(None, local=True) == zerodep.BRANCH


def test_resolve_ref_uses_and_caches_latest_release(tmp_path: Path, monkeypatch):
    zerodep = _import_cli()
    monkeypatch.setattr(zerodep, "CACHE_DIR", tmp_path)
    calls = []

    def fake_fetch(url: str, timeout: int = 15) -> bytes:
        calls.append(url)
        return b'{"tag_name": "v2099.1.2"}'

    monkeypatch.setattr(zerodep, "_fetch_url", fake_fetch)
    assert zerodep._resolve_ref(None) == "v2099.1.2"
    assert len(calls) == 1

    def boom(url: str, timeout: int = 15) -> bytes:  # pragma: no cover
        raise AssertionError("release lookup should be cached")

    monkeypatch.setattr(zerodep, "_fetch_url", boom)
    assert zerodep._resolve_ref(None) == "v2099.1.2"


def test_integrity_check_skips_secondary_files():
    # content_hash covers the primary file only; secondary files must not be
    # compared against it or every multi-file module would fail to install.
    zerodep = _import_cli()
    mod = {"primary_file": "foo/foo.py", "content_hash": "0" * 64}
    zerodep._verify_payload("foo/helper.py", "not the hash", mod, "master")


def test_ref_cache_dir_is_filesystem_safe():
    zerodep = _import_cli()
    for ref in ("..", ".", "../../etc", "v2026.10.23"):
        path = zerodep._ref_cache_dir(ref)
        assert path.parent == zerodep.CACHE_DIR / "refs"
        assert path.name not in {"", ".", ".."}


# ── lock bootstrap of legacy installs ──


def _copy_clean(vendor: Path, module: str) -> None:
    vendor.mkdir(exist_ok=True)
    (vendor / f"{module}.py").write_text(
        (Path(__file__).parent / module / f"{module}.py").read_text(encoding="utf-8"),
        encoding="utf-8",
    )


def _status_rows(vendor: Path) -> dict[str, dict]:
    r = run_cli("status", "--json", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    return {row["name"]: row for row in json.loads(r.stdout)["modules"]}


def test_bootstrap_adopts_clean_legacy_module(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _copy_clean(vendor, "yaml")
    r = run_cli("add", "sse", "-d", str(vendor), "-y")
    assert r.returncode == 0, r.stderr
    lock = _read_lock(vendor)
    assert "yaml" in lock["modules"]
    assert lock["modules"]["yaml"]["requested"] is True
    assert _status_rows(vendor)["yaml"]["state"] == "up-to-date"


def test_bootstrap_never_adopts_an_edited_file(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _copy_clean(vendor, "yaml")
    with (vendor / "yaml.py").open("a", encoding="utf-8") as fh:
        fh.write("# local patch\n")
    r = run_cli("add", "sse", "-d", str(vendor), "-y")
    assert r.returncode == 0, r.stderr
    lock = _read_lock(vendor)
    assert "yaml" not in lock["modules"]
    row = _status_rows(vendor)["yaml"]
    assert row["state"] == "unverified"
    assert row["tracked"] is False

    # --all must not silently overwrite a file it never adopted.
    r = run_cli("update", "--all", "-d", str(vendor))
    assert r.returncode == 1
    assert "skipped (unverified)" in r.stderr
    assert "# local patch" in (vendor / "yaml.py").read_text(encoding="utf-8")


def test_bootstrap_leaves_old_version_untracked(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    (vendor / "yaml.py").write_text(FAKE_OLD_YAML, encoding="utf-8")
    r = run_cli("add", "sse", "-d", str(vendor), "-y")
    assert r.returncode == 0, r.stderr
    assert "yaml" not in _read_lock(vendor)["modules"]
    assert _status_rows(vendor)["yaml"]["state"] == "unverified"

    # An older copy may also be an edited copy; require --force to replace it.
    r = run_cli("update", "--all", "-d", str(vendor))
    assert r.returncode == 1
    assert (vendor / "yaml.py").read_text(encoding="utf-8") == FAKE_OLD_YAML

    r = run_cli("update", "yaml", "--force", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    assert _status_rows(vendor)["yaml"]["state"] == "up-to-date"


# ── review follow-ups: dependency growth, local integrity, removals ──


def test_select_update_candidates_pulls_in_missing_dependencies():
    import argparse

    zerodep = _import_cli()
    manifest = {
        "modules": {
            "yaml": {
                "version": "1.0.0",
                "content_hash": "a" * 64,
                "deps": ["httpclient"],
                "files": ["yaml/yaml.py"],
            },
            "httpclient": {
                "version": "1.0.0",
                "content_hash": "b" * 64,
                "deps": [],
                "files": ["httpclient/httpclient.py"],
            },
        }
    }
    rows = {
        "yaml": {
            "name": "yaml",
            "state": "up-to-date",
            "installed_version": "1.0.0",
            "latest_version": "1.0.0",
            "missing_deps": ["httpclient"],
        }
    }
    lock = {"modules": {"yaml": {}}}
    args = argparse.Namespace(update_all=True, modules=[], no_deps=False, force=False)
    candidates, skipped, removed = zerodep._select_update_candidates(
        args, rows, lock, manifest
    )
    assert "httpclient" in candidates
    assert "yaml" not in candidates  # already up to date
    assert skipped == []
    assert removed == []


def test_status_exit_code_flags_missing_dependencies(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    r = run_cli("add", "sse", "--no-deps", "-d", str(vendor), "-y")
    assert r.returncode == 0, r.stderr
    r = run_cli("status", "--exit-code", "-d", str(vendor))
    assert r.returncode == 1
    assert "depends on httpclient" in r.stderr


def test_local_checkout_payload_is_verified(tmp_path: Path, monkeypatch):
    zerodep = _import_cli()
    mod = {"primary_file": "yaml/yaml.py", "content_hash": "0" * 64}
    try:
        zerodep._verify_payload("yaml/yaml.py", "tampered", mod, "master", local=True)
    except SystemExit as exc:
        assert exc.code == 1
    else:  # pragma: no cover - explicit failure path
        raise AssertionError("a tampered local checkout was accepted")


def test_update_reports_upstream_removed_module(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install(vendor, "yaml")
    lock = _read_lock(vendor)
    lock["modules"]["ghost"] = {
        "version": "0.1.0",
        "upstream_hash": None,
        "requested": True,
        "files": {"ghost.py": "0" * 64},
    }
    _write_lock(vendor, lock)
    (vendor / "ghost.py").write_text("# /// zerodep\n# ///\npass\n", encoding="utf-8")

    r = run_cli("status", "--json", "-d", str(vendor))
    rows = {row["name"]: row for row in json.loads(r.stdout)["modules"]}
    assert rows["ghost"]["state"] == "upstream-removed"

    r = run_cli("update", "--all", "-d", str(vendor))
    assert r.returncode == 1
    assert "no longer published upstream" in r.stderr

    r = run_cli("update", "--all", "--check", "-d", str(vendor))
    assert r.returncode == 1
    assert "ghost: upstream-removed" in r.stdout


def test_update_no_lock_leaves_lock_alone(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    (vendor / "yaml.py").write_text(FAKE_OLD_YAML, encoding="utf-8")
    r = run_cli("update", "yaml", "--force", "--no-lock", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    assert not (vendor / "zerodep.lock.json").exists()


def test_prepare_file_only_reads_checkout_with_local(monkeypatch):
    zerodep = _import_cli()
    mod = zerodep._load_manifest(local=True)["modules"]["yaml"]
    seen: list[str] = []

    def fake_fetch(path: str, *, offline: bool = False, ref: str | None = None):
        seen.append(ref or "")
        return (Path(__file__).parent / "yaml" / "yaml.py").read_bytes()

    monkeypatch.setattr(zerodep, "_fetch_with_fallback", fake_fetch)
    text = zerodep._prepare_file(
        "yaml/yaml.py", mod, offline=False, ref="vTEST", local=False
    )
    assert seen == ["vTEST"]  # --ref provenance is not faked from the checkout
    assert "zerodep add yaml" in text


def test_write_files_verifies_everything_before_writing(tmp_path: Path, monkeypatch):
    zerodep = _import_cli()
    manifest = zerodep._load_manifest(local=True)
    yaml_text = (Path(__file__).parent / "yaml" / "yaml.py").read_text(encoding="utf-8")

    def fake_fetch(path: str, *, offline: bool = False, ref: str | None = None):
        return (yaml_text if path == "yaml/yaml.py" else "tampered").encode()

    monkeypatch.setattr(zerodep, "_fetch_with_fallback", fake_fetch)
    plan = [
        ("yaml", "yaml/yaml.py", tmp_path / "yaml.py"),
        ("sse", "sse/sse.py", tmp_path / "sse.py"),
    ]
    with pytest.raises(SystemExit):
        zerodep._write_files(
            plan,
            manifest["modules"],
            tmp_path,
            offline=False,
            ref="vTEST",
            local=False,
        )
    # The valid first file must not be written when a later one is rejected.
    assert not (tmp_path / "yaml.py").exists()


# ── release-check ──


def _make_release_repo(tmp_path: Path) -> Path:
    """Build a minimal repo that ``release-check`` can inspect."""
    real_cli = Path(__file__).parent / "zerodep.py"
    shutil.copy2(real_cli, tmp_path / "zerodep.py")
    version = re.search(
        r'^__version__ = "([^"]+)"',
        real_cli.read_text(encoding="utf-8"),
        re.MULTILINE,
    ).group(1)
    (tmp_path / "pyproject.toml").write_text(
        f'[project]\nname = "zerodep"\nversion = "{version}"\n', encoding="utf-8"
    )
    module_dir = tmp_path / "demo"
    module_dir.mkdir()
    (module_dir / "demo.py").write_text(
        '# /// zerodep\n# version = "0.1.0"\n# deps = []\n# tier = "medium"\n'
        '# category = "text"\n# ///\n\nVALUE = 1\n',
        encoding="utf-8",
    )
    r = subprocess.run(
        [sys.executable, str(tmp_path / "zerodep.py"), "--local", "manifest"],
        capture_output=True,
        text=True,
        cwd=tmp_path,
    )
    assert r.returncode == 0, r.stderr
    return tmp_path


def _run_release_check(repo: Path, *extra: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(repo / "zerodep.py"), "release-check", *extra],
        capture_output=True,
        text=True,
        cwd=repo,
    )


def test_release_check_passes_on_a_consistent_tree(tmp_path: Path):
    repo = _make_release_repo(tmp_path)
    r = _run_release_check(repo, "--allow-dirty")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "release-check passed" in r.stdout
    assert "docs worktrees are not mounted" in r.stdout


def test_release_check_refuses_to_run_outside_a_checkout(tmp_path: Path):
    """An installed CLI must not treat site-packages as the catalog."""
    shutil.copy2(Path(__file__).parent / "zerodep.py", tmp_path / "zerodep.py")
    r = _run_release_check(tmp_path, "--allow-dirty")
    assert r.returncode == 1
    assert "release-check inspects the zerodep source tree" in r.stderr
    assert "python -m zerodep release-check" in r.stderr


# ── source-tree guard ──

CATALOG_COMMANDS = [
    ("manifest", ()),
    ("bump", ()),
    ("new", ("demonew",)),
    ("version-check", ()),
    ("dep-graph", ()),
    ("dep-check", ()),
    ("release-check", ("--allow-dirty",)),
]


def _run_copied_cli(
    install_dir: Path, *args: str, cwd: Path
) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(install_dir / "zerodep.py"), *args],
        capture_output=True,
        text=True,
        cwd=cwd,
    )


@pytest.mark.parametrize(("command", "extra"), CATALOG_COMMANDS)
def test_catalog_commands_refuse_to_scan_an_installed_package(
    tmp_path: Path, command: str, extra: tuple[str, ...]
):
    """Every tree-scanning command must stop, not report site-packages."""
    shutil.copy2(Path(__file__).parent / "zerodep.py", tmp_path / "zerodep.py")
    r = _run_copied_cli(tmp_path, command, *extra, cwd=tmp_path)
    assert r.returncode == 1, r.stdout + r.stderr
    assert f"{command} inspects the zerodep source tree" in r.stderr
    assert f"python -m zerodep {command}" in r.stderr


def test_pyproject_alone_does_not_make_a_catalog(tmp_path: Path):
    """A Python project is not this catalog just because it has a pyproject."""
    shutil.copy2(Path(__file__).parent / "zerodep.py", tmp_path / "zerodep.py")
    (tmp_path / "pyproject.toml").write_text(
        '[project]\nname = "other"\n', encoding="utf-8"
    )
    r = _run_copied_cli(tmp_path, "version-check", cwd=tmp_path)
    assert r.returncode == 1
    assert "version-check inspects the zerodep source tree" in r.stderr


def test_installed_cli_uses_the_catalog_under_the_cwd(tmp_path: Path):
    """The obvious command works: run the installed CLI inside a checkout."""
    (tmp_path / "catalog").mkdir()
    catalog = _make_release_repo(tmp_path / "catalog")
    install_dir = tmp_path / "site-packages"
    install_dir.mkdir()
    shutil.copy2(Path(__file__).parent / "zerodep.py", install_dir / "zerodep.py")
    # A subdirectory, so the manifest is found by walking up from the CWD.
    r = _run_copied_cli(install_dir, "version-check", cwd=catalog / "demo")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "demo" in r.stdout
    assert r.stderr == ""


# ── __version__ / frontmatter drift (version-check --dunder) ──


def _run_cli(repo: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(repo / "zerodep.py"), *args],
        capture_output=True,
        text=True,
        cwd=repo,
    )


def test_dunder_check_passes_on_a_consistent_tree(tmp_path: Path):
    repo = _make_release_repo(tmp_path)
    r = _run_cli(repo, "version-check", "--dunder")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "no __version__/frontmatter drift" in r.stdout


def test_dunder_check_catches_a_drifted_module(tmp_path: Path):
    repo = _make_release_repo(tmp_path)
    demo = repo / "demo" / "demo.py"
    demo.write_text(
        demo.read_text(encoding="utf-8") + '\n__version__ = "0.0.9"\n',
        encoding="utf-8",
    )
    r = _run_cli(repo, "version-check", "--dunder")
    assert r.returncode == 1, r.stdout + r.stderr
    assert "demo" in r.stdout
    assert "0.1.0" in r.stdout
    assert "0.0.9" in r.stdout


def test_dunder_check_catches_a_drifted_cli(tmp_path: Path):
    repo = _make_release_repo(tmp_path)
    cli = repo / "zerodep.py"
    text = cli.read_text(encoding="utf-8")
    patched = re.sub(
        r'^__version__ = "[^"]+"',
        '__version__ = "0.0.1"',
        text,
        count=1,
        flags=re.MULTILINE,
    )
    cli.write_text(patched, encoding="utf-8")
    r = _run_cli(repo, "version-check", "--dunder")
    assert r.returncode == 1, r.stdout + r.stderr
    assert "zerodep.py" in r.stdout
    assert "0.0.1" in r.stdout


def test_bump_syncs_the_dunder_version_too(tmp_path: Path):
    repo = _make_release_repo(tmp_path)
    demo = repo / "demo" / "demo.py"
    demo.write_text(
        demo.read_text(encoding="utf-8") + '\n__version__ = "0.1.0"\n',
        encoding="utf-8",
    )
    r = _run_cli(repo, "bump", "demo", "--patch")
    assert r.returncode == 0, r.stdout + r.stderr
    text = demo.read_text(encoding="utf-8")
    assert '# version = "0.1.1"' in text
    assert '__version__ = "0.1.1"' in text
    r = _run_cli(repo, "version-check", "--dunder")
    assert r.returncode == 0, r.stdout + r.stderr


def _write_old_style_catalog(root: Path, module: str = "demo") -> None:
    """A catalog as written before ``primary_file`` existed (v2026.10.23)."""
    (root / module).mkdir(parents=True)
    (root / module / f"{module}.py").write_text(
        '# /// zerodep\n# version = "0.1.0"\n# deps = []\n# tier = "medium"\n'
        '# category = "text"\n# ///\n\nVALUE = 1\n',
        encoding="utf-8",
    )
    (root / "manifest.json").write_text(
        json.dumps(
            {
                "version": "2026.10.23",
                "generated": "2026-10-23T00:00:00+00:00",
                "modules": {
                    module: {
                        "description": "",
                        "files": [f"{module}/{module}.py"],
                        "version": "0.1.0",
                        "deps": [],
                        "tier": "medium",
                        "category": "text",
                        "last_updated": None,
                        "content_hash": "0" * 64,
                    }
                },
            }
        ),
        encoding="utf-8",
    )


def test_catalog_without_primary_file_is_still_a_catalog(tmp_path: Path):
    """Catalogs written before primary_file existed must keep resolving."""
    tree = tmp_path / "oldtag"
    tree.mkdir()
    _write_old_style_catalog(tree)
    install_dir = tmp_path / "site-packages"
    install_dir.mkdir()
    shutil.copy2(Path(__file__).parent / "zerodep.py", install_dir / "zerodep.py")

    r = _run_copied_cli(install_dir, "version-check", cwd=tree)

    assert r.returncode == 0, r.stdout + r.stderr
    assert "demo" in r.stdout


def test_cli_bootstraps_its_checkout_when_run_from_outside(tmp_path: Path):
    """The CLI's own tree counts even before it has a manifest."""
    tree = tmp_path / "fresh"
    tree.mkdir()
    shutil.copy2(Path(__file__).parent / "zerodep.py", tree / "zerodep.py")
    (tree / "pyproject.toml").write_text(
        '[project]\nname = "zerodep"\n', encoding="utf-8"
    )
    (tree / "demo").mkdir()
    (tree / "demo" / "demo.py").write_text(
        '# /// zerodep\n# version = "0.1.0"\n# deps = []\n# tier = "medium"\n'
        '# category = "text"\n# ///\n\nVALUE = 1\n',
        encoding="utf-8",
    )
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()

    r = _run_copied_cli(tree, "manifest", cwd=elsewhere)

    assert r.returncode == 0, r.stdout + r.stderr
    data = json.loads((tree / "manifest.json").read_text(encoding="utf-8"))
    assert list(data["modules"]) == ["demo"]


def test_manifest_does_not_overwrite_a_foreign_manifest(tmp_path: Path):
    """manifest.json is not proof of a catalog: extensions ship one too."""
    install_dir = tmp_path / "site-packages"
    install_dir.mkdir()
    shutil.copy2(Path(__file__).parent / "zerodep.py", install_dir / "zerodep.py")
    project = tmp_path / "extension"
    (project / "packages").mkdir(parents=True)
    (project / "packages" / "util.py").write_text("X = 1\n", encoding="utf-8")
    foreign = '{"manifest_version": 3, "name": "ext"}\n'
    (project / "manifest.json").write_text(foreign, encoding="utf-8")

    r = _run_copied_cli(install_dir, "manifest", cwd=project)

    assert r.returncode == 1, r.stdout + r.stderr
    assert "manifest inspects the zerodep source tree" in r.stderr
    assert (project / "manifest.json").read_text(encoding="utf-8") == foreign


def test_manifest_ignores_a_catalog_whose_modules_are_not_on_disk(tmp_path: Path):
    """A stray ancestor manifest must not capture the tree below it."""
    (tmp_path / "catalog").mkdir()
    generated = _make_release_repo(tmp_path / "catalog")
    stray = tmp_path / "home"
    stray.mkdir()
    shutil.copy2(generated / "manifest.json", stray / "manifest.json")
    before = (stray / "manifest.json").read_text(encoding="utf-8")

    install_dir = tmp_path / "site-packages"
    install_dir.mkdir()
    shutil.copy2(Path(__file__).parent / "zerodep.py", install_dir / "zerodep.py")
    project = stray / "other-project"
    (project / "packages").mkdir(parents=True)
    (project / "packages" / "util.py").write_text("X = 1\n", encoding="utf-8")

    r = _run_copied_cli(install_dir, "manifest", cwd=project)

    assert r.returncode == 1, r.stdout + r.stderr
    assert "manifest inspects the zerodep source tree" in r.stderr
    assert (stray / "manifest.json").read_text(encoding="utf-8") == before


def test_manifest_bootstraps_a_checkout_without_a_manifest(tmp_path: Path):
    """The marker cannot gate the command that creates it."""
    tree = tmp_path / "fresh"
    (tree / "demo").mkdir(parents=True)
    shutil.copy2(Path(__file__).parent / "zerodep.py", tree / "zerodep.py")
    (tree / "pyproject.toml").write_text(
        '[project]\nname = "zerodep"\nversion = "2026.1.1"\n', encoding="utf-8"
    )
    (tree / "demo" / "demo.py").write_text(
        '# /// zerodep\n# version = "0.1.0"\n# deps = []\n# tier = "medium"\n'
        '# category = "text"\n# ///\n\nVALUE = 1\n',
        encoding="utf-8",
    )
    assert not (tree / "manifest.json").exists()

    r = subprocess.run(
        [sys.executable, str(tree / "zerodep.py"), "manifest"],
        capture_output=True,
        text=True,
        cwd=tree,
    )

    assert r.returncode == 0, r.stdout + r.stderr
    data = json.loads((tree / "manifest.json").read_text(encoding="utf-8"))
    assert list(data["modules"]) == ["demo"]


def test_manifest_refuses_to_write_an_empty_catalog(tmp_path: Path):
    """An empty regeneration would delete a real catalog's contents."""
    tree = tmp_path / "fresh"
    tree.mkdir()
    shutil.copy2(Path(__file__).parent / "zerodep.py", tree / "zerodep.py")
    (tree / "pyproject.toml").write_text(
        '[project]\nname = "zerodep"\n', encoding="utf-8"
    )

    r = subprocess.run(
        [sys.executable, str(tree / "zerodep.py"), "manifest"],
        capture_output=True,
        text=True,
        cwd=tree,
    )

    assert r.returncode == 1
    assert "refusing to write an empty manifest.json" in r.stderr
    assert not (tree / "manifest.json").exists()


def test_local_mode_says_so_when_the_cli_is_installed(tmp_path: Path):
    """--local must not send an installed CLI to generate a catalog elsewhere."""
    install_dir = tmp_path / "site-packages"
    install_dir.mkdir()
    shutil.copy2(Path(__file__).parent / "zerodep.py", install_dir / "zerodep.py")
    project = tmp_path / "project"
    project.mkdir()

    r = _run_copied_cli(
        install_dir, "--local", "add", "yaml", "-d", str(project), cwd=project
    )

    assert r.returncode == 1
    assert "--local reads the checkout this CLI belongs to" in r.stderr
    assert "zerodep manifest" not in r.stderr


def test_cli_from_another_catalog_warns_which_tree_it_uses(tmp_path: Path):
    """Writing commands must say so when two catalogs are in play."""
    (tmp_path / "cli_tree").mkdir()
    (tmp_path / "other").mkdir()
    cli_tree = _make_release_repo(tmp_path / "cli_tree")
    other = _make_release_repo(tmp_path / "other")
    r = _run_copied_cli(cli_tree, "version-check", cwd=other)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "using the catalog at" in r.stderr
    assert str(other) in r.stderr
    assert str(cli_tree) in r.stderr


def test_release_check_fails_on_a_stale_manifest(tmp_path: Path):
    repo = _make_release_repo(tmp_path)
    (repo / "demo" / "demo.py").write_text(
        (repo / "demo" / "demo.py").read_text(encoding="utf-8") + "\nVALUE = 2\n",
        encoding="utf-8",
    )
    r = _run_release_check(repo, "--allow-dirty")
    assert r.returncode == 1
    assert "manifest.json is stale" in r.stdout


def test_release_check_fails_on_a_version_mismatch(tmp_path: Path):
    repo = _make_release_repo(tmp_path)
    (repo / "pyproject.toml").write_text(
        '[project]\nname = "zerodep"\nversion = "2020.1.1"\n', encoding="utf-8"
    )
    r = _run_release_check(repo, "--allow-dirty")
    assert r.returncode == 1
    assert "pyproject.toml has 2020.1.1" in r.stdout


def test_release_check_fails_on_a_non_calver_version(tmp_path: Path):
    repo = _make_release_repo(tmp_path)
    cli = (repo / "zerodep.py").read_text(encoding="utf-8")
    (repo / "zerodep.py").write_text(
        re.sub(
            r'^__version__ = "[^"]+"',
            '__version__ = "0.1.0"',
            cli,
            count=1,
            flags=re.MULTILINE,
        ),
        encoding="utf-8",
    )
    (repo / "pyproject.toml").write_text(
        '[project]\nname = "zerodep"\nversion = "0.1.0"\n', encoding="utf-8"
    )
    r = _run_release_check(repo, "--allow-dirty")
    assert r.returncode == 1
    assert "is not CalVer" in r.stdout


def test_release_check_ignores_timestamp_drift(tmp_path: Path):
    repo = _make_release_repo(tmp_path)
    manifest = json.loads((repo / "manifest.json").read_text(encoding="utf-8"))
    for entry in manifest["modules"].values():
        entry["last_updated"] = "2000-01-01T00:00:00+00:00"
    manifest["generated"] = "2000-01-01T00:00:00+00:00"
    (repo / "manifest.json").write_text(
        json.dumps(manifest, indent=2), encoding="utf-8"
    )
    r = _run_release_check(repo, "--allow-dirty")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "manifest.json matches the source tree" in r.stdout


def test_release_check_accepts_a_calver_release_version(tmp_path: Path):
    repo = _make_release_repo(tmp_path)
    r = _run_release_check(repo, "--allow-dirty", "--version", "2030.1.2")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "v2030.1.2 is free to tag" in r.stdout


def test_release_check_rejects_a_non_calver_release_version(tmp_path: Path):
    repo = _make_release_repo(tmp_path)
    r = _run_release_check(repo, "--allow-dirty", "--version", "1.0")
    assert r.returncode == 1
    assert "1.0 is not CalVer" in r.stdout


def test_release_check_rejects_an_existing_tag(tmp_path: Path):
    repo = _make_release_repo(tmp_path)
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
    subprocess.run(["git", "add", "-A"], cwd=repo, check=True)
    subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "init"],
        cwd=repo,
        check=True,
    )
    subprocess.run(["git", "tag", "v2030.1.2"], cwd=repo, check=True)
    r = _run_release_check(repo, "--version", "2030.1.2")
    assert r.returncode == 1
    assert "tag v2030.1.2 already exists" in r.stdout


def test_release_check_reports_uncommitted_tracked_changes(tmp_path: Path):
    repo = _make_release_repo(tmp_path)
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
    subprocess.run(["git", "add", "-A"], cwd=repo, check=True)
    subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "init"],
        cwd=repo,
        check=True,
    )
    (repo / "demo" / "demo.py").write_text(
        (repo / "demo" / "demo.py").read_text(encoding="utf-8") + "\nVALUE = 3\n",
        encoding="utf-8",
    )
    r = _run_release_check(repo)
    assert r.returncode == 1
    assert "tracked file(s) uncommitted" in r.stdout


# ── lifecycle: list filters, search, dry-run, remove ──


def test_list_category_filters_and_json(tmp_path: Path):
    r = run_cli("list", "--category", "serialization", "--json")
    assert r.returncode == 0, r.stderr
    data = json.loads(r.stdout)
    assert data["category"] == "serialization"
    assert data["count"] == len(data["modules"]) > 0
    assert {m["category"] for m in data["modules"]} == {"serialization"}


def test_list_unknown_category_errors():
    r = run_cli("list", "--category", "nope")
    assert r.returncode == 1
    assert "unknown category" in r.stderr


def test_search_matches_name_description_and_deps():
    r = run_cli("search", "http", "--json")
    assert r.returncode == 0, r.stderr
    names = {m["name"] for m in json.loads(r.stdout)["modules"]}
    assert {"httpclient", "httpserver"} <= names

    r = run_cli("search", "sse", "--json")
    names = {m["name"] for m in json.loads(r.stdout)["modules"]}
    assert "sse" in names
    assert "mcp" in names, (
        "mcp lists sse in deps, so the dependency search must find it"
    )

    r = run_cli("search", "no-such-term-anywhere")
    assert r.returncode == 0
    assert "No modules match" in r.stdout


def test_add_dry_run_writes_nothing(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    r = run_cli("add", "yaml", "--dry-run", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    assert "Would copy 1 file(s)" in r.stdout
    assert list(vendor.iterdir()) == []


def test_update_dry_run_writes_nothing(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install(vendor, "yaml")
    lock = _read_lock(vendor)
    lock["modules"]["yaml"]["upstream_hash"] = "0" * 64
    _write_lock(vendor, lock)
    before = (vendor / "yaml.py").read_text(encoding="utf-8")
    lib = tmp_path / "_lib"
    lib.mkdir()
    (lib / "yaml.py").write_text("", encoding="utf-8")

    r = run_cli(
        "update",
        "--all",
        "--dry-run",
        "-d",
        str(vendor),
        env={"PYTHONPATH": str(lib)},
    )
    assert r.returncode == 0, r.stderr
    assert "would update" in r.stdout
    # The shadow check runs for a dry run too, as it does for add.
    assert "'yaml.py' may shadow the importable module 'yaml'" in r.stderr
    assert (vendor / "yaml.py").read_text(encoding="utf-8") == before
    r = run_cli("status", "--json", "-d", str(vendor))
    assert json.loads(r.stdout)["modules"][0]["state"] == "outdated"


def test_remove_deletes_files_and_lock_entry(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install(vendor, "sse")
    r = run_cli("remove", "sse", "-y", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    assert not (vendor / "sse.py").exists()
    assert (vendor / "httpclient.py").exists()
    lock = _read_lock(vendor)
    assert "sse" not in lock["modules"]
    assert "httpclient" in lock["modules"]
    assert "unused dependency: httpclient" in r.stderr


def test_remove_dry_run_writes_nothing(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install(vendor, "yaml")
    r = run_cli("remove", "yaml", "--dry-run", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    assert (vendor / "yaml.py").exists()
    assert "yaml" in _read_lock(vendor)["modules"]


def test_remove_refuses_modified_without_force(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install(vendor, "yaml")
    with (vendor / "yaml.py").open("a", encoding="utf-8") as fh:
        fh.write("# local patch\n")
    r = run_cli("remove", "yaml", "-y", "-d", str(vendor))
    assert r.returncode == 1
    assert "locally modified" in r.stderr
    assert (vendor / "yaml.py").exists()

    r = run_cli("remove", "yaml", "--force", "--json", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    assert json.loads(r.stdout)["removed"] == ["yaml"]
    assert not (vendor / "yaml.py").exists()


def test_remove_warns_about_remaining_dependents(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install(vendor, "sse")
    r = run_cli("remove", "httpclient", "-y", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    assert "still required by sse" in r.stderr


def test_remove_json_needs_yes(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install(vendor, "yaml")
    r = run_cli("remove", "yaml", "--json", "-d", str(vendor))
    assert r.returncode == 1
    assert "needs --yes" in r.stderr
    assert (vendor / "yaml.py").exists()


def test_remove_unknown_module_errors(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    r = run_cli("remove", "notinstalled", "-y", "-d", str(vendor))
    assert r.returncode == 1
    assert "not installed here" in r.stderr


# ── release-check helpers ──


def test_parse_imports_separates_optional_from_hard():
    zerodep = _import_cli()
    source = """
import os
import hard_dep
try:
    import optional_dep
except ImportError:
    optional_dep = None
import sys
if sys.version_info >= (3, 11):
    from tomllib import loads
else:
    from tomli import loads
"""
    hard, optional = zerodep._parse_imports(source)
    # A sys.version_info branch: the running-interpreter branch is real, the
    # older-Python fallback is a compatibility shim.
    assert hard == {"os", "hard_dep", "sys", "tomllib"}
    assert optional == {"optional_dep", "tomli"}


def test_parse_imports_rejects_bypasses():
    zerodep = _import_cli()
    source = """
try:
    import fatal_dep
except Exception:
    raise
if TYPE_CHECKING:
    import pandas
if sys.version_info >= (3, 11):
    import numpy
else:
    import legacy_dep
import importlib
importlib.import_module("scipy.stats")
"""
    hard, optional = zerodep._parse_imports(source)
    assert hard == {"fatal_dep", "numpy", "scipy", "importlib"}
    assert optional == {"pandas", "legacy_dep"}


def test_makefile_recipes_map_targets_to_tests(tmp_path: Path):
    zerodep = _import_cli()
    makefile = tmp_path / "Makefile"
    makefile.write_text(
        "test:\n"
        "\t$(PYTEST) a/test_a_correctness.py b/test_b_edge.py -v\n"
        "\n"
        "benchmark:\n"
        "\t$(PYTEST) a/test_a_benchmark.py -v\n"
        "help:\n"
        "\t@echo test_x.py\n",
        encoding="utf-8",
    )
    recipes, dynamic = zerodep._makefile_recipes(tmp_path)
    assert recipes["test"] == {
        "a/test_a_correctness.py",
        "b/test_b_edge.py",
    }
    assert recipes["benchmark"] == {"a/test_a_benchmark.py"}
    assert dynamic == set()


def test_makefile_recipes_handle_multi_targets_and_variables(tmp_path: Path):
    zerodep = _import_cli()
    makefile = tmp_path / "Makefile"
    makefile.write_text(
        "test lint:: a/test_a.py\n"
        "\t$(PYTEST) a/test_a.py -v\n"
        "checked:\n"
        "\t$(PYTEST) $(TESTS) -v\n",
        encoding="utf-8",
    )
    recipes, dynamic = zerodep._makefile_recipes(tmp_path)
    assert recipes["test"] == {"a/test_a.py"}
    assert recipes["lint"] == {"a/test_a.py"}
    assert dynamic == {"checked"}


def test_stdlib_check_flags_hard_third_party_import(tmp_path: Path):
    zerodep = _import_cli()
    (tmp_path / "mymod").mkdir()
    (tmp_path / "mymod" / "mymod.py").write_text(
        "import os\ntry:\n    import requests\nexcept ImportError:\n    pass\n"
        "import yaml_dep\n",
        encoding="utf-8",
    )
    modules = {"mymod": {"files": ["mymod/mymod.py"]}}
    status, detail = zerodep._run_stdlib_check(tmp_path, modules)
    assert status == "fail"
    assert "yaml_dep" in detail
    assert "requests" not in detail  # optional imports are allowed


def test_dependency_check_flags_undeclared_sibling(tmp_path: Path):
    zerodep = _import_cli()
    for name in ("alpha", "beta"):
        (tmp_path / name).mkdir()
    (tmp_path / "alpha" / "alpha.py").write_text(
        "from beta import helper\n", encoding="utf-8"
    )
    (tmp_path / "beta" / "beta.py").write_text("helper = 1\n", encoding="utf-8")
    modules = {
        "alpha": {"files": ["alpha/alpha.py"], "deps": []},
        "beta": {"files": ["beta/beta.py"], "deps": []},
    }
    status, detail = zerodep._run_dependency_check(tmp_path, modules)
    assert status == "fail"
    assert "alpha imports beta undeclared" in detail

    modules["alpha"]["deps"] = ["beta"]
    status, detail = zerodep._run_dependency_check(tmp_path, modules)
    assert status == "ok", detail


def test_tests_check_rejects_unknown_module():
    zerodep = _import_cli()
    status, detail = zerodep._run_tests_check(
        Path(__file__).parent, {"yaml": {}}, "nope"
    )
    assert status == "fail"
    assert "unknown module" in detail


def test_remove_refuses_untracked_edit(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    vendor.mkdir()
    (vendor / "yaml.py").write_text(
        (Path(__file__).parent / "yaml" / "yaml.py").read_text(encoding="utf-8")
        + "# local patch\n",
        encoding="utf-8",
    )
    r = run_cli("remove", "yaml", "-y", "-d", str(vendor))
    assert r.returncode == 1
    assert "locally modified" in r.stderr
    assert (vendor / "yaml.py").exists()

    r = run_cli("remove", "yaml", "-y", "--force", "-d", str(vendor))
    assert r.returncode == 0, r.stderr
    assert not (vendor / "yaml.py").exists()


def test_remove_rejects_lock_path_escaping_target(tmp_path: Path):
    vendor = tmp_path / "_vendor"
    _install(vendor, "yaml")
    outside = tmp_path / "outside.py"
    outside.write_text("keep me\n", encoding="utf-8")
    lock = _read_lock(vendor)
    lock["modules"]["evil"] = {
        "version": "0.1.0",
        "upstream_hash": None,
        "requested": True,
        "files": {"../outside.py": "0" * 64},
    }
    _write_lock(vendor, lock)

    r = run_cli("remove", "evil", "-y", "-d", str(vendor))
    assert r.returncode == 1
    assert "points outside" in r.stderr
    assert outside.exists()


def test_release_check_reports_new_checks():
    r = run_cli("release-check", "--allow-dirty")
    assert r.returncode == 0, r.stderr
    for row in (
        "stdlib-imports",
        "dependencies",
        "benchmark-extras",
        "makefile-wiring",
    ):
        assert row in r.stdout


def test_record_modules_refreshes_the_lock_stamp(tmp_path: Path):
    """The lock records the CLI that last wrote it, not the one that created it."""
    import zerodep as cli

    target = tmp_path / "_vendor"
    target.mkdir()
    lock = {
        "lock_version": 1,
        "generated_by": "zerodep 1999.1.1",
        "source": {"repo": "old/repo", "ref": "master"},
        "modules": {},
    }
    manifest = {"modules": {"yaml": {"version": "1.0.0", "content_hash": "abc"}}}

    cli._record_modules(
        lock,
        manifest,
        {"yaml": {"yaml.py": "d" * 64}},
        requested={"yaml"},
        ref="v2026.10.25",
        target=target,
    )

    assert lock["generated_by"] == f"zerodep {cli.__version__}"
    assert lock["source"] == {
        "repo": cli.REPO_OWNER + "/" + cli.REPO_NAME,
        "ref": "v2026.10.25",
    }
    assert lock["modules"]["yaml"]["version"] == "1.0.0"


# ── manifest --check ──


def _write_demo_catalog(root: Path) -> Path:
    """Create a minimal catalog: a module plus a manifest that lists it."""
    module_dir = root / "demo"
    module_dir.mkdir()
    module = module_dir / "demo.py"
    module.write_text(
        "# /// zerodep\n"
        '# version = "0.1.0"\n'
        "# deps = []\n"
        '# tier = "utility"\n'
        '# category = "test"\n'
        "# ///\n"
        '"""Demo module."""\n'
        "\n"
        "def answer() -> int:\n"
        "    return 42\n",
        encoding="utf-8",
    )
    # ``_is_catalog_root`` needs a manifest that lists a file present on
    # disk before the first ``manifest`` run can resolve the root.
    seed = {
        "version": "1",
        "modules": {
            "demo": {
                "files": ["demo/demo.py"],
                "primary_file": "demo/demo.py",
            }
        },
    }
    (root / "manifest.json").write_text(json.dumps(seed), encoding="utf-8")
    return module


def test_manifest_check_passes_when_current(tmp_path):
    _write_demo_catalog(tmp_path)
    assert run_cli("manifest", cwd=tmp_path).returncode == 0

    result = run_cli("manifest", "--check", cwd=tmp_path)

    assert result.returncode == 0
    assert "matches the source tree" in result.stdout


def test_manifest_check_fails_when_stale_and_does_not_rewrite(tmp_path):
    module = _write_demo_catalog(tmp_path)
    assert run_cli("manifest", cwd=tmp_path).returncode == 0
    manifest = tmp_path / "manifest.json"
    before = manifest.read_text(encoding="utf-8")

    module.write_text(
        module.read_text(encoding="utf-8") + "\n# stale marker\n", encoding="utf-8"
    )
    result = run_cli("manifest", "--check", cwd=tmp_path)

    assert result.returncode == 1
    assert "run make manifest" in result.stderr
    assert manifest.read_text(encoding="utf-8") == before

    # Regenerating clears the failure.
    assert run_cli("manifest", cwd=tmp_path).returncode == 0
    assert run_cli("manifest", "--check", cwd=tmp_path).returncode == 0


# ── genie subcommand ──

FAKE_GENIE = """\
import sys


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    print("fake-genie: " + " ".join(args))
    if "--fail" in args:
        sys.exit(3)
"""


def _fake_genie(tmp_path: Path) -> dict[str, str]:
    script = tmp_path / "genie.py"
    script.write_text(FAKE_GENIE, encoding="utf-8")
    return {"ZERODEP_GENIE_PATH": str(script)}


def test_genie_delegates_help(tmp_path: Path):
    result = run_cli("genie", "--help", env=_fake_genie(tmp_path))
    assert result.returncode == 0
    assert "fake-genie: --help" in result.stdout


def test_genie_help_before_command_is_zerodep_help(tmp_path: Path):
    result = run_cli("--help", "genie", env=_fake_genie(tmp_path))
    assert result.returncode == 0
    assert "fake-genie" not in result.stdout
    assert "usage: zerodep" in result.stdout


def test_genie_short_help_before_command_is_zerodep_help(tmp_path: Path):
    result = run_cli("-h", "genie", env=_fake_genie(tmp_path))
    assert result.returncode == 0
    assert "fake-genie" not in result.stdout
    assert "usage: zerodep" in result.stdout


def test_genie_after_double_dash_does_not_dispatch(tmp_path: Path):
    result = run_cli("--", "genie", env=_fake_genie(tmp_path))
    assert "fake-genie" not in result.stdout
    assert result.returncode == 2
    assert "Traceback" not in result.stderr


def test_genie_forwards_args_after_global_flags(tmp_path: Path):
    result = run_cli(
        "--ref",
        "master",
        "genie",
        "verify",
        "--rule",
        "fc-001",
        env=_fake_genie(tmp_path),
    )
    assert result.returncode == 0
    assert "fake-genie: verify --rule fc-001" in result.stdout


def test_genie_propagates_exit_code(tmp_path: Path):
    result = run_cli("genie", "--fail", env=_fake_genie(tmp_path))
    assert result.returncode == 3


def test_genie_missing_script_errors(tmp_path: Path):
    env = {"ZERODEP_GENIE_PATH": str(tmp_path / "missing" / "genie.py")}
    result = run_cli("genie", "--help", env=env)
    assert result.returncode == 2
    assert "zerodep-genie CLI not found" in result.stderr


def test_main_help_does_not_require_genie(tmp_path: Path):
    env = {"ZERODEP_GENIE_PATH": str(tmp_path / "missing" / "genie.py")}
    result = run_cli("--help", env=env)
    assert result.returncode == 0
    assert "genie" in result.stdout


class _FakeDist:
    def __init__(self, version: str) -> None:
        self.version = version


class _FakeEntry:
    def __init__(self, name: str, value: str, version: str, main=None) -> None:
        self.name = name
        self.value = value
        self.dist = _FakeDist(version)
        self._main = main

    def load(self):
        return self._main


def test_installed_genie_entry_picks_newest(monkeypatch):
    entries = [
        _FakeEntry("genie", "old:main", "0.9.0"),
        _FakeEntry("genie", "new:main", "0.10.0"),
        _FakeEntry("other", "x:main", "99.0"),
    ]
    monkeypatch.setattr(zcli.metadata, "entry_points", lambda *, group: entries)

    entry = zcli._installed_genie_entry()

    assert entry is not None
    assert entry.value == "new:main"


def test_installed_genie_entry_ignores_other_names(monkeypatch):
    entries = [_FakeEntry("other", "x:main", "1.0")]
    monkeypatch.setattr(zcli.metadata, "entry_points", lambda *, group: entries)

    assert zcli._installed_genie_entry() is None


def test_installed_genie_entry_survives_broken_metadata(monkeypatch):
    def boom(*, group):
        raise RuntimeError("broken metadata")

    monkeypatch.setattr(zcli.metadata, "entry_points", boom)

    assert zcli._installed_genie_entry() is None


def test_cmd_genie_prefers_installed_over_checkout(monkeypatch):
    calls: list[list[str]] = []
    entry = _FakeEntry(
        "genie", "genie:main", "0.1.0", main=lambda argv: calls.append(argv)
    )
    monkeypatch.delenv("ZERODEP_GENIE_PATH", raising=False)
    monkeypatch.setattr(zcli, "_installed_genie_entry", lambda: entry)

    def fail():
        raise AssertionError("checkout fallback must not run")

    monkeypatch.setattr(zcli, "_genie_script_path", fail)

    zcli.cmd_genie(SimpleNamespace(genie_args=["verify"]))

    assert calls == [["verify"]]
