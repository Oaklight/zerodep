"""Tests for benchmark pairing logic in generate_bench_report.py."""

import importlib.util
from pathlib import Path

_SCRIPT = Path(__file__).resolve().with_name("generate_bench_report.py")
_SPEC = importlib.util.spec_from_file_location("generate_bench_report", _SCRIPT)
assert _SPEC and _SPEC.loader
gbr = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(gbr)


def _entry(method, is_zerodep, pairing_id=None, label="PyYAML"):
    return {
        "method": method,
        "is_zerodep": is_zerodep,
        "label": label,
        "pairing_id": pairing_id,
        "mean": 1.0,
        "ops": 1.0,
        "stddev": 0.1,
        "min": 0.9,
        "max": 1.1,
        "rounds": 100,
        "p95": 1.05,
        "cv": 10.0,
    }


def test_pairs_matching_zerodep_and_reference():
    zd = [_entry("test_encode_small_zerodep", True)]
    ref = [_entry("test_encode_small_pyyaml", False)]
    pairs, standalone = [], []
    gbr._pair_op_entries("encode_small", zd, ref, pairs, standalone)
    assert len(pairs) == 1
    assert not standalone


def test_suffix_mismatch_produces_standalone_not_drop():
    zd = [_entry("test_encode_small_zerodep[5nodes]", True)]
    ref = [_entry("test_encode_small_pyyaml[50nodes]", False)]
    pairs, standalone = [], []
    gbr._pair_op_entries("encode_small", zd, ref, pairs, standalone)
    assert pairs == []
    assert len(standalone) == 2


def test_pairing_id_breaks_tie():
    zd = [_entry("test_encode_a_zerodep", True, pairing_id="encode_small_zd")]
    ref = [
        _entry("test_encode_a_pyyaml", False, pairing_id="encode_small_zd"),
        _entry("test_encode_b_pyyaml", False, pairing_id="encode_large"),
    ]
    pairs, standalone = [], []
    gbr._pair_op_entries("encode", zd, ref, pairs, standalone)
    # only the ref with matching pairing_id should pair
    assert len(pairs) == 1
    assert pairs[0]["ref_label"] == "PyYAML"


def test_suffix_normalisation_and_alias():
    assert (
        gbr._normalize_param_suffix(gbr._param_suffix("test_foo[50NODES]"))
        == "[50nodes]"
    )
    assert (
        gbr._normalize_param_suffix(gbr._param_suffix("test_foo[50nodes-bar]"))
        == "[50nodes-bar]"
    )


def test_module_alias_resolution():
    assert gbr._resolve_module_alias("search") == "sparse_search"
    assert gbr._resolve_module_alias("jsonc") == "jsonx"
    assert gbr._resolve_module_alias("http") == "httpclient"
    assert gbr._resolve_module_alias("httpclient") == "httpclient"


def test_reference_alias_prevents_cross_operation_pairs():
    """soup scale curve must pair each operation with its own reference.

    bs4 is the benchmark alias for beautifulsoup4. Without the alias the
    pairing key for every bs4 reference collapses to the parametrize suffix,
    so each zerodep operation pairs with all three references.
    """
    zd = [
        _entry("test_parse_find_zerodep[5nodes]", True),
        _entry("test_serialize_zerodep[5nodes]", True),
        _entry("test_css_select_zerodep[5nodes]", True),
    ]
    ref = [
        _entry("test_parse_find_bs4[5nodes]", False, label="beautifulsoup4"),
        _entry("test_serialize_bs4[5nodes]", False, label="beautifulsoup4"),
        _entry("test_css_select_bs4[5nodes]", False, label="beautifulsoup4"),
    ]
    pairs, standalone = [], []
    gbr._pair_op_entries("Scale Curve", zd, ref, pairs, standalone)
    assert len(pairs) == 3
    assert not standalone
    assert {(p["zd_variant"], p["ref_label"]) for p in pairs} == {
        ("parse_find_zerodep[5nodes]", "beautifulsoup4"),
        ("serialize_zerodep[5nodes]", "beautifulsoup4"),
        ("css_select_zerodep[5nodes]", "beautifulsoup4"),
    }


def test_reference_alias_keeps_parse_encode_pairs_separate():
    """multipart parse references must not pair with encode/round-trip."""
    zd = [
        _entry("test_parse_zerodep[100B]", True),
        _entry("test_encode_zerodep[100B]", True),
        _entry("test_roundtrip_zerodep[100B]", True),
    ]
    ref = [_entry("test_parse_python_multipart[100B]", False, label="python-multipart")]
    pairs, standalone = [], []
    gbr._pair_op_entries("Scale Curve", zd, ref, pairs, standalone)
    assert len(pairs) == 1
    assert pairs[0]["zd_variant"] == "parse_zerodep[100B]"
    assert pairs[0]["ref_label"] == "python-multipart"
    assert len(standalone) == 2


def test_reference_alias_keeps_png_encode_decode_separate():
    """png encode must not pair with the pillow decode reference."""
    zd = [
        _entry("test_zerodep_encode", True),
        _entry("test_zerodep_decode", True),
    ]
    ref = [
        _entry("test_pillow_encode", False, label="Pillow"),
        _entry("test_pillow_decode", False, label="Pillow"),
    ]
    pairs, standalone = [], []
    gbr._pair_op_entries("Matrix Round Trip", zd, ref, pairs, standalone)
    assert len(pairs) == 2
    assert not standalone
    assert {(p["zd_variant"], p["ref_label"]) for p in pairs} == {
        ("zerodep_encode", "Pillow"),
        ("zerodep_decode", "Pillow"),
    }


def test_reference_alias_pairs_profiler_text_with_text():
    """profiler text/HTML outputs must not cross-pair."""
    zd = [
        _entry("test_zerodep_text", True),
        _entry("test_zerodep_html", True),
    ]
    ref = [
        _entry("test_pyinstrument_text", False, label="pyinstrument"),
        _entry("test_pyinstrument_html", False, label="pyinstrument"),
    ]
    pairs, standalone = [], []
    gbr._pair_op_entries("Output Generation", zd, ref, pairs, standalone)
    assert len(pairs) == 2
    assert not standalone
    assert {(p["zd_variant"], p["ref_label"]) for p in pairs} == {
        ("zerodep_text", "pyinstrument"),
        ("zerodep_html", "pyinstrument"),
    }


def test_reference_alias_keeps_raw_cprofile_pair():
    """The stdlib cProfile reference must remain a valid profiler pair."""
    zd = [_entry("test_zerodep", True)]
    ref = [_entry("test_raw_cprofile", False, label="cProfile (stdlib)")]
    pairs, standalone = [], []
    gbr._pair_op_entries("Profiler Overhead", zd, ref, pairs, standalone)
    assert len(pairs) == 1
    assert not standalone
    assert pairs[0]["ref_label"] == "cProfile (stdlib)"
