"""Capture one frozen benchmark side for the remaining E1 cohort without timing."""

from __future__ import annotations

import argparse
import contextlib
import hashlib
import html.parser
import importlib.metadata
import inspect
import io
import json
import os
import random
import runpy
import shutil
import sys
import tempfile
from pathlib import Path

REV = "4e731c6b0481b6a36e74ea8baeb0343d38a2b836"
SIBLING_DEPS = {
    "acp": ("jsonrpc",),
    "qr": ("png",),
    "readability": ("soup",),
    "httpserver": ("httpclient",),
}


def sha_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def sha_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def snap_scalar(value):
    if value is None:
        return {"kind": "none"}
    if isinstance(value, bool):
        return {"kind": "bool", "value": value}
    if isinstance(value, int) and not isinstance(value, bool):
        return {"kind": "int", "value": value}
    if isinstance(value, float):
        if value != value:
            return {"kind": "float", "value": "NaN"}
        if value == float("inf"):
            return {"kind": "float", "value": "Infinity"}
        if value == float("-inf"):
            return {"kind": "float", "value": "-Infinity"}
        return {"kind": "float", "value": value}
    if isinstance(value, str):
        encoded = value.encode("utf-8")
        out = {
            "kind": "str",
            "len": len(value),
            "sha256": hashlib.sha256(encoded).hexdigest(),
        }
        if len(value) <= 4096:
            out["value"] = value
        else:
            out["prefix"] = value[:160]
            out["suffix"] = value[-160:]
        return out
    if isinstance(value, (bytes, bytearray, memoryview)):
        raw = bytes(value)
        out = {
            "kind": "bytes",
            "len": len(raw),
            "sha256": hashlib.sha256(raw).hexdigest(),
        }
        if len(raw) <= 1024:
            out["hex"] = raw.hex()
        else:
            out["prefix_hex"] = raw[:64].hex()
            out["suffix_hex"] = raw[-64:].hex()
        return out
    return None


def snap_generic(value):
    scalar = snap_scalar(value)
    if scalar is not None:
        return scalar
    if isinstance(value, dict):
        return {
            "kind": "dict",
            "items": [
                [snap_generic(k), snap_generic(v)]
                for k, v in sorted(value.items(), key=lambda kv: repr(kv[0]))
            ],
        }
    if isinstance(value, (list, tuple, set, frozenset)):
        return {"kind": "list", "items": [snap_generic(v) for v in value]}
    return {
        "kind": "object",
        "type": type(value).__name__,
        "module": type(value).__module__,
        "repr": repr(value)[:800],
    }


def _snap_png_image(value):
    if hasattr(value, "width") and hasattr(value, "height") and hasattr(value, "mode"):
        if hasattr(value, "data") and isinstance(
            getattr(value, "data"), (bytes, bytearray)
        ):
            data = bytes(value.data)
            return {
                "kind": "image",
                "width": value.width,
                "height": value.height,
                "mode": value.mode,
                "bit_depth": getattr(value, "bit_depth", 8),
                "metadata": snap_generic(getattr(value, "metadata", None)),
                "pixels_len": len(data),
                "pixels_sha256": sha_bytes(data),
            }
        if hasattr(value, "tobytes"):
            try:
                data = value.tobytes()
                return {
                    "kind": "image",
                    "width": value.width,
                    "height": value.height,
                    "mode": value.mode,
                    "bit_depth": 8,
                    "metadata": {"kind": "none"},
                    "pixels_len": len(data),
                    "pixels_sha256": sha_bytes(data),
                }
            except Exception as exc:
                return {"kind": "image", "error": [type(exc).__qualname__, str(exc)]}
    return None


