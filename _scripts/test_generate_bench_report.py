"""Tests for benchmark pairing logic in generate_bench_report.py."""

import importlib.util
from pathlib import Path

_SCRIPT = Path(__file__).resolve().with_name("generate_bench_report.py")
_SPEC = importlib.util.spec_from_file_location("generate_bench_report", _SCRIPT)
assert _SPEC and _SPEC.loader
gbr = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(gbr)


def _entry(method, is_zerodep, pairing_id=None):
    return {
        "method": method,
        "is_zerodep": is_zerodep,
        "label": "PyYAML",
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
