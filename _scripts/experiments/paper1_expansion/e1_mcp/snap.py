"""Structural-fingerprint comparator shared with the acp/httpserver/readability
E1 cohort (test/e1-remaining-semantic-audit, _scripts/experiments/e1_remaining/
remaining_worker.py:snap_generic). Reproduced locally instead of imported
across worktrees so this directory stays self-contained; semantics are
unchanged: typed structural equality, concrete class identity ignored.
"""

from __future__ import annotations

import hashlib


def snap_scalar(value):
    if value is None:
        return {"kind": "none"}
    if isinstance(value, bool):
        return {"kind": "bool", "value": value}
    if isinstance(value, int):
        return {"kind": "int", "value": value}
    if isinstance(value, float):
        return {"kind": "float", "value": value}
    if isinstance(value, str):
        encoded = value.encode("utf-8")
        out = {"kind": "str", "len": len(value), "sha256": hashlib.sha256(encoded).hexdigest()}
        if len(value) <= 4096:
            out["value"] = value
        return out
    if isinstance(value, (bytes, bytearray)):
        raw = bytes(value)
        return {"kind": "bytes", "len": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}
    return None


def snap_generic(value):
    scalar = snap_scalar(value)
    if scalar is not None:
        return scalar
    if isinstance(value, dict):
        return {
            "kind": "dict",
            "items": [[snap_generic(k), snap_generic(v)] for k, v in sorted(value.items(), key=lambda kv: repr(kv[0]))],
        }
    if isinstance(value, (list, tuple)):
        return {"kind": "list", "items": [snap_generic(v) for v in value]}
    return {"kind": "object", "type": type(value).__name__, "repr": repr(value)[:400]}


def fingerprint_hash(value) -> str:
    import json

    return hashlib.sha256(json.dumps(snap_generic(value), sort_keys=True, default=str).encode("utf-8")).hexdigest()