def snap_png(value, suite, node):
    img = _snap_png_image(value)
    if img is not None:
        return img
    if isinstance(value, (bytes, bytearray, memoryview)):
        raw = bytes(value)
        out = {"kind": "bytes", "len": len(raw), "sha256": sha_bytes(raw)}
        if "Encode" in node:
            fmt = "bmp" if "Bmp" in node else "png"
            try:
                if "test_zerodep" in node:
                    decoder = suite.get("decode_bmp" if fmt == "bmp" else "decode_png")
                    img = decoder(raw)
                else:
                    PIL = suite.get("PIL_Image")
                    pil = PIL.open(io.BytesIO(raw))
                    pil.load()
                    img = pil
                out["decoded"] = _snap_png_image(img)
            except Exception as exc:
                out["decode_error"] = [type(exc).__qualname__, str(exc)[:300]]
        return out
    return snap_generic(value)


def _qr_zerodep(value):
    try:
        size = value.get_size()
        rows = [
            "".join("1" if value.get_module(x, y) else "0" for x in range(size))
            for y in range(size)
        ]
        ecc = value.get_error_correction_level()
        ordinal = getattr(ecc, "ordinal", None)
        ecc_name = {0: "LOW", 1: "MEDIUM", 2: "QUARTILE", 3: "HIGH"}.get(
            ordinal, str(getattr(ecc, "name", ecc))
        )
        return {
            "kind": "qr",
            "library": "zerodep",
            "version": value.get_version(),
            "size": size,
            "ecc": ecc_name,
            "mask": value.get_mask(),
            "matrix_sha256": sha_text("\n".join(rows)),
            "matrix_rows": rows,
        }
    except Exception:
        return None


def _qr_qrcode(value):
    try:
        # qrcode.QRCode keeps modules including the quiet zone; strip the
        # configured border so the symbol matrix is compared to zerodep's.
        qr = value
        border = getattr(qr, "border", 4)
        matrix = qr.get_matrix()
        core = [
            row[border : len(row) - border]
            for row in matrix[border : len(matrix) - border]
        ]
        rows = ["".join("1" if cell else "0" for cell in row) for row in core]
        ecc = getattr(qr, "error_correction", None)
        # qrcode constants map: L=1, M=0, Q=3, H=2.
        ecc_name = {1: "LOW", 0: "MEDIUM", 3: "QUARTILE", 2: "HIGH"}.get(ecc, str(ecc))
        return {
            "kind": "qr",
            "library": "qrcode",
            "version": getattr(qr, "version", None),
            "size": len(core),
            "ecc": ecc_name,
            "mask": getattr(qr, "mask_pattern", None),
            "matrix_sha256": sha_text("\n".join(rows)),
            "matrix_rows": rows,
        }
    except Exception:
        return None


def snap_qr(value):
    for fn in (_qr_zerodep, _qr_qrcode):
        result = fn(value)
        if result is not None:
            return result
    return snap_generic(value)


def _proto_map_value(value):
    if hasattr(value, "ListFields"):
        return _proto_public(value)
    return value


def _proto_public(value):
    if hasattr(value, "ListFields") and callable(value.ListFields):
        out = {}
        for fd, val in value.ListFields():
            mt = getattr(fd, "message_type", None)
            repeated = bool(getattr(fd, "is_repeated", False))
            if mt is not None:
                try:
                    is_map = bool(mt.GetOptions().map_entry)
                except Exception:
                    is_map = False
                if is_map:
                    items = val.items() if hasattr(val, "items") else []
                    out[fd.name] = {str(k): _proto_map_value(v) for k, v in items}
                elif repeated:
                    out[fd.name] = [_proto_public(v) for v in val]
                else:
                    out[fd.name] = _proto_public(val)
            elif repeated:
                out[fd.name] = list(val)
            else:
                out[fd.name] = val
        return out
    if isinstance(value, dict):
        return value
    if hasattr(value, "items") and callable(value.items):
        return {str(k): _proto_public(v) for k, v in value.items()}
    if hasattr(value, "to_dict") and callable(value.to_dict):
        return value.to_dict()
    return None


