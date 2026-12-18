"""Correctness tests: zerodep YAML vs PyYAML.

The scalar and structural cases are generated from bounded grammars rather
than hand-listed, so every token in the grammar is checked against the same
reference oracle.  Bounded enumeration covers more inputs than the previous
hand-written tables while keeping the suite fast.
"""

import itertools
import os
import sys

import pytest

# Our yaml.py shadows PyYAML. Work around by temporarily manipulating sys.path
# and sys.modules to import the real PyYAML before importing ours.
_this_dir = os.path.dirname(__file__)

# Remove this directory (and project root) from path temporarily
_saved_path = sys.path[:]
sys.path = [
    p
    for p in sys.path
    if os.path.abspath(p)
    not in (
        os.path.abspath(_this_dir),
        os.path.abspath(os.path.join(_this_dir, "..")),
    )
]

# Also remove any cached 'yaml' module (our module from conftest/collection)
_cached_yaml = sys.modules.pop("yaml", None)

try:
    import yaml as _pyyaml

    if not hasattr(_pyyaml, "safe_load"):
        raise ImportError("Not the real PyYAML")
    _safe_load = _pyyaml.safe_load
    _safe_load_all = _pyyaml.safe_load_all
except ImportError:
    pytest.skip("PyYAML not installed", allow_module_level=True)
finally:
    # Restore sys.path and remove PyYAML from modules cache
    sys.path = _saved_path
    sys.modules.pop("yaml", None)
    if _cached_yaml is not None:
        sys.modules["yaml"] = _cached_yaml

sys.path.insert(0, _this_dir)
from yaml import (
    YAMLError,
    dump,
    load,
    load_all,
)

# ── Helpers ──


def _ours(text: str) -> object:
    return load(text)


def _theirs(text: str) -> object:
    return _safe_load(text)


def _same(ours: object, theirs: object) -> bool:
    """Equality that also treats two NaNs as equal."""
    if isinstance(ours, float) and isinstance(theirs, float):
        if ours != ours and theirs != theirs:
            return True
    return ours == theirs


# ── Generated scalar corpus ──

# Boolean/null words, every case variant accepted by YAML 1.1.
_BOOL_WORDS = ("true", "false", "yes", "no", "on", "off", "null")
_BOOL_TOKENS = sorted(
    {
        variant
        for word in _BOOL_WORDS
        for variant in (word, word.upper(), word.capitalize())
    }
    | {"~", "y", "n", "Y", "N", "Null", "NULL"}
)

# Every numeric form the module claims to support: integers with sign and
# base prefixes, floats, scientific notation, infinities and NaN spellings.
_NUMBER_TOKENS = [
    "0",
    "1",
    "-1",
    "+1",
    "-0",
    "42",
    "-7",
    "0.0",
    "3.14",
    "-2.5",
    ".5",
    "5.",
    "1e3",
    "1.0e+10",
    "1_000",
    "0x1A",
    "0xFF",
    "017",
    "0o17",
    "0b101",
    ".inf",
    "-.inf",
    "+.inf",
    ".nan",
    ".NaN",
    ".NAN",
]

_PLAIN_TOKENS = [
    "hello",
    "hello world",
    "a:b",
    "a#b",
    "a b c",
    "café",
    "- item",
    "#comment",
]

SCALAR_TOKENS = sorted(set(_BOOL_TOKENS) | set(_NUMBER_TOKENS) | set(_PLAIN_TOKENS))


