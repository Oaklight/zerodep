"""Correctness tests: zerodep frontmatter vs python-frontmatter."""

import importlib.util
import io
import os
import sys

import pytest

_this_dir = os.path.dirname(__file__)
_project_root = os.path.abspath(os.path.join(_this_dir, ".."))

# Load the installed python-frontmatter reference before the local zerodep
# module shadows the ``frontmatter`` module name.
_saved_path = sys.path[:]
_excluded_reference_paths = {
    os.path.abspath(_this_dir),
    _project_root,
    os.path.join(_project_root, "yaml"),
}
sys.path = [p for p in sys.path if os.path.abspath(p) not in _excluded_reference_paths]
# Remove only the top-level ``yaml`` and ``frontmatter`` module names.  Any
# cached ``yaml.*`` submodules from PyYAML are left in place; removing them
# breaks the extension constructors used by python-frontmatter in a combined
# pytest process.
_cached_frontmatter = {
    name: sys.modules.pop(name)
    for name in list(sys.modules)
    if name == "frontmatter" or name.startswith("frontmatter.")
}
_cached_yaml_top = sys.modules.pop("yaml", None)
try:
    import frontmatter as pfm

    if not hasattr(pfm, "loads") or not hasattr(pfm, "Post"):
        raise ImportError("Not python-frontmatter")
except ImportError:
    pfm = None
finally:
    sys.path = _saved_path
    for _name in list(sys.modules):
        if _name == "frontmatter" or _name.startswith("frontmatter."):
            sys.modules.pop(_name, None)
    sys.modules.pop("yaml", None)
    if _cached_yaml_top is not None:
        sys.modules["yaml"] = _cached_yaml_top
    sys.modules.update(_cached_frontmatter)
if pfm is None:
    pytest.skip("python-frontmatter not installed", allow_module_level=True)

sys.path.insert(0, _this_dir)

from frontmatter import (  # noqa: E402
    Document,
    FrontmatterError,
    HandlerError,
    check,
    detect_handler,
    dump,
    dumps,
    load,
    loads,
)

_HAS_TOMLLIB = importlib.util.find_spec("tomllib") is not None


# ── Test vectors ──

YAML_SIMPLE = """\
---
title: Hello World
date: 2026-01-15
---
This is the content.
"""

YAML_LISTS = """\
---
title: Post
tags:
  - python
  - zerodep
  - frontmatter
---
Body text here.
"""

YAML_NESTED = """\
---
title: Nested
author:
  name: Alice
  email: alice@example.com
---
Content.
"""

YAML_EMPTY_META = """\
---
---
Just content.
"""

YAML_MULTILINE_CONTENT = """\
---
title: Multi
---
Line one.

Line two.

Line three.
"""

NO_FRONTMATTER = """\
# Just a Markdown file

No frontmatter here.
"""

JSON_SIMPLE = """\
{"title": "Hello", "count": 42}
Some content after JSON.
"""


# ── Detection tests ──


class TestDetection:
    def test_yaml_detected(self):
        assert detect_handler(YAML_SIMPLE) == "yaml"

    def test_json_detected(self):
        assert detect_handler(JSON_SIMPLE) == "json"

    def test_none_detected(self):
        assert detect_handler(NO_FRONTMATTER) is None

    def test_check_true(self):
        assert check(YAML_SIMPLE) is True

    def test_check_false(self):
        assert check(NO_FRONTMATTER) is False

    def test_bom_handling(self):
        assert detect_handler("\ufeff---\ntitle: BOM\n---\n") == "yaml"


# ── YAML parsing tests ──


class TestYAMLParsing:
    def test_simple(self):
        doc = loads(YAML_SIMPLE)
        assert doc.metadata["title"] == "Hello World"
        assert doc.metadata["date"] == "2026-01-15"
        assert "content" in doc.content.lower() or "This is" in doc.content

    def test_lists(self):
        doc = loads(YAML_LISTS)
        assert doc.metadata["title"] == "Post"
        assert doc.metadata["tags"] == ["python", "zerodep", "frontmatter"]

    def test_nested(self):
        doc = loads(YAML_NESTED)
        assert doc.metadata["author"]["name"] == "Alice"
        assert doc.metadata["author"]["email"] == "alice@example.com"

    def test_empty_metadata(self):
        doc = loads(YAML_EMPTY_META)
        assert doc.metadata == {}
        assert "Just content" in doc.content

    def test_no_frontmatter(self):
        doc = loads(NO_FRONTMATTER)
        assert doc.metadata == {}
        assert doc.content == NO_FRONTMATTER

    def test_multiline_content(self):
        doc = loads(YAML_MULTILINE_CONTENT)
        assert doc.metadata["title"] == "Multi"
        assert "Line one" in doc.content
        assert "Line three" in doc.content