def snap_protobuf(value):
    fields = _proto_public(value)
    if fields is not None:
        return {"kind": "protobuf", "fields": snap_generic(fields)}
    return snap_generic(value)


def _part_public(value):
    if hasattr(value, "name") and hasattr(value, "data"):
        return {
            "name": value.name,
            "filename": value.filename,
            "content_type": value.content_type,
            "data": snap_generic(bytes(value.data)),
            "headers": snap_generic(dict(value.headers)),
        }
    if isinstance(value, dict) and "data" in value:
        headers = {str(k).lower(): str(v) for k, v in value.get("headers", {}).items()}
        disp = headers.get("content-disposition", "")
        name = None
        filename = None
        for piece in disp.split(";")[1:]:
            piece = piece.strip()
            if piece.startswith("name="):
                name = piece.split("=", 1)[1].strip('"')
            elif piece.startswith("filename="):
                filename = piece.split("=", 1)[1].strip('"')
        ctype = headers.get("content-type", "")
        return {
            "name": name,
            "filename": filename,
            "content_type": ctype,
            "data": snap_generic(bytes(value["data"])),
            "headers": snap_generic(headers),
        }
    return None


def snap_multipart(value):
    if isinstance(value, (list, tuple)):
        parts = []
        for item in value:
            part = _part_public(item)
            parts.append(part if part is not None else snap_generic(item))
        return {"kind": "parts", "items": parts}
    return snap_generic(value)


def _soup_attr_value(value):
    if isinstance(value, (list, tuple)):
        return [str(v) for v in value]
    return str(value)


def _soup_tag_signature(tag, depth=0):
    if depth > 8:
        return {"kind": "depth_limit"}
    if isinstance(tag, str):
        return {"kind": "text", "value": tag}
    name = getattr(tag, "name", None)
    if name is None:
        return {"kind": "node", "type": type(tag).__name__, "value": str(tag)}
    attrs = getattr(tag, "attrs", {}) or {}
    norm_attrs = {
        str(k).lower(): _soup_attr_value(v)
        for k, v in sorted(attrs.items(), key=lambda kv: str(kv[0]).lower())
    }
    children = []
    raw_children = getattr(tag, "children", []) or []
    for child in raw_children:
        if isinstance(child, str):
            children.append({"kind": "text", "value": child})
        elif hasattr(child, "name") or hasattr(child, "attrs"):
            children.append(_soup_tag_signature(child, depth + 1))
        else:
            children.append({"kind": "text", "value": str(child)})
    return {"kind": "tag", "name": name, "attrs": norm_attrs, "children": children}


def _soup_tag_medium_signature(tag):
    # A compact but content-bearing signature for large matched lists.
    if isinstance(tag, str):
        return {"kind": "text", "value": tag}
    name = getattr(tag, "name", None)
    attrs = getattr(tag, "attrs", {}) or {}
    norm_attrs = {
        str(k).lower(): _soup_attr_value(v)
        for k, v in sorted(attrs.items(), key=lambda kv: str(kv[0]).lower())
    }
    if name is None:
        return {"kind": "node", "type": type(tag).__name__, "value": str(tag)[:500]}
    children = []
    for child in getattr(tag, "children", []) or []:
        if isinstance(child, str):
            children.append({"kind": "text", "value": child})
        elif hasattr(child, "name") or hasattr(child, "attrs"):
            children.append(_soup_tag_signature(child, 1))
        else:
            children.append({"kind": "text", "value": str(child)})
    return {"kind": "tag", "name": name, "attrs": norm_attrs, "children": children}


def _soup_signature_hash(signature):
    raw = json.dumps(
        signature, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    )
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def _soup_element_sig(item):
    if isinstance(item, str):
        return {"kind": "text", "value": item}
    if hasattr(item, "name") or hasattr(item, "attrs"):
        return _soup_tag_signature(item)
    return {"kind": "other", "type": type(item).__name__, "repr": repr(item)[:300]}


