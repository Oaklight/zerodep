"""Replay the 204 unverified E1 remaining pairs with declared contracts."""

import argparse
import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

CONTRACTS = {
    "acp": (
        "acp-serialized-object-v1",
        "Typed structural equality of serialized protocol objects; concrete model class identity ignored. For TestSerializeMedium, the benchmark discards results, so the same public to_dict/model_dump calls are captured without changing the timed callable.",
    ),
    "aes": (
        "aes-exact-bytes-v1",
        "Exact ciphertext/plaintext bytes for the frozen AES operation, with an identical deterministic os.urandom replay control on both sides (recorded, not historical randomness).",
    ),
    "jsonrpc": (
        "jsonrpc-parsed-response-v1",
        "Typed parsed JSON/JSON-RPC response trees for the frozen request inputs; raw serialized strings retained in observations.",
    ),
    "multipart": (
        "multipart-ordered-parts-v1",
        "Ordered parsed part fields (name, filename, content_type, data, headers) for the frozen request bodies; no type coercion.",
    ),
    "png": (
        "png-decoded-image-semantics-v1",
        "Decoded image width/height/mode/bit-depth/metadata plus exact decoded pixel digest when the call returns or encodes an image; encoded byte digests retained without treating encoding choices as pixel differences.",
    ),
    "qr": (
        "qr-matrix-equivalence-v1",
        "Exact QR symbol matrix digest, version, size and requested/reported error-correction level for the frozen payloads; mask/library metadata retained without normalization.",
    ),
    "protobuf": (
        "protobuf-wire-and-fields-v1",
        "Exact encoded wire bytes and typed decoded field maps for the frozen messages.",
    ),
    "ratelimit": (
        "ratelimit-admission-decision-v1",
        "Boolean admission decision of one untimed acquire call on the fresh frozen limiter; multi-iteration stateful acceptance rates are not inferred.",
    ),
    "retry": (
        "retry-exact-return-v1",
        "Typed return value of the frozen retry operation with no exception.",
    ),
    "runner": (
        "runner-command-result-v1",
        "Normalized command result (returncode, stdout, stderr); a reference library string return denotes returncode 0 and empty stderr, matching the declared sh wrapper contract.",
    ),
    "useragent": (
        "useragent-structural-header-v1",
        "Header-name set and header-format invariants (user-agent mirrors text, brand/mobile/platform syntax and requested browser/device constraints); random drawn version/platform values and concrete headers class identity excluded from equality.",
    ),
    "readability": (
        "readability-extracted-visible-text-v1",
        "Whitespace-normalized visible text of the non-script/style extracted article result, captured from the underlying extract/summary call because historical wrappers discard it; raw extracted HTML/wrapper digests retained without normalization.",
    ),
    "soup": (
        "html-tree-equivalence-v1",
        "Canonical tag/attribute/text tree signature digest for parsed selections or exact returned HTML/text bytes/strings for serialization calls.",
    ),
    "httpclient": (
        "http-response-semantics-v1",
        "HTTP status, media type, content encoding and decoded body semantics; client-identifying request headers echoed by the fixture and ephemeral localhost port are excluded, and wrappers whose historical method discards all results are completion-only without exception. Raw responses retained.",
    ),
    "httpserver": (
        "http-server-response-semantics-v1",
        "HTTP status, media type (parameters normalized), content encoding and decoded body semantics; ephemeral localhost port, transport headers and server access-log stderr are recorded but excluded; wrappers discarding all results are completion-only without exception. Raw responses retained.",
    ),
    "websocket": (
        "websocket-message-semantics-v1",
        "Exact returned text/binary message values or ordered message lists for roundtrip/burst calls; connection-setup and concurrent wrappers that return None are completion-only without exception. Local echo endpoint port retained in raw fixture args.",
    ),
    "scheduler": (
        "scheduler-completion-v1",
        "Frozen benchmark wrappers discard all timed results; contract is successful completion without exception for the same parsing/construction workload, with no output-fidelity claim.",
    ),
    "profiler": (
        "profiler-completion-v1",
        "Frozen benchmark wrappers discard profiler outputs; contract is successful completion without exception for the same workload, with no profiling-accuracy or output-fidelity claim.",
    ),
    "sparse_search": (
        "sparse-index-no-shared-contract-v1",
        "No cross-library index-object equality contract is defensible for SparseIndex versus bm25s.BM25 build outputs; observations are retained and the pair remains unverified.",
    ),
    "toon": (
        "toon-reference-missing-v1",
        "Pinned toon_format reference is not installed in the frozen replay environment; pairs are not replayable without altering the reference pin.",
    ),
    "s3": (
        "s3-service-unavailable-v1",
        "Frozen S3 benchmark requires a live S3/SeaweedFS service; no S3_TEST_ENDPOINT is set and the pinned Docker image is absent on the replay host.",
    ),
}