def _block_documents() -> list[str]:
    """Generate valid block-style documents from a bounded grammar."""
    values = ["1", "true", "null", "hello", "3.14"]
    keys = ["a", "b", "c"]
    documents: list[str] = []

    for size in (1, 2):
        for chosen in itertools.combinations(keys, size):
            for combo in itertools.product(values, repeat=size):
                documents.append(
                    "\n".join(f"{key}: {value}" for key, value in zip(chosen, combo))
                )

    for size in (1, 2):
        for combo in itertools.product(values, repeat=size):
            documents.append("\n".join(f"- {value}" for value in combo))

    # Three-element cases are kept explicitly; repeating the grammar at size 3
    # would only re-check the same type-inference branches.
    documents.extend(
        [
            "- 1\n- 2\n- 3",
            "- hello\n- world",
            "- true\n- false\n- null",
            "a: 1\nb: 2\nc: true",
        ]
    )

    for value in values:
        documents.append(f"outer:\n  - {value}\n  - inner")
        documents.append(f"- name: {value}\n  value: {values[0]}")

    for depth in (1, 2, 3):
        lines = ["  " * level + f"k{level}:" for level in range(depth)]
        lines.append("  " * depth + "value")
        documents.append("\n".join(lines))

    return documents


def _flow_documents() -> list[str]:
    """Generate flow-style documents from a bounded grammar."""
    values = ["1", "true", "null", "hello"]
    documents = ["{}", "[]"]

    for size in (1, 2):
        for combo in itertools.product(values, repeat=size):
            documents.append("[" + ", ".join(combo) + "]")
    documents.append("[1, 2, 3]")
    for size in (1, 2):
        for combo in itertools.product(values, repeat=size):
            body = ", ".join(f"k{i}: {value}" for i, value in enumerate(combo))
            documents.append("{" + body + "}")
    documents.extend(["{a: [1, 2], b: {c: 3}}", "[{a: 1}, {b: 2}]"])
    return documents


def _quoted_documents() -> list[str]:
    """Quote every interesting scalar with both quote styles."""
    values = ["true", "42", "a b", "a:b", "#x", "", "line\\nbreak"]
    documents = []
    for value in values:
        documents.append(f"key: '{value}'")
        documents.append(f'key: "{value}"')
    return documents


STRUCTURAL_DOCUMENTS = _block_documents() + _flow_documents() + _quoted_documents()


# ── Test classes ──


class TestScalarTypes:
    def test_scalar_corpus_matches_reference(self):
        mismatches = []
        for text in SCALAR_TOKENS:
            ours = _ours(text)
            theirs = _theirs(text)
            if not _same(ours, theirs):
                mismatches.append((text, ours, theirs))
        assert not mismatches, f"scalar mismatches vs PyYAML: {mismatches!r}"


class TestStructures:
    def test_generated_documents_match_reference(self):
        mismatches = []
        for text in STRUCTURAL_DOCUMENTS:
            ours = _ours(text)
            theirs = _theirs(text)
            if not _same(ours, theirs):
                mismatches.append((text, ours, theirs))
        assert not mismatches, f"structure mismatches vs PyYAML: {mismatches!r}"


class TestMultipleDocuments:
    def test_generated_document_streams(self):
        scalars = ["1", "a: 1", "true"]
        mismatches = []
        for size in (1, 2):
            for combo in itertools.product(scalars, repeat=size):
                text = "---\n" + "\n---\n".join(combo)
                ours = list(load_all(text))
                theirs = list(_safe_load_all(text))
                if ours != theirs:
                    mismatches.append((text, ours, theirs))
        # A three-document stream is preserved explicitly.
        text = "---\n1\n---\n2\n---\n3"
        if list(load_all(text)) != list(_safe_load_all(text)):
            mismatches.append((text, list(load_all(text)), list(_safe_load_all(text))))
        assert not mismatches, f"stream mismatches vs PyYAML: {mismatches!r}"


def _generated_data() -> list[object]:
    """Bounded Python structures for the dump → load round-trip property."""
    scalars = [None, True, False, 0, 1, -1, 3.14, "hello", "true", "a b"]
    data: list[object] = [[value] for value in scalars]
    data += [[left, right] for left, right in itertools.product(scalars[:5], repeat=2)]
    data += [{"k": value} for value in scalars]
    data += [
        {"a": left, "b": right}
        for left, right in itertools.product(scalars[:5], repeat=2)
    ]
    data += [
        {"outer": {"inner": value, "seq": [value, other]}}
        for value in scalars[:5]
        for other in scalars[:3]
    ]
    data.append({"empty_dict": {}, "empty_list": []})
    return data