def _soup_collection_summary(value, depth=0):
    h = hashlib.sha256()
    sample = []
    count = 0
    for item in value:
        if isinstance(item, (list, tuple)):
            inner = _soup_collection_summary(item, depth + 1)
            # Hash nested collections by their full recursive digest; retain a
            # compact sample so wide query results do not bloat raw records.
            sig = {
                "kind": "tag_list_nested",
                "count": inner["count"],
                "signature_sha256": inner["signature_sha256"],
                "sample": inner["sample"],
            }
        else:
            sig = _soup_element_sig(item)
        raw = json.dumps(
            sig, ensure_ascii=False, sort_keys=True, separators=(",", ":")
        ).encode("utf-8")
        h.update(len(raw).to_bytes(8, "big"))
        h.update(raw)
        if count < 3:
            sample.append(sig)
        count += 1
    return {
        "kind": "tag_list",
        "count": count,
        "signature_sha256": h.hexdigest(),
        "sample": sample,
    }


def snap_soup(value):
    if value is None:
        return {"kind": "none"}
    if isinstance(value, str):
        return snap_scalar(value)
    if isinstance(value, (list, tuple)):
        return _soup_collection_summary(value)
    if hasattr(value, "name") and hasattr(value, "attrs"):
        sig = _soup_tag_signature(value)
        return {
            "kind": "tag",
            "name": sig.get("name"),
            "signature_sha256": _soup_signature_hash(sig),
            "sample": sig,
        }
    return snap_generic(value)


def snap_aes(value):
    return snap_generic(value)


def snap_ratelimit(value):
    if value is None:
        return {"kind": "none"}
    if hasattr(value, "allowed"):
        return {
            "kind": "ratelimit_decision",
            "allowed": bool(value.allowed),
            "limit": snap_generic(getattr(value, "limit", None)),
            "remaining": snap_generic(getattr(value, "remaining", None)),
        }
    return snap_generic(value)


def snap_jsonrpc(value):
    if isinstance(value, str):
        try:
            parsed = json.loads(value)
        except Exception:
            return {"kind": "jsonrpc_unparsed", "text": snap_scalar(value)}
        return {"kind": "jsonrpc_json", "parsed": snap_generic(parsed)}
    if isinstance(value, (list, tuple)) and all(isinstance(v, str) for v in value):
        parsed = []
        for item in value:
            try:
                parsed.append(snap_generic(json.loads(item)))
            except Exception:
                parsed.append(snap_scalar(item))
        return {"kind": "jsonrpc_batch", "items": parsed}
    return snap_generic(value)


def _response_summary(value):
    status = getattr(value, "status_code", None)
    if status is None:
        return None
    content = getattr(value, "content", None)
    headers = getattr(value, "headers", None)
    data = None
    if content is not None:
        try:
            data = bytes(content)
        except Exception:
            data = None
    out = {
        "kind": "http_response",
        "status_code": status,
        "content_len": len(data) if data is not None else None,
        "content_sha256": sha_bytes(data) if data is not None else None,
    }
    if data is not None and len(data) <= 2048:
        try:
            out["json"] = snap_generic(json.loads(data))
        except Exception:
            out["text"] = snap_scalar(data.decode("utf-8", errors="replace"))
    elif data is not None:
        try:
            out["json"] = snap_generic(json.loads(data))
        except Exception:
            out["prefix"] = data[:80].decode("utf-8", errors="replace")
    if headers is not None:
        try:
            items = dict(headers)
        except Exception:
            items = {}
        out["headers"] = snap_generic(
            {
                str(k).lower(): str(v)
                for k, v in items.items()
                if str(k).lower() in {"content-type", "content-encoding"}
            }
        )
    return out


def snap_http(value):
    if isinstance(value, (list, tuple)):
        return {"kind": "list", "items": [snap_http(v) for v in value]}
    resp = _response_summary(value)
    if resp is not None:
        return resp
    return snap_generic(value)