NO_CONSOLE_OK = {"httpserver"}


def _canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _sha_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _preview(value, limit=1000):
    text = _canonical(value)
    if len(text) <= limit:
        return text
    head = text[: limit // 2]
    tail = text[-(limit // 2) :]
    return f"{head}...<truncated {len(text) - limit} chars>...{tail}"


def _last_call(side):
    calls = side.get("calls") if isinstance(side, dict) else None
    if isinstance(calls, list) and calls and isinstance(calls[-1], dict):
        return calls[-1]
    return {}


def _out(side):
    return _last_call(side).get("out", {"kind": "none"})


def _extra(side):
    extra = _last_call(side).get("extra_capture")
    return extra if isinstance(extra, list) else []


def _desnap(value):
    if not isinstance(value, dict) or "kind" not in value:
        return value
    kind = value.get("kind")
    if kind == "none":
        return None
    if kind in ("bool", "int", "float"):
        return value.get("value")
    if kind == "str":
        if "value" in value:
            return value["value"]
        return {
            "kind": "str",
            "len": value.get("len"),
            "sha256": value.get("sha256"),
            "prefix": value.get("prefix"),
            "suffix": value.get("suffix"),
        }
    if kind == "bytes":
        if "hex" in value:
            return bytes.fromhex(value["hex"])
        return {
            "kind": "bytes",
            "len": value.get("len"),
            "sha256": value.get("sha256"),
            "prefix_hex": value.get("prefix_hex"),
            "suffix_hex": value.get("suffix_hex"),
        }
    if kind == "dict":
        out = {}
        for key_snap, val_snap in value.get("items", []):
            key = _desnap(key_snap)
            if not isinstance(key, str):
                key = _canonical(key_snap)
            out[key] = _desnap(val_snap)
        return out
    if kind == "list":
        return [_desnap(item) for item in value.get("items", [])]
    return value


def _eq_snapshot(z, r, label=""):
    if z == r:
        return "equivalent", ""
    prefix = f"{label}: " if label else ""
    return (
        "discrepant",
        f"{prefix}zero={_preview(z)} reference={_preview(r)}",
    )


def _cmp_acp(z_out, r_out, z_extra, r_extra, row):
    if z_out.get("kind") == "none" and r_out.get("kind") == "none":
        z_vals = [
            item.get("value")
            for item in z_extra
            if isinstance(item, dict) and item.get("kind") == "acp_zd_serialized"
        ]
        r_vals = [
            item.get("value")
            for item in r_extra
            if isinstance(item, dict) and item.get("kind") == "acp_ref_serialized"
        ]
        if not z_vals or not r_vals:
            return (
                "unverified",
                f"wrapper returned None and captured serialization missing (zero={len(z_vals)}, reference={len(r_vals)})",
            )
        return _eq_snapshot(z_vals, r_vals, "captured serialization")
    return _eq_snapshot(z_out, r_out)


def _cmp_plain(z_out, r_out, z_extra, r_extra, row):
    return _eq_snapshot(z_out, r_out)


def _image_core(image):
    return {
        "kind": image.get("kind"),
        "width": image.get("width"),
        "height": image.get("height"),
        "mode": image.get("mode"),
        "bit_depth": image.get("bit_depth"),
        "metadata": image.get("metadata"),
        "pixels_len": image.get("pixels_len"),
        "pixels_sha256": image.get("pixels_sha256"),
    }


def _png_semantic(out):
    kind = out.get("kind")
    if kind == "image":
        return {"semantic": "decoded_image", "image": _image_core(out)}
    if kind == "bytes":
        decoded = out.get("decoded")
        if isinstance(decoded, dict) and decoded.get("kind") == "image":
            return {
                "semantic": "encoded_bytes_decoded_image",
                "image": _image_core(decoded),
            }
        if isinstance(decoded, dict) and decoded.get("error"):
            return {
                "semantic": "encoded_bytes_decode_error",
                "error": decoded.get("error"),
            }
        if out.get("decode_error"):
            return {
                "semantic": "encoded_bytes_decode_error",
                "error": out.get("decode_error"),
            }
        return {
            "semantic": "raw_bytes",
            "len": out.get("len"),
            "sha256": out.get("sha256"),
        }
    return {"semantic": "other", "out": out}


def _cmp_png(z_out, r_out, z_extra, r_extra, row):
    z = _png_semantic(z_out)
    r = _png_semantic(r_out)
    if z == r:
        return "equivalent", ""
    return (
        "discrepant",
        f"zero={_preview(z)} reference={_preview(r)}",
    )


def _qr_semantic(out):
    if out.get("kind") == "qr":
        return {
            "version": out.get("version"),
            "size": out.get("size"),
            "ecc": out.get("ecc"),
            "matrix_sha256": out.get("matrix_sha256"),
        }
    return out


def _cmp_qr(z_out, r_out, z_extra, r_extra, row):
    z = _qr_semantic(z_out)
    r = _qr_semantic(r_out)
    if z == r:
        return "equivalent", ""
    detail = (
        f"zero={_preview(z)} reference={_preview(r)} "
        f"masks=({z_out.get('mask') if isinstance(z_out, dict) else None},"
        f"{r_out.get('mask') if isinstance(r_out, dict) else None})"
    )
    return "discrepant", detail


def _first_list_diff(z_items, r_items, prefix):
    if len(z_items) != len(r_items):
        return f"{prefix} length differs: zero={len(z_items)} reference={len(r_items)}"
    for idx, (a, b) in enumerate(zip(z_items, r_items)):
        if a != b:
            return (
                f"{prefix}[{idx}] differs: zero={_preview(a, 600)} "
                f"reference={_preview(b, 600)}"
            )
    return ""


def _cmp_multipart(z_out, r_out, z_extra, r_extra, row):
    if z_out.get("kind") == "parts" and r_out.get("kind") == "parts":
        diff = _first_list_diff(z_out.get("items", []), r_out.get("items", []), "part")
        return ("equivalent", "") if not diff else ("discrepant", diff)
    return _eq_snapshot(z_out, r_out)


def _empty_str_snap():
    return {
        "kind": "str",
        "len": 0,
        "sha256": hashlib.sha256(b"").hexdigest(),
        "value": "",
    }


def _runner_semantic(out):
    kind = out.get("kind")
    if kind == "run_result":
        return {
            "returncode": out.get("returncode"),
            "stdout": out.get("stdout", {"kind": "none"}),
            "stderr": out.get("stderr", {"kind": "none"}),
        }
    if kind == "str":
        return {"returncode": 0, "stdout": out, "stderr": _empty_str_snap()}
    if kind == "list":
        return {
            "returncode": 0,
            "stdout": {"kind": "list", "items": out.get("items", [])},
            "stderr": _empty_str_snap(),
        }
    if kind == "none":
        return {"kind": "none"}
    return out


def _cmp_runner(z_out, r_out, z_extra, r_extra, row):
    z = _runner_semantic(z_out)
    r = _runner_semantic(r_out)
    if z == r:
        return "equivalent", ""
    return "discrepant", f"zero={_preview(z)} reference={_preview(r)}"


def _str_value(snap):
    if isinstance(snap, dict) and snap.get("kind") == "str" and "value" in snap:
        return snap["value"]
    return None


def _headers_map(out):
    if not isinstance(out, dict):
        return None
    if out.get("kind") == "useragent":
        raw = _desnap(out.get("headers"))
    elif out.get("kind") == "headers":
        raw = _desnap(out.get("items"))
    else:
        return None
    if not isinstance(raw, dict):
        return None
    return {str(k).lower(): str(v) for k, v in raw.items()}


def _ua_invariants(mapping, operation, expected_text, side):
    problems = []
    required = {
        "user-agent",
        "sec-ch-ua",
        "sec-ch-ua-mobile",
        "sec-ch-ua-platform",
    }
    missing = sorted(required - set(mapping))
    if missing:
        problems.append(f"missing headers {missing}")
    ua = mapping.get("user-agent", "")
    if not ua.startswith("Mozilla/5.0"):
        problems.append("user-agent does not start with Mozilla/5.0")
    if expected_text is not None and ua != expected_text:
        problems.append("user-agent header differs from text property")
    ch_ua = mapping.get("sec-ch-ua", "")
    if ch_ua and "v=" not in ch_ua:
        problems.append("sec-ch-ua lacks v= brand versions")
    mobile = mapping.get("sec-ch-ua-mobile", "")
    if mobile not in ("?0", "?1"):
        problems.append(f"sec-ch-ua-mobile invalid: {mobile!r}")
    platform = mapping.get("sec-ch-ua-platform", "")
    if platform and not (platform.startswith('"') and platform.endswith('"')):
        problems.append("sec-ch-ua-platform is not a quoted string")
    op = operation or ""
    if "ChromeDesktop" in op:
        if mobile != "?0":
            problems.append("ChromeDesktop requires sec-ch-ua-mobile ?0")
        if "Chrome/" not in ua:
            problems.append("ChromeDesktop user-agent lacks Chrome/")
        if "Mobile" in ua:
            problems.append("ChromeDesktop user-agent contains Mobile")
    if "EdgeMobile" in op:
        if mobile != "?1":
            problems.append("EdgeMobile requires sec-ch-ua-mobile ?1")
        if "Mobile" not in ua:
            problems.append("EdgeMobile user-agent lacks Mobile")
        if not any(token in ch_ua for token in ("Microsoft Edge", "Edg", "Chromium")):
            problems.append("EdgeMobile brand list lacks Edge/Chromium")
    return [f"{side}: {p}" for p in problems]


def _cmp_useragent(z_out, r_out, z_extra, r_extra, row):
    z_map = _headers_map(z_out)
    r_map = _headers_map(r_out)
    if z_map is None or r_map is None:
        return (
            "discrepant",
            f"unexpected output shapes: zero={_preview(z_out)} reference={_preview(r_out)}",
        )
    problems = []
    if set(z_map) != set(r_map):
        problems.append(
            f"header-name sets differ zero={sorted(z_map)} reference={sorted(r_map)}"
        )
    z_text = _str_value(z_out.get("text")) if z_out.get("kind") == "useragent" else None
    r_text = _str_value(r_out.get("text")) if r_out.get("kind") == "useragent" else None
    problems += _ua_invariants(z_map, row.get("operation"), z_text, "zero")
    problems += _ua_invariants(r_map, row.get("operation"), r_text, "reference")
    if problems:
        return "discrepant", "; ".join(problems[:12])
    return "equivalent", ""


def _find_extra(side, kind):
    for item in reversed(_extra(side)):
        if isinstance(item, dict) and item.get("kind") == kind:
            return item
    return None


def _cmp_readability(z_out, r_out, z_extra, r_extra, row):
    z_item = _find_extra({"calls": [{"extra_capture": z_extra}]}, "readability_result")
    r_item = _find_extra({"calls": [{"extra_capture": r_extra}]}, "reference_summary")
    if z_item is None or r_item is None:
        # Also accept direct capture lists passed by the caller order.
        z_item = next(
            (
                x
                for x in z_extra
                if isinstance(x, dict) and x.get("kind") == "readability_result"
            ),
            None,
        )
        r_item = next(
            (
                x
                for x in r_extra
                if isinstance(x, dict) and x.get("kind") == "reference_summary"
            ),
            None,
        )
    if z_item is None or r_item is None:
        return (
            "unverified",
            "readability output capture unavailable on one or both sides",
        )
    z_text = z_item.get("visible_text")
    r_text = r_item.get("visible_text")
    if not isinstance(z_text, dict) or not isinstance(r_text, dict):
        return "unverified", "readability normalized visible_text capture unavailable"
    if z_text == r_text:
        return "equivalent", ""
    detail = (
        f"visible text differs: zero_len={z_text.get('len')} zero_sha={z_text.get('sha256')} "
        f"reference_len={r_text.get('len')} reference_sha={r_text.get('sha256')} "
        f"zero_prefix={z_text.get('prefix', z_text.get('value', ''))[:200]!r} "
        f"reference_prefix={r_text.get('prefix', r_text.get('value', ''))[:200]!r}"
    )
    return "discrepant", detail


def _cmp_soup(z_out, r_out, z_extra, r_extra, row):
    z_kind = z_out.get("kind")
    r_kind = r_out.get("kind")
    if z_kind == r_kind == "none":
        return "equivalent", ""
    if z_kind == r_kind == "tag_list":
        z = {
            "count": z_out.get("count"),
            "signature_sha256": z_out.get("signature_sha256"),
        }
        r = {
            "count": r_out.get("count"),
            "signature_sha256": r_out.get("signature_sha256"),
        }
        if z == r:
            return "equivalent", ""
        return (
            "discrepant",
            f"tag-list differs: zero={z} reference={r} zero_sample={_preview(z_out.get('sample'), 500)} reference_sample={_preview(r_out.get('sample'), 500)}",
        )
    if z_kind == r_kind == "tag":
        z = {
            "name": z_out.get("name"),
            "signature_sha256": z_out.get("signature_sha256"),
        }
        r = {
            "name": r_out.get("name"),
            "signature_sha256": r_out.get("signature_sha256"),
        }
        if z == r:
            return "equivalent", ""
        return "discrepant", f"tag differs: zero={z} reference={r}"
    if z_kind == r_kind == "str":
        z = {"len": z_out.get("len"), "sha256": z_out.get("sha256")}
        r = {"len": r_out.get("len"), "sha256": r_out.get("sha256")}
        if z == r:
            return "equivalent", ""
        return "discrepant", f"text differs: zero={z} reference={r}"
    return _eq_snapshot(z_out, r_out)


_PORT_RE = re.compile(r"http://127\.0\.0\.1:\d+")


def _normalize_http_json(value):
    if isinstance(value, dict):
        return {
            k: _normalize_http_json(v)
            for k, v in value.items()
            if str(k).lower() != "headers"
        }
    if isinstance(value, list):
        return [_normalize_http_json(v) for v in value]
    if isinstance(value, str):
        return _PORT_RE.sub("http://127.0.0.1:<port>", value)
    return value


def _http_item(out):
    if not isinstance(out, dict):
        return {"kind": "other", "value": out}
    kind = out.get("kind")
    if kind == "none":
        return {"kind": "none"}
    if kind == "http_response":
        headers = _desnap(out.get("headers"))
        if not isinstance(headers, dict):
            headers = {}
        ct = str(headers.get("content-type", ""))
        ce = str(headers.get("content-encoding", ""))
        item = {
            "kind": "http_response",
            "status_code": out.get("status_code"),
            "content_type_base": ct.split(";", 1)[0].strip().lower(),
            "content_encoding": ce.strip().lower(),
        }
        if "json" in out:
            item["body"] = _normalize_http_json(_desnap(out.get("json")))
        elif "text" in out:
            item["body"] = _normalize_http_json(_desnap(out.get("text")))
        else:
            item["body"] = {
                "kind": "bytes",
                "len": out.get("content_len"),
                "sha256": out.get("content_sha256"),
                "prefix": out.get("prefix"),
            }
        return item
    if kind == "list":
        return {"kind": "list", "items": [_http_item(x) for x in out.get("items", [])]}
    if kind == "bytes":
        return {
            "kind": "bytes",
            "len": out.get("len"),
            "sha256": out.get("sha256"),
        }
    return _normalize_http_json(_desnap(out))


def _cmp_http(z_out, r_out, z_extra, r_extra, row):
    z = _http_item(z_out)
    r = _http_item(r_out)
    if z.get("kind") == "none" and r.get("kind") == "none":
        return "equivalent", ""
    if z == r:
        return "equivalent", ""
    return "discrepant", f"zero={_preview(z)} reference={_preview(r)}"


def _cmp_websocket(z_out, r_out, z_extra, r_extra, row):
    if z_out.get("kind") == "none" and r_out.get("kind") == "none":
        return "equivalent", ""
    if z_out == r_out:
        return "equivalent", ""
    return "discrepant", f"zero={_preview(z_out)} reference={_preview(r_out)}"


def _cmp_completion(z_out, r_out, z_extra, r_extra, row):
    if z_out.get("kind") == "none" and r_out.get("kind") == "none":
        return "equivalent", ""
    return _eq_snapshot(z_out, r_out)


def _cmp_ratelimit(z_out, r_out, z_extra, r_extra, row):
    def decision(out):
        if out.get("kind") == "bool":
            return out.get("value")
        if out.get("kind") == "ratelimit_decision":
            return out.get("allowed")
        if out.get("kind") == "none":
            return None
        return ("unexpected", out)

    z = decision(z_out)
    r = decision(r_out)
    if z == r:
        return "equivalent", ""
    return "discrepant", f"admission decision differs: zero={z!r} reference={r!r}"


def _cmp_sparse(z_out, r_out, z_extra, r_extra, row):
    return (
        "unverified",
        "both sides replayed; SparseIndex and bm25s.BM25 index objects have no defensible cross-library semantic equality contract (zero_out_type="
        + str(_last_call(row.get("_zd_side", {})).get("out_type", "captured"))
        + "); raw observations retained.",
    )


COMPARATORS = {
    "acp": _cmp_acp,
    "aes": _cmp_plain,
    "jsonrpc": _cmp_plain,
    "multipart": _cmp_multipart,
    "png": _cmp_png,
    "qr": _cmp_qr,
    "protobuf": _cmp_plain,
    "ratelimit": _cmp_ratelimit,
    "retry": _cmp_plain,
    "runner": _cmp_runner,
    "useragent": _cmp_useragent,
    "readability": _cmp_readability,
    "soup": _cmp_soup,
    "httpclient": _cmp_http,
    "httpserver": _cmp_http,
    "websocket": _cmp_websocket,
    "scheduler": _cmp_completion,
    "profiler": _cmp_completion,
    "sparse_search": _cmp_sparse,
}


def _pre_status(module, z, r):
    for name, side in (("zero", z), ("reference", r)):
        if side.get("load_error"):
            msg = _preview(side.get("load_error"))
            if module == "toon" and (
                "not installed" in msg.lower() or "skipped" in msg.lower()
            ):
                return "not_replayable", f"{name} side load_error={msg}"
            return "unverified", f"{name} side load_error={msg}"
        if set(side) == {"node", "harness_error"} or side.get("harness_error"):
            return (
                "unverified",
                f"{name} fresh-process harness failure: {_preview(side.get('harness_error'))}",
            )
    z_exc, r_exc = z.get("exception"), r.get("exception")
    if z_exc or r_exc:
        if z_exc == r_exc:
            return (
                "unverified",
                f"both sides raised the same exception: {_preview(z_exc)}",
            )
        return (
            "discrepant",
            f"zero exception={_preview(z_exc)} reference exception={_preview(r_exc)}",
        )
    zcalls, rcalls = z.get("calls") or [], r.get("calls") or []
    if not zcalls or not rcalls:
        return (
            "unverified",
            f"timed callable not invoked as expected: zero_calls={len(zcalls)} reference_calls={len(rcalls)}",
        )
    zc, rc = _last_call(z), _last_call(r)
    if zc.get("before") != zc.get("after") or rc.get("before") != rc.get("after"):
        return (
            "unverified",
            "argument snapshot changed across the call; state mutation not covered by comparator",
        )
    return None, ""


def _last_out_type(side):
    call = _last_call(side)
    return str(call.get("out_type", "none")) if call else "none"


def _run_worker(args, module, node, reference):
    cmd = [
        sys.executable,
        "-IB",
        str(args.worker),
        module,
        str(args.source_dir),
        node,
        reference,
    ]
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=args.timeout,
        )
    except subprocess.TimeoutExpired as exc:
        return {
            "node": node,
            "harness_error": f"timeout after {args.timeout}s",
            "runner_process_stderr": (exc.stderr or "")[-2000:]
            if isinstance(exc.stderr, str)
            else "",
        }
    lines = [line for line in proc.stdout.splitlines() if line.strip()]
    if proc.returncode != 0 or not lines:
        return {
            "node": node,
            "harness_error": (
                f"returncode={proc.returncode} stdout={proc.stdout[-1200:]} stderr={proc.stderr[-1200:]}"
            ),
        }
    try:
        side = json.loads(lines[-1])
    except Exception as exc:
        return {
            "node": node,
            "harness_error": f"invalid worker JSON ({exc}): {lines[-1][:1000]}",
            "runner_process_stderr": proc.stderr[-2000:],
        }
    if len(lines) > 1:
        side["runner_stdout_prefix"] = "\n".join(lines[:-1])[-2000:]
    if proc.stderr:
        side["runner_process_stderr"] = proc.stderr[-2000:]
    return side


def _build_parser():
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--ledger",
        type=Path,
        default=HERE / "artifacts" / "remaining_pair_audit.csv",
    )
    ap.add_argument("--source-dir", type=Path, required=True)
    ap.add_argument("--worker", type=Path, required=True)
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--artifact-rel", required=True)
    ap.add_argument("--modules", nargs="*")
    ap.add_argument("--timeout", type=int, default=300)
    return ap


def _select_rows(args):
    rows_in = list(csv.DictReader(args.ledger.open()))
    return [
        row
        for row in rows_in
        if row.get("result") == "unverified"
        and row.get("module") in CONTRACTS
        and (not args.modules or row.get("module") in args.modules)
    ]


def _nondet_text(module):
    if module in ("aes", "multipart", "httpclient", "httpserver"):
        return (
            "Replay control: identical deterministic os.urandom SHA-256 stream and "
            "random.seed(0) applied to both sides; raw generated fixture observations retained."
        )
    if module == "useragent":
        return (
            "random version/platform draw values are recorded and excluded by the structural/header contract; "
            "random.seed(0) applied as a replay control."
        )
    if module == "httpclient":
        return "ephemeral localhost port, echoed client-identifying request headers and timing; raw observations retained."
    if module == "httpserver":
        return "ephemeral localhost port, transport headers and server access-log stderr; raw observations retained."
    if module == "websocket":
        return "local echo endpoint ephemeral port present in raw fixture args; returned messages compared exactly."
    if module == "png":
        return "encoded compression bytes may differ; decoded pixel semantics compared and raw byte digests retained."
    return (
        "none excluded; replay controlled identically where fixture randomness exists."
    )


def _console_guard(module, status, detail, z_side, r_side):
    if status != "equivalent" or module in NO_CONSOLE_OK:
        return status, detail
    console = []
    for name, side in (("zero", z_side), ("reference", r_side)):
        if side.get("stdout"):
            console.append(f"{name} stdout={side.get('stdout')[:300]!r}")
        if side.get("stderr"):
            console.append(f"{name} stderr={side.get('stderr')[:300]!r}")
    if not console:
        return status, detail
    return (
        "unverified",
        "console output observed outside declared contract: " + "; ".join(console),
    )


def _side_metadata(z_side, r_side):
    fixture_hash = ""
    z_before = _last_call(z_side).get("before")
    r_before = _last_call(r_side).get("before")
    if z_before is not None or r_before is not None:
        zh = _sha_text(_canonical(z_before))
        rh = _sha_text(_canonical(r_before))
        fixture_hash = zh if zh == rh else f"zero={zh};reference={rh}"
    reference_version = json.dumps(
        [z_side.get("reference_version"), r_side.get("reference_version")]
    )
    output_type = " / ".join(
        _last_out_type(z_side) if isinstance(z_side, dict) else "none"
        for z_side in (z_side, r_side)
    )
    exception_text = json.dumps([z_side.get("exception"), r_side.get("exception")])
    import_identity = json.dumps(
        [
            z_side.get("implementation_origin"),
            r_side.get("implementation_origin"),
        ]
    )
    return {
        "fixture_hash": fixture_hash,
        "reference_version": reference_version,
        "output_type": output_type,
        "exception": exception_text,
        "import_identity": import_identity,
    }


def _judge_row(module, row, z_side, r_side):
    pre_status, pre_detail = _pre_status(module, z_side, r_side)
    if pre_status is not None:
        return pre_status, pre_detail
    if module == "sparse_search":
        return (
            "unverified",
            "both sides replayed; SparseIndex and bm25s.BM25 index objects have "
            "no defensible cross-library semantic equality contract; raw observations retained.",
        )
    return COMPARATORS[module](
        _out(z_side),
        _out(r_side),
        _extra(z_side),
        _extra(r_side),
        row,
    )


def _process_s3(raw):
    detail = (
        "not replayable: frozen S3 benchmark requires a live S3/SeaweedFS service; "
        "S3_TEST_ENDPOINT is unset and Docker image chrislusf/seaweedfs:4.48 is absent "
        "on the replay host (image inspect exit 1), so the historical fixture would "
        "attempt container startup/pull instead of replaying the benchmark operation."
    )
    raw["not_replayable_reason"] = detail
    return {
        "status": "not_replayable",
        "detail": detail,
        "fixture_hash": "",
        "reference_version": "unavailable: no live S3 service in replay environment",
        "output_type": "not assessed",
        "exception": json.dumps([None, None]),
        "import_identity": json.dumps([None, None]),
    }


def _process_row(args, row):
    module = row["module"]
    contract_id, justification = CONTRACTS[module]
    raw = {
        "operation": row["operation"],
        "module": module,
        "pair_id": row.get("pair_id"),
        "zd_node": row.get("zd_node"),
        "ref_node": row.get("ref_node"),
        "comparator_id": contract_id,
        "contract": justification,
        "sides": [],
    }
    if module == "s3":
        result = _process_s3(raw)
        return raw, contract_id, justification, result
    z_side = _run_worker(args, module, row["zd_node"], row["historical_reference"])
    r_side = _run_worker(args, module, row["ref_node"], row["historical_reference"])
    raw["sides"] = [z_side, r_side]
    z_side = z_side if isinstance(z_side, dict) else {}
    r_side = r_side if isinstance(r_side, dict) else {}
    status, detail = _judge_row(module, row, z_side, r_side)
    status, detail = _console_guard(module, status, detail, z_side, r_side)
    meta = _side_metadata(z_side, r_side)
    meta.update({"status": status, "detail": detail})
    return raw, contract_id, justification, meta


def _make_row(row, module, contract_id, justification, result, artifact_rel):
    return {
        "zd_node": row["zd_node"],
        "ref_node": row["ref_node"],
        "result": result["status"],
        "failure_detail": result["detail"],
        "comparator_id": contract_id,
        "comparator_justification": justification,
        "artifacts": artifact_rel,
        "reviewer": "automated E1 remaining capture; no independent human review",
        "output_type": result["output_type"],
        "exception": result["exception"],
        "state_mutation": "before/after argument snapshots compared; no persistent state claim",
        "io_effects": "stdout/stderr and worker process stderr captured where present; filesystem/network effects not exhaustively audited",
        "nondeterministic_fields": _nondet_text(module),
        "import_identity": result["import_identity"],
        "fixture": "historical benchmark fixture captured by fresh worker; fixture_hash derived from canonical pre-call argument snapshots",
        "original_output_check": "none in historical timed method; new untimed replay comparison",
        "reference_version": result["reference_version"],
        "fixture_hash": result["fixture_hash"],
    }


def _write_outputs(out_dir, raw_records, out_rows):
    with (out_dir / "raw.jsonl").open("w") as stream:
        for item in raw_records:
            stream.write(json.dumps(item, ensure_ascii=False) + "\n")
    fields = [
        "zd_node",
        "ref_node",
        "result",
        "failure_detail",
        "comparator_id",
        "comparator_justification",
        "artifacts",
        "reviewer",
        "output_type",
        "exception",
        "state_mutation",
        "io_effects",
        "nondeterministic_fields",
        "import_identity",
        "fixture",
        "original_output_check",
        "reference_version",
        "fixture_hash",
    ]
    with (out_dir / "rows.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(out_rows)


def main():
    args = _build_parser().parse_args()
    selected = _select_rows(args)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    out_rows = []
    raw_records = []
    for row in selected:
        raw, contract_id, justification, result = _process_row(args, row)
        out_rows.append(
            _make_row(
                row,
                row["module"],
                contract_id,
                justification,
                result,
                args.artifact_rel,
            )
        )
        raw["comparison"] = {
            "result": result["status"],
            "failure_detail": result["detail"],
            "comparator_id": contract_id,
            "fixture_hash": result["fixture_hash"],
            "reference_version": result["reference_version"],
        }
        raw_records.append(raw)
    _write_outputs(args.out_dir, raw_records, out_rows)
    print(json.dumps(Counter(r["result"] for r in out_rows), sort_keys=True))
    print(f"wrote {len(out_rows)} rows to {args.out_dir}")


if __name__ == "__main__":
    main()

# ruff: noqa: E501