# ── Comparison with python-frontmatter ──


COMPARISON_CASES = [
    pytest.param(YAML_SIMPLE, id="simple"),
    pytest.param(YAML_LISTS, id="lists"),
    pytest.param(YAML_NESTED, id="nested"),
    pytest.param(YAML_MULTILINE_CONTENT, id="multiline"),
    pytest.param(NO_FRONTMATTER, id="no_frontmatter"),
]


def _normalize_reference_metadata(metadata):
    """Normalize reference YAML scalar types excluded from zerodep's subset.

    python-frontmatter uses PyYAML safe_load, which resolves ISO dates to
    ``datetime.date``/``datetime.datetime``.  Zerodep's documented common
    subset returns those as strings, so compare their ISO string forms while
    keeping the rest of the metadata exact.
    """
    import datetime

    def normalize(value):
        if isinstance(value, (datetime.date, datetime.datetime)):
            return value.isoformat()
        if isinstance(value, dict):
            return {k: normalize(v) for k, v in value.items()}
        if isinstance(value, list):
            return [normalize(v) for v in value]
        return value

    return normalize(metadata)


class TestCompareWithReference:
    @pytest.mark.parametrize("text", COMPARISON_CASES)
    def test_metadata_matches(self, text: str):
        ours = loads(text)
        theirs = pfm.loads(text)
        assert ours.metadata == _normalize_reference_metadata(theirs.metadata)

    @pytest.mark.parametrize("text", COMPARISON_CASES)
    def test_content_matches(self, text: str):
        ours = loads(text)
        theirs = pfm.loads(text)
        # Normalize whitespace for comparison
        assert ours.content.strip() == theirs.content.strip()


# ── JSON parsing tests ──


class TestJSONParsing:
    def test_simple(self):
        doc = loads(JSON_SIMPLE)
        assert doc.metadata["title"] == "Hello"
        assert doc.metadata["count"] == 42
        assert "content after JSON" in doc.content

    def test_nested_json(self):
        text = '{"a": {"b": 1}}\nBody.'
        doc = loads(text)
        assert doc.metadata["a"]["b"] == 1
        assert doc.content == "Body."

    def test_json_with_array(self):
        text = '{"tags": ["a", "b"]}\nContent.'
        doc = loads(text)
        assert doc.metadata["tags"] == ["a", "b"]


# ── Document dataclass tests ──


class TestDocument:
    def test_get(self):
        doc = Document({"title": "Hi"}, "Body")
        assert doc.get("title") == "Hi"
        assert doc.get("missing", "default") == "default"

    def test_getitem(self):
        doc = Document({"title": "Hi"}, "Body")
        assert doc["title"] == "Hi"
        with pytest.raises(KeyError):
            _ = doc["missing"]

    def test_setitem(self):
        doc = Document({}, "Body")
        doc["title"] = "New"
        assert doc.metadata["title"] == "New"

    def test_contains(self):
        doc = Document({"title": "Hi"}, "Body")
        assert "title" in doc
        assert "missing" not in doc

    def test_bool(self):
        assert bool(Document({"a": 1}, "")) is True
        assert bool(Document({}, "text")) is True
        assert bool(Document({}, "")) is False

    def test_keys_values_items(self):
        doc = Document({"a": 1, "b": 2}, "")
        assert set(doc.keys()) == {"a", "b"}
        assert set(doc.values()) == {1, 2}
        assert set(doc.items()) == {("a", 1), ("b", 2)}


# ── Serialization tests ──