def snap_runner(value):
    if hasattr(value, "returncode") and (
        hasattr(value, "stdout") or hasattr(value, "stderr")
    ):
        return {
            "kind": "run_result",
            "returncode": getattr(value, "returncode", None),
            "stdout": snap_scalar(str(getattr(value, "stdout", ""))),
            "stderr": snap_scalar(str(getattr(value, "stderr", ""))),
        }
    if hasattr(value, "exit_code") and hasattr(value, "stdout"):
        return {
            "kind": "run_result",
            "returncode": getattr(value, "exit_code", None),
            "stdout": snap_scalar(str(value.stdout)),
            "stderr": snap_scalar(str(getattr(value, "stderr", ""))),
        }
    return snap_generic(value)


def snap_useragent(value):
    if value is None:
        return {"kind": "none"}
    if hasattr(value, "text") and hasattr(value, "headers"):
        try:
            headers = value.headers.get()
        except Exception:
            headers = {}
        return {
            "kind": "useragent",
            "text": snap_scalar(str(value.text)),
            "headers": snap_generic(
                {str(k).lower(): str(v) for k, v in dict(headers).items()}
            ),
            "headers_type": type(value.headers).__name__,
            "browser": getattr(value, "browser", None),
            "platform": getattr(value, "platform", None),
            "version": snap_generic(getattr(value, "version", None)),
        }
    if hasattr(value, "user_agent") or hasattr(value, "ua"):
        text = getattr(value, "user_agent", None) or getattr(value, "ua", None)
        headers = None
        if hasattr(value, "headers"):
            h = value.headers
            headers = h.get() if hasattr(h, "get") and callable(h.get) else h
        return {
            "kind": "useragent",
            "text": snap_scalar(str(text)),
            "headers": snap_generic(
                {str(k).lower(): str(v) for k, v in dict(headers or {}).items()}
            )
            if headers is not None
            else {"kind": "none"},
            "headers_type": type(getattr(value, "headers", None)).__name__,
            "browser": getattr(value, "browser", None),
            "platform": getattr(value, "platform", None),
            "version": snap_generic(getattr(value, "version", None)),
        }
    if isinstance(value, dict):
        return {
            "kind": "headers",
            "items": snap_generic({str(k).lower(): str(v) for k, v in value.items()}),
        }
    return snap_generic(value)


def snap_scheduler(value):
    if value is None:
        return {"kind": "none"}
    return snap_generic(value)


def snap_profiler(value):
    if value is None:
        return {"kind": "none"}
    return snap_generic(value)