class TestDump:
    def test_dump_load_round_trip(self):
        mismatches = []
        for data in _generated_data():
            parsed = load(dump(data))
            if parsed != data:
                mismatches.append((data, parsed))
        assert not mismatches, f"dump/load round-trip failures: {mismatches!r}"

    def test_none_value(self):
        data = {"key": None}
        result = dump(data)
        assert "null" in result

    def test_bool_values(self):
        data = {"a": True, "b": False}
        result = dump(data)
        assert "true" in result
        assert "false" in result

    def test_empty_collections(self):
        data = {"empty_dict": {}, "empty_list": []}
        result = dump(data)
        assert "{}" in result
        assert "[]" in result

    def test_special_string_quoting(self):
        data = {"key": "true"}
        result = dump(data)
        # "true" as a string must be quoted
        parsed = load(result)
        assert parsed["key"] == "true"
        assert isinstance(parsed["key"], str)


class TestDumpOptions:
    def test_sort_keys_false(self):
        data = {"z": 1, "a": 2}
        result = dump(data, sort_keys=False)
        z_pos = result.index("z")
        a_pos = result.index("a")
        assert z_pos < a_pos

    def test_flow_style(self):
        data = {"a": 1, "b": 2}
        result = dump(data, default_flow_style=True)
        assert "{" in result

    def test_indent(self):
        data = {"a": {"b": 1}}
        result = dump(data, indent=4)
        lines = result.strip().split("\n")
        # Second line should have 4-space indent
        assert lines[1].startswith("    ")


class TestEdgeCases:
    def test_empty_string(self):
        assert load("") is None

    def test_whitespace_only(self):
        assert load("   \n  \n  ") is None

    def test_comment_only(self):
        assert load("# just a comment") is None

    def test_colon_in_value(self):
        text = "url: http://example.com"
        assert _ours(text) == _theirs(text)

    def test_mapping_inline_flow_list(self):
        text = "tags: [a, b, c]"
        assert _ours(text) == _theirs(text)

    def test_mapping_inline_flow_map(self):
        text = "config: {debug: true, port: 8080}"
        assert _ours(text) == _theirs(text)


def test_dump_multiline_scalar_is_indented_under_mapping():
    data = {"jobs": {"build": {"steps": [{"with": {"tags": "a\nb\n"}}]}}}
    text = dump(data)
    assert "\n" in text
    assert "tags: |\n" in text
    assert "\n            a" in text
    assert _reference_safe_load(text) == data
    assert load(text) == data


def test_dump_multiline_scalar_expands_indentation():
    data = {"a": {"b": "line1\nline2\n"}}
    text = dump(data)
    assert "  b: |\n    line1\n    line2\n" in text
    assert _reference_safe_load(text) == data
    assert load(text) == data


def test_sequence_item_block_scalar_is_decoded_and_following_mapping_kept():
    source = (
        "spec:\n"
        "  containers:\n"
        "    - name: api\n"
        "      command:\n"
        "        - sh\n"
        "        - -c\n"
        "        - |\n"
        "          until ready; do\n"
        "            sleep 2\n"
        "          done\n"
        "      ports:\n"
        "        - containerPort: 80\n"
    )
    assert load(source)["spec"]["containers"][0]["command"][-1] == (
        "until ready; do\n  sleep 2\ndone\n"
    )
    assert load(source)["spec"]["containers"][0]["ports"] == [{"containerPort": 80}]


def test_root_sequence_block_scalar_is_decoded():
    assert load("- |\n  one\n  two\n- x\n") == ["one\ntwo\n", "x"]