class TestDumps:
    def test_yaml_roundtrip(self):
        original = loads(YAML_SIMPLE)
        text = dumps(original)
        restored = loads(text)
        assert restored.metadata == original.metadata
        assert restored.content.strip() == original.content.strip()

    def test_yaml_lists_roundtrip(self):
        original = loads(YAML_LISTS)
        text = dumps(original)
        restored = loads(text)
        assert restored.metadata == original.metadata

    def test_json_roundtrip(self):
        doc = Document({"title": "Test", "count": 5}, "Body.\n")
        text = dumps(doc, handler="json")
        restored = loads(text, handler="json")
        assert restored.metadata == doc.metadata

    def test_empty_metadata(self):
        doc = Document({}, "Just text.")
        text = dumps(doc)
        assert "---" in text
        restored = loads(text)
        assert restored.metadata == {}

    def test_unknown_handler(self):
        doc = Document({"a": 1}, "")
        with pytest.raises(HandlerError):
            dumps(doc, handler="xml")


# ── File I/O tests ──


class TestFileIO:
    def test_load_from_path(self, tmp_path):
        p = tmp_path / "test.md"
        p.write_text(YAML_SIMPLE, encoding="utf-8")
        doc = load(str(p))
        assert doc.metadata["title"] == "Hello World"

    def test_load_from_path_object(self, tmp_path):
        p = tmp_path / "test.md"
        p.write_text(YAML_SIMPLE, encoding="utf-8")
        doc = load(p)
        assert doc.metadata["title"] == "Hello World"

    def test_load_from_stream(self):
        doc = load(io.StringIO(YAML_SIMPLE))
        assert doc.metadata["title"] == "Hello World"

    def test_dump_to_path(self, tmp_path):
        p = tmp_path / "out.md"
        doc = Document({"title": "Written"}, "Content.\n")
        dump(doc, p)
        restored = load(p)
        assert restored.metadata["title"] == "Written"

    def test_dump_to_stream(self):
        buf = io.StringIO()
        doc = Document({"title": "Stream"}, "Content.\n")
        dump(doc, buf)
        buf.seek(0)
        restored = load(buf)
        assert restored.metadata["title"] == "Stream"


# ── Edge cases ──


class TestEdgeCases:
    def test_unclosed_fence(self):
        text = "---\ntitle: Broken\nNo closing fence."
        doc = loads(text)
        # Should treat as no frontmatter
        assert doc.metadata == {}

    def test_force_handler(self):
        doc = loads(YAML_SIMPLE, handler="yaml")
        assert doc.metadata["title"] == "Hello World"

    def test_non_dict_yaml_raises(self):
        text = "---\n- item1\n- item2\n---\nBody."
        with pytest.raises(FrontmatterError, match="mapping"):
            loads(text)

    def test_windows_line_endings(self):
        text = "---\r\ntitle: CRLF\r\n---\r\nBody.\r\n"
        doc = loads(text)
        assert doc.metadata["title"] == "CRLF"

    def test_only_frontmatter_no_body(self):
        text = "---\ntitle: Only Meta\n---\n"
        doc = loads(text)
        assert doc.metadata["title"] == "Only Meta"
        assert doc.content == ""

    def test_content_with_yaml_separator(self):
        text = "---\ntitle: Test\n---\nSome text\n---\nMore text after separator.\n"
        doc = loads(text)
        assert doc.metadata["title"] == "Test"
        assert "---" in doc.content


# ── Package-relative sibling lookup ──


def _build_frontmatter_package(tmp_path, *, with_yaml: bool):
    """Copy frontmatter into a throwaway package and return its name."""
    import shutil
    import uuid
    from pathlib import Path

    package = f"fm_{uuid.uuid4().hex}"
    vendor = tmp_path / package / "_vendor"
    vendor.mkdir(parents=True)
    (tmp_path / package / "__init__.py").write_text("", encoding="utf-8")
    (vendor / "__init__.py").write_text("", encoding="utf-8")
    source = Path(__file__).resolve().parent / "frontmatter.py"
    shutil.copyfile(source, vendor / "frontmatter.py")
    if with_yaml:
        yaml_source = Path(__file__).resolve().parent.parent / "yaml" / "yaml.py"
        shutil.copyfile(yaml_source, vendor / "yaml.py")
    return package


def _drop_package(package):
    for name in list(sys.modules):
        if name == package or name.startswith(f"{package}."):
            sys.modules.pop(name, None)