class _VisibleTextParser(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() in ("script", "style"):
            self.skip += 1

    def handle_endtag(self, tag):
        if tag.lower() in ("script", "style") and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def _html_visible_text(value):
    if value is None:
        return None
    parser = _VisibleTextParser()
    try:
        parser.feed(str(value))
        parser.close()
    except Exception:
        return str(value)
    return " ".join("".join(parser.parts).split())


def snap_readability(value):
    if value is None:
        return {"kind": "none"}
    if hasattr(value, "content") and hasattr(value, "title"):
        fields = {}
        for name in (
            "title",
            "content",
            "text",
            "author",
            "excerpt",
            "site_name",
            "published_time",
            "lang",
            "dir",
            "length",
            "score",
        ):
            if hasattr(value, name):
                fields[name] = snap_generic(getattr(value, name))
        content = getattr(value, "content", None)
        return {
            "kind": "readability_result",
            "fields": fields,
            "visible_text": snap_scalar(_html_visible_text(content)),
        }
    return snap_generic(value)


def snap(value, module, node, suite, extra_capture):
    if module == "png":
        return snap_png(value, suite, node)
    if module == "qr":
        return snap_qr(value)
    if module == "protobuf":
        return snap_protobuf(value)
    if module == "multipart":
        return snap_multipart(value)
    if module == "soup":
        return snap_soup(value)
    if module == "aes":
        return snap_aes(value)
    if module == "ratelimit":
        return snap_ratelimit(value)
    if module == "jsonrpc":
        return snap_jsonrpc(value)
    if module in ("httpclient", "httpserver"):
        return snap_http(value)
    if module == "runner":
        return snap_runner(value)
    if module == "useragent":
        return snap_useragent(value)
    if module == "scheduler":
        return snap_scheduler(value)
    if module == "profiler":
        return snap_profiler(value)
    if module == "readability":
        return snap_readability(value)
    if module in (
        "acp",
        "retry",
        "ratelimit",
        "websocket",
        "sparse_search",
        "toon",
        "s3",
    ):
        return snap_generic(value)
    return snap_generic(value)


def _collect_param_marks(target):
    marks = []
    fn = getattr(target, "__func__", target)
    self_obj = getattr(target, "__self__", None)
    for owner in (fn, self_obj, type(self_obj)):
        if owner is None:
            continue
        pm = getattr(owner, "pytestmark", None)
        if pm is None:
            continue
        if isinstance(pm, list):
            marks.extend(pm)
        else:
            marks.append(pm)
    return marks


def _match_mark_values(names, values, ids, suffix):
    if len(names) == 1:
        for idx, value in enumerate(values):
            ident = ids[idx] if ids and idx < len(ids) else str(value)
            if suffix is None or str(ident) == suffix or str(value) == suffix:
                return {names[0]: value}
        return None
    for idx, row in enumerate(values):
        ident = ids[idx] if ids and idx < len(ids) else str(idx)
        if suffix is None or str(ident) == suffix:
            return dict(zip(names, row))
    return None


def _params_from_mark(mark, suffix):
    if getattr(mark, "name", None) != "parametrize":
        return None
    args = getattr(mark, "args", ())
    kwargs = getattr(mark, "kwargs", {}) or {}
    if not args:
        return None
    names = [n.strip() for n in str(args[0]).split(",")]
    values = list(args[1]) if len(args) > 1 else []
    return _match_mark_values(names, values, kwargs.get("ids"), suffix)


def _suffix_param_map(suffix):
    if suffix is None or "=" not in suffix:
        return {}
    left, right = suffix.split("=", 1)
    if right.lstrip("-").isdigit():
        return {left.lower(): int(right)}
    return {left.lower(): right}


def _find_param_map(target, suffix, suite):
    for mark in _collect_param_marks(target):
        found = _params_from_mark(mark, suffix)
        if found is not None:
            return found
    return _suffix_param_map(suffix)


class FixtureResolver:
    def __init__(self, spaces):
        self.spaces = spaces
        self.cache = {}
        self.generators = []

    def _definition(self, name):
        for space in self.spaces:
            if name in space:
                return space[name]
        return None

    def resolve(self, name):
        if name in self.cache:
            return self.cache[name]
        obj = self._definition(name)
        if obj is None:
            raise TypeError(f"fixture unavailable: {name}")
        fn = getattr(obj, "__wrapped__", obj)
        if not callable(fn):
            self.cache[name] = obj
            return obj
        sig = inspect.signature(fn)
        kwargs = {}
        for pname, param in sig.parameters.items():
            if param.kind in (param.VAR_POSITIONAL, param.VAR_KEYWORD):
                continue
            if pname in ("request",):
                continue
            kwargs[pname] = self.resolve(pname)
        result = fn(**kwargs)
        if inspect.isgenerator(result):
            self.generators.append(result)
            try:
                result = next(result)
            except StopIteration as exc:
                raise TypeError(f"fixture {name} did not yield") from exc
        self.cache[name] = result
        return result

    def close(self):
        for gen in reversed(self.generators):
            try:
                next(gen)
            except Exception:
                try:
                    gen.close()
                except Exception:
                    pass


def _implementation_origin(module, stage, source_dir):
    path = stage / f"{module}.py"
    if not path.exists():
        path = source_dir / module / f"{module}.py"
    if path.exists():
        return f"git:{REV}:{module}/{module}.py sha256:{sha_bytes(path.read_bytes())}"
    return None


def _reference_version(reference):
    try:
        dist = importlib.metadata.distribution(reference)
        return f"{dist.metadata['Name']}=={dist.version}"
    except Exception:
        return None


def _prepare_urandom():
    # AES and multipart benchmarks generate fixtures with os.urandom at module
    # import time. Use an identical deterministic stream for both fresh replay
    # processes so the comparison is over the benchmarked operation, not over
    # independent random draws. This is a replay control, not a historical input.
    counter = {"value": 0}

    def deterministic_urandom(n):
        chunks = []
        needed = int(n)
        while needed > 0:
            block = hashlib.sha256(
                f"e1-remaining-4e731c6:{counter['value']}".encode()
            ).digest()
            counter["value"] += 1
            take = min(needed, len(block))
            chunks.append(block[:take])
            needed -= take
        return b"".join(chunks)

    os.urandom = deterministic_urandom  # type: ignore[assignment]


def _probe_extra_stage(module, suite, extra_capture, node=""):
    if module == "acp" and "TestSerializeMedium" in node:
        # The historical benchmark discards both serialized structures. Wrap
        # the public calls to capture their outputs without altering the
        # benchmark method or timed callable.
        zd_fn = suite.get("_zd_serialize_medium")
        zd_globals = getattr(zd_fn, "__globals__", suite)
        zd_to_dict = zd_globals.get("to_dict") or suite.get("to_dict")
        if callable(zd_to_dict):

            def wrapped_to_dict(*args, **kwargs):
                result = zd_to_dict(*args, **kwargs)
                extra_capture.append(
                    {"kind": "acp_zd_serialized", "value": snap_generic(result)}
                )
                return result

            zd_globals["to_dict"] = wrapped_to_dict
            suite["to_dict"] = wrapped_to_dict
        for name in ("REF_MEDIUM_PROMPT", "REF_MEDIUM_INIT"):
            obj = suite.get(name)
            cls = type(obj) if obj is not None else None
            if cls is None or getattr(cls, "_e1_capture_wrapped", False):
                continue
            orig = cls.model_dump

            def make_model_dump(original):
                def wrapped_model_dump(self, *args, **kwargs):
                    result = original(self, *args, **kwargs)
                    extra_capture.append(
                        {"kind": "acp_ref_serialized", "value": snap_generic(result)}
                    )
                    return result

                return wrapped_model_dump

            cls.model_dump = make_model_dump(orig)
            cls._e1_capture_wrapped = True
        return
    # Readability wrappers discard their result. Capture the underlying
    # extraction output without altering the benchmark method/call signature.
    if module != "readability":
        return
    fn = suite.get("_zd_extract")
    ref_fn = suite.get("_ref_extract")
    if fn is not None:
        g = fn.__globals__
        orig = g.get("extract")
        if callable(orig):

            def wrapped_extract(*args, **kwargs):
                result = orig(*args, **kwargs)
                extra_capture.append(snap_readability(result))
                return result

            g["extract"] = wrapped_extract
    if ref_fn is not None:
        g = ref_fn.__globals__
        orig_doc = g.get("_RefDocument")
        if orig_doc is not None:

            class _RefDocumentCapture:
                def __init__(self, *args, **kwargs):
                    self._doc = orig_doc(*args, **kwargs)

                def summary(self):
                    result = self._doc.summary()
                    html = str(result) if result is not None else None
                    extra_capture.append(
                        {
                            "kind": "reference_summary",
                            "html": snap_scalar(html)
                            if html is not None
                            else {"kind": "none"},
                            "visible_text": snap_scalar(_html_visible_text(html))
                            if html is not None
                            else {"kind": "none"},
                        }
                    )
                    return result

                def __getattr__(self, name):
                    return getattr(self._doc, name)

            g["_RefDocument"] = _RefDocumentCapture


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("module")
    ap.add_argument("source_dir", type=Path)
    ap.add_argument("node")
    ap.add_argument("reference")
    a = ap.parse_args()
    if not sys.flags.isolated:
        raise SystemExit("run with -I")
    if a.module in ("aes", "multipart", "httpclient", "httpserver"):
        _prepare_urandom()
        random.seed(0)
    elif a.module == "useragent":
        random.seed(0)
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        stage = root / a.module
        source_mod = a.source_dir / a.module
        shutil.copytree(source_mod, stage, dirs_exist_ok=True)
        for dep in SIBLING_DEPS.get(a.module, ()):
            src = a.source_dir / dep
            if src.exists():
                shutil.copytree(src, root / dep, dirs_exist_ok=True)
        sys.path.insert(0, str(stage))
        spaces = []
        conftest_path = stage / "conftest.py"
        if conftest_path.exists():
            try:
                conftest_ns = runpy.run_path(str(conftest_path))
                spaces.append(conftest_ns)
            except BaseException:
                pass
        try:
            suite = runpy.run_path(str(stage / f"test_{a.module}_benchmark.py"))
        except BaseException as exc:
            print(
                json.dumps(
                    {
                        "node": a.node,
                        "load_error": [type(exc).__qualname__, str(exc)[:800]],
                        "reference_version": _reference_version(a.reference),
                        "implementation_origin": _implementation_origin(
                            a.module, stage, a.source_dir
                        ),
                    }
                )
            )
            return
        spaces.append(suite)
        resolver = FixtureResolver(spaces)
        _, cls_name, method = a.node.split("::")
        obj = suite[cls_name]()
        if "[" in method:
            method_base, suffix = method.split("[", 1)
            suffix = suffix.rsplit("]", 1)[0]
        else:
            method_base, suffix = method, None
        target = getattr(obj, method_base)
        param_map = _find_param_map(target, suffix, suite)
        sig = inspect.signature(target)
        extra_capture = []
        _probe_extra_stage(a.module, suite, extra_capture, a.node)
        calls = []
        stdout, stderr = io.StringIO(), io.StringIO()
        err = None

        def fake_benchmark(fn, *args, **kwargs):
            before = snap_generic({"args": args, "kwargs": kwargs})
            out = fn(*args, **kwargs)
            after = snap_generic({"args": args, "kwargs": kwargs})
            calls.append(
                {
                    "before": before,
                    "after": after,
                    "out": snap(out, a.module, a.node, suite, extra_capture),
                    "out_type": type(out).__name__,
                    "callable_file": getattr(
                        getattr(fn, "__code__", None), "co_filename", None
                    ),
                    "entry": getattr(fn, "__qualname__", None),
                    "extra_capture": extra_capture[:],
                }
            )
            extra_capture.clear()
            return out

        try:
            kwargs = {}
            for pname, param in sig.parameters.items():
                if pname == "benchmark":
                    continue
                if pname in param_map:
                    kwargs[pname] = param_map[pname]
                else:
                    kwargs[pname] = resolver.resolve(pname)
            call_kwargs = dict(kwargs)
            if "benchmark" in sig.parameters:
                call_kwargs["benchmark"] = fake_benchmark
                call_pos = ()
            else:
                call_pos = (fake_benchmark,)
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                target(*call_pos, **call_kwargs)
        except BaseException as exc:
            err = [type(exc).__qualname__, str(exc)[:1000]]
        finally:
            resolver.close()
        result = {
            "node": a.node,
            "module": a.module,
            "exception": err,
            "stdout": stdout.getvalue(),
            "stderr": stderr.getvalue(),
            "calls": calls,
            "reference_version": _reference_version(a.reference),
            "implementation_origin": _implementation_origin(
                a.module, stage, a.source_dir
            ),
        }
        print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()

# ruff: noqa: E501