def test_anchor_unsupported_but_sibling_mapping_is_kept():
    source = "x-common: &common\n  TZ: UTC\nservices:\n  app:\n    image: x\n"
    parsed = load(source)
    assert parsed["x-common"] == "&common"
    assert parsed["services"] == {"app": {"image": "x"}}


def _reference_safe_load(text):
    """Use installed PyYAML itself, independent of the module under test."""
    return _safe_load(text)


def test_dump_root_multiline_scalar_is_valid_yaml():
    data = "a\nb\n"
    text = dump(data)
    assert _reference_safe_load(text) == data
    assert load(text) == data


def test_dump_nested_multiline_scalar_is_valid_yaml_with_pyyaml():
    data = {"a": {"b": "line1\nline2\n"}}
    text = dump(data)
    assert _reference_safe_load(text) == data
    assert load(text) == data


def test_block_scalar_empty_followed_by_sibling_key_and_item():
    assert load("a: |\nb: 2\n") == {"a": "", "b": 2}
    assert load("- |\n- x\n") == ["", "x"]


def test_block_scalar_comment_only_followed_by_sibling_key_and_item():
    assert load("a: |\n  # c\nb: 2\n") == {"a": "# c\n", "b": 2}
    assert load("- |\n  # c\n- x\n") == ["# c\n", "x"]


def test_dump_multiline_scalar_leading_indent_roundtrips_and_pyyaml_accepts():
    for value in ["  indented\nline\n", "line1\nline2", "line1\nline2\n\n"]:
        data = {"a": {"b": value}}
        text = dump(data)
        assert _reference_safe_load(text) == data, (value, text)
        assert load(text) == data, (value, text)


def test_nested_empty_and_comment_block_scalars_keep_siblings():
    cases = [
        "top:\n  a: |\n  b: 2\n",
        "top:\n  a: |\n  # c\n  b: 2\n",
        "top:\n  a: |\n    # c\n  b: 2\n",
    ]
    for source in cases:
        parsed = load(source)
        assert parsed == _reference_safe_load(source), source


def test_nested_sequence_empty_block_scalar_keeps_next_item():
    cases = [
        "top:\n  - |\n  - y\n",
        "top:\n  - |\n  # c\n  - y\n",
        "top:\n  - |\n    # c\n  - y\n",
    ]
    for source in cases:
        parsed = load(source)
        assert parsed == _reference_safe_load(source), source


def test_own_line_nested_block_scalars_keep_siblings_and_indent():
    cases = [
        "top:\n  a:\n    |\n  b: 2\n",
        "top:\n  a:\n    |2\n  b: 2\n",
        "top:\n  a:\n    |2\n      x\n  b: 2\n",
        "top:\n  a:\n    |\n  # c\n  b: 2\n",
        "top:\n  a:\n    |\n    # c\n  b: 2\n",
        "top:\n  -\n    |2\n      x\n  - y\n",
        "a:\n  b:\n    c:\n      |2\n        x\n    d: 2\n",
    ]
    for source in cases:
        assert load(source) == _reference_safe_load(source), source


def test_compact_sequence_mapping_multiline_spacing_both_oracles():
    cases = [
        "-   a: |2\n      x\n    b: 2\n",
        "-   a: |\n    b: 2\n",
        "-   a:\n      |2\n        x\n    b: 2\n",
        "-   a:\n      |\n        x\n    b: 2\n",
    ]
    for source in cases:
        parsed = load(source)
        assert parsed == _reference_safe_load(source), source


def test_nested_sequence_mapping_empty_block_scalar_keeps_siblings():
    cases = [
        "top:\n  - a: |\n    b: 2\n",
        "top:\n  - a: |\n    # c\n    b: 2\n",
        "top:\n  - a: |\n      # c\n    b: 2\n",
    ]
    for source in cases:
        assert load(source) == _reference_safe_load(source), source


