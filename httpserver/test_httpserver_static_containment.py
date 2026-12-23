"""Regression tests for static path and URL-prefix containment."""

from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, os.path.dirname(__file__))

from httpserver import _resolve_static_file  # noqa: E402


def test_sibling_with_same_string_prefix_is_not_served(tmp_path: Path):
    base = tmp_path / "static"
    sibling = tmp_path / "static-secret"
    base.mkdir()
    sibling.mkdir()
    (base / "public.txt").write_text("public")
    (sibling / "secret.txt").write_text("secret")

    assert _resolve_static_file("/static/public.txt", "/static", str(base))
    assert (
        _resolve_static_file(
            "/static/../static-secret/secret.txt", "/static", str(base)
        )
        is None
    )


def test_percent_decoded_traversal_is_not_served(tmp_path: Path):
    from urllib.parse import unquote

    base = tmp_path / "http"
    sibling = tmp_path / "httpclient"
    base.mkdir()
    sibling.mkdir()
    secret = sibling / "secret.txt"
    secret.write_text("secret")
    path = unquote("/static/%2e%2e/httpclient/secret.txt")

    assert _resolve_static_file(path, "/static", str(base)) is None


def test_symlink_escaping_root_is_not_served(tmp_path: Path):
    base = tmp_path / "static"
    outside = tmp_path / "outside"
    base.mkdir()
    outside.mkdir()
    secret = outside / "secret.txt"
    secret.write_text("secret")
    link = base / "link.txt"
    try:
        link.symlink_to(secret)
    except (OSError, NotImplementedError) as exc:
        pytest.skip(f"symlinks unavailable: {exc}")

    assert _resolve_static_file("/static/link.txt", "/static", str(base)) is None


def test_legitimate_root_and_nested_files_remain_available(tmp_path: Path):
    base = tmp_path / "static"
    nested = base / "nested"
    nested.mkdir(parents=True)
    (base / "root.txt").write_text("root")
    (nested / "child.txt").write_text("child")

    assert _resolve_static_file("/static/root.txt", "/static", str(base))
    assert _resolve_static_file("/static/nested/child.txt", "/static", str(base))


def test_url_prefix_requires_a_path_segment(tmp_path: Path):
    base = tmp_path / "static"
    base.mkdir()
    (base / "file.txt").write_text("content")

    assert _resolve_static_file("/static/file.txt", "/static", str(base))
    assert _resolve_static_file("/staticity/file.txt", "/static", str(base)) is None


def test_missing_and_directory_paths_return_none(tmp_path: Path):
    base = tmp_path / "static"
    base.mkdir()

    assert _resolve_static_file("/static/missing.txt", "/static", str(base)) is None
    assert _resolve_static_file("/static", "/static", str(base)) is None
    assert _resolve_static_file("/static/", "/static", str(base)) is None