def test_package_mode_without_yaml_sibling_does_not_use_top_level_yaml(
    tmp_path, monkeypatch
):
    package = _build_frontmatter_package(tmp_path, with_yaml=False)
    (tmp_path / "yaml.py").write_text(
        "raise AssertionError('top-level yaml used')\n", encoding="utf-8"
    )

    monkeypatch.syspath_prepend(str(tmp_path))
    try:
        import importlib

        module = importlib.import_module(f"{package}._vendor.frontmatter")
        assert module._HAS_YAML is False
    finally:
        _drop_package(package)


def test_package_mode_broken_yaml_sibling_surfaces_error(tmp_path, monkeypatch):
    package = _build_frontmatter_package(tmp_path, with_yaml=False)
    vendor = tmp_path / package / "_vendor"
    (vendor / "yaml.py").write_text(
        "raise ImportError('broken vendored yaml')\n", encoding="utf-8"
    )

    monkeypatch.syspath_prepend(str(tmp_path))
    try:
        import importlib

        with pytest.raises(ImportError, match="broken vendored yaml"):
            importlib.import_module(f"{package}._vendor.frontmatter")
    finally:
        _drop_package(package)


def test_body_trailing_newline_is_stripped_like_reference():
    doc = loads("---\ntags: [a, b]\n---\nbody\n")
    assert doc.metadata == {"tags": ["a", "b"]}
    assert doc.content == "body"


def test_body_leading_blank_line_and_trailing_newline_are_stripped():
    doc = loads("---\ncount: 2\nflag: true\n---\n\nparagraph\n")
    assert doc.metadata == {"count": 2, "flag": True}
    assert doc.content == "paragraph"


def test_plain_text_without_frontmatter_preserves_existing_contract():
    doc = loads("plain body\n")
    assert doc.metadata == {}
    assert doc.content == "plain body\n"


def test_body_whitespace_matches_python_frontmatter_reference_behavior():
    # Evidence checked against python-frontmatter 1.1.0: surrounding
    # whitespace is stripped, while internal line whitespace is preserved.
    assert loads("---\ntitle: x\n---\n    indented first line\n").content == (
        "indented first line"
    )
    assert loads("---\ntitle: x\n---\nline one   \nline two\t\n").content == (
        "line one   \nline two"
    )
    assert loads("---\ntitle: x\n---\n  body  \n").content == "body"


def test_json_and_toml_frontmatter_body_behavior_is_explicit():
    assert loads('{"a": 1}\nbody\n').content == "body"
    assert loads('{"a": 1}\n  body  \n').content == "body"
    if _HAS_TOMLLIB:
        toml_doc = loads('+++\ntitle = "x"\n+++\n  body  \n')
        assert toml_doc.metadata == {"title": "x"}
        assert toml_doc.content == "body"


def test_yaml_docstring_example_matches_stripped_content():
    assert loads("---\ntitle: x\n---\nbody\n").content == "body"


def test_adjacent_empty_fences_match_reference():
    cases = [
        "---\n---\nbody\n",
        "---\n---\n\n  body  \n",
        "---\n---\n",
    ]
    for text in cases:
        ours = loads(text)
        theirs = pfm.loads(text)
        assert ours.metadata == theirs.metadata
        assert ours.content == theirs.content


def test_toml_adjacent_empty_fences_follow_extension_contract():
    if not _HAS_TOMLLIB:
        pytest.skip("tomllib not available")
    doc = loads("+++\n+++\n  body  \n")
    assert doc.metadata == {}
    assert doc.content == "body"


def test_closing_fence_variants_match_reference():
    cases = [
        "--- \ntitle: x\n--- \nbody\n",
        "---\ntitle: x\n----\nbody\n",
        "---\ntitle: x\n---\t\nbody\n",
        "---  \ntitle: x\n---  \nbody\n",
        "----\ntitle: x\n----\nbody\n",
    ]
    for text in cases:
        ours = loads(text)
        theirs = pfm.loads(text)
        assert ours.metadata == theirs.metadata, text
        assert ours.content == theirs.content, text


def test_json_dump_consistent_with_yaml_toml_outer_stripping():
    handlers = ["yaml", "json"]
    if _HAS_TOMLLIB:
        handlers.append("toml")
    for handler in handlers:
        text = dumps(Document({"a": 1}, "  body  "), handler=handler)
        assert text.endswith("  body"), (handler, text)
        assert not text.endswith("body  "), (handler, text)
        restored = loads(text, handler=handler)
        assert restored.metadata == {"a": 1}
        assert restored.content == "body"