def test_multiline_dump_whitespace_edge_cases_both_oracles():
    for value in ["\n", "x\ny\n  \n", "\tfoo\nbar\n", " \n", "\n\n"]:
        data = {"a": {"b": value}}
        text = dump(data)
        assert _reference_safe_load(text) == data, (value, text)
        assert load(text) == data, (value, text)


def test_compact_sequence_mapping_multiline_roundtrip_both_oracles():
    data = [{"a": "  x\ny\n"}]
    text = dump(data)
    assert _reference_safe_load(text) == data
    assert load(text) == data


def test_explicit_block_scalar_indicator_in_compact_sequence_mapping():
    source = "- a: |2\n      x\n    y\n"
    assert load(source) == [{"a": "  x\ny\n"}]
    assert _reference_safe_load(source) == load(source)


def test_keep_chomp_all_blank_block_scalar_matches_reference():
    assert load("a: |+\n  \n  \n") == {"a": "\n\n"}
    assert load("a: |+\n  \n  \n") == _reference_safe_load("a: |+\n  \n  \n")


def test_folded_block_scalar_blank_and_indented_lines_match_reference():
    cases = [
        "a: >\n  x\n  y\n",
        "a: >\n  x\n\n  y\n",
        "a: >\n  x\n    y\n",
        "a: >\n  x\n    \n  y\n",
        "a: >+\n  x\n    \n",
        "a: >\n  \n  x\n",
    ]
    for source in cases:
        assert load(source) == _reference_safe_load(source), source


def test_folded_keep_all_blank_matches_reference():
    for source in ["a: >+\n\n", "a: >+\n  \n  \n"]:
        assert load(source) == _reference_safe_load(source), source


def test_invalid_block_scalar_headers_raise_yaml_error():
    for source in [
        "a: |#comment\n  x\n",
        "a: |foo\n  x\n",
        "a: |--\n  x\n",
        "a: >|\n  x\n",
        "a: |0\n  x\n",
        "a: | 2\n    x\n",
        "- |foo\n  x\n",
        "|foo\n  x\n",
    ]:
        with pytest.raises(YAMLError):
            load(source)


def test_block_scalar_tab_whitespace_lines_and_shallow_comment_match_reference():
    cases = [
        "a: |\n \t \n  x\n",
        "a: |\n  \t  \n  x\n",
        "a: |\n  \n #c\n",
    ]
    for source in cases:
        assert load(source) == _reference_safe_load(source), source


def test_root_block_scalar_explicit_and_marker_indent_match_reference():
    cases = [
        "|2\n  x\n",
        "|1\n x\n",
        ">2\n  a\n  b\n",
        "|2-\n  x\n",
        "|+2\n  x\n",
        "---\n|2\n  x\n",
    ]
    for source in cases:
        assert load(source) == _reference_safe_load(source), source


def test_root_block_scalar_unindented_and_comment_lines_match_reference():
    for source in ["|\n#comment\n", "---\n|\n#comment\n"]:
        assert load(source) == _reference_safe_load(source), source
    # PyYAML rejects an unindented plain scalar after a root block-scalar
    # indicator.  The subset returns an empty first document without treating
    # that line as scalar content.
    assert load("|\nfoo\n") == ""


def test_aligned_indicator_own_line_block_scalars_match_reference():
    cases = [
        "a:\n  b:\n  |\n    x\n  c: 1\n",
        "a:\n  b:\n  |2\n    x\n  c: 1\n",
        "a:\n  b:\n  >\n    x\n    y\n  c: 1\n",
        "a:\n  b:\n  |\n  # c\n  c: 1\n",
        "a:\n  -\n  |\n    x\n  - y\n",
        "a:\n  -\n  |2\n    x\n  - y\n",
        "a:\n  b:\n    c:\n    |2\n      x\n  d: 1\n",
    ]
    for source in cases:
        assert load(source) == _reference_safe_load(source), source
