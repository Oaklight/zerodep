"""Capture one historical benchmark side in a fresh process without timing."""

import argparse
import contextlib
import copy
import hashlib
import importlib.metadata
import io
import json
import runpy
import shutil
import sys
import tempfile
from pathlib import Path

REV = "4e731c6b0481b6a36e74ea8baeb0343d38a2b836"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def typed(value):
    if isinstance(value, dict):
        return [
            "dict",
            [
                [typed(k), typed(v)]
                for k, v in sorted(value.items(), key=lambda z: repr(z[0]))
            ],
        ]
    if isinstance(value, (list, tuple)):
        return ["list", [typed(v) for v in value]]
    if isinstance(value, (bytes, bytearray, memoryview)):
        return ["bytes", bytes(value).hex()]
    if value is None or type(value) in (bool, int, float, str):
        return [type(value).__name__, value]
    if hasattr(value, "__dict__"):
        return ["object", type(value).__name__, typed(vars(value))]
    return [type(value).__name__, repr(value)]


def _snap_diff(value):
    if hasattr(value, "files"):
        files = []
        for f in value.files:
            hunks = []
            for h in f.hunks:
                lines = []
                for line in h.lines:
                    if isinstance(line, tuple):
                        lines.append([line[0], line[1]])
                    else:
                        lines.append(
                            [
                                getattr(line, "line_type", None),
                                getattr(line, "value", None),
                            ]
                        )
                hunks.append(
                    [
                        getattr(h, "src_start", None),
                        getattr(h, "src_len", None),
                        getattr(h, "tgt_start", None),
                        getattr(h, "tgt_len", None),
                        lines,
                    ]
                )
            files.append(
                [
                    getattr(f, "source_file", None),
                    getattr(f, "target_file", None),
                    hunks,
                ]
            )
        return ["patch", files]
    if hasattr(value, "__iter__"):
        files = []
        for f in value:
            hunks = []
            for h in f:
                lines = [
                    [getattr(line, "line_type", None), getattr(line, "value", None)]
                    for line in h
                ]
                hunks.append(
                    [
                        getattr(h, "source_start", None),
                        getattr(h, "source_length", None),
                        getattr(h, "target_start", None),
                        getattr(h, "target_length", None),
                        lines,
                    ]
                )
            files.append(
                [
                    getattr(f, "source_file", None),
                    getattr(f, "target_file", None),
                    hunks,
                ]
            )
        return ["patch", files]
    return ["patchset", str(value)]


def _public(v):
    if hasattr(v, "model_dump") and not isinstance(v, (dict, list)):
        return _public(v.model_dump())
    if isinstance(v, dict):
        return {k: _public(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [_public(x) for x in v]
    return v


def _proto_public(value):
    if hasattr(value, "ListFields"):
        out = {}
        for fd, val in value.ListFields():
            if getattr(fd, "is_repeated", False) and hasattr(fd, "message_type"):
                out[fd.name] = [_proto_public(v) for v in val]
            elif hasattr(fd, "message_type") and getattr(
                fd.message_type, "fields", None
            ):
                # MapEntry and nested messages: expose their public values,
                # never protobuf descriptors or private unknown-field stores.
                out[fd.name] = _proto_public(val)
            elif getattr(fd, "is_repeated", False):
                out[fd.name] = list(val)
            else:
                out[fd.name] = val
        # google map fields sometimes present as containers with items().
        return out
    if hasattr(value, "items") and callable(value.items):
        return {str(k): _proto_public(v) for k, v in value.items()}
    if hasattr(value, "to_dict"):
        return value.to_dict()
    if isinstance(value, (bytes, bytearray, memoryview)):
        return bytes(value).hex()
    if isinstance(value, (list, tuple)):
        return [_proto_public(v) for v in value]
    if hasattr(value, "__dict__"):
        return {k: v for k, v in vars(value).items() if not k.startswith("_")}
    return value


def _snap_protobuf(value):
    return typed(_proto_public(value))


def _sse_public(value):
    if hasattr(value, "__dict__"):
        return {k.lstrip("_"): v for k, v in vars(value).items()}
    return {k: getattr(value, k, None) for k in ("event", "data", "id", "retry")}


def snap(value, module=None):
    try:
        if module == "diff":
            return _snap_diff(value)
        if module == "frontmatter":
            if isinstance(value, str):
                return ["text", value]
            return [
                "doc",
                typed(getattr(value, "metadata", None)),
                typed(getattr(value, "content", None)),
            ]
        if module == "validate":
            return typed(_public(value))
        if module == "protobuf":
            return _snap_protobuf(value)
        if module == "sse":
            if isinstance(value, (list, tuple)):
                return ["events", [typed(_sse_public(v)) for v in value]]
            return typed(_sse_public(value))
        return typed(copy.deepcopy(value))
    except Exception:
        return ["unavailable", repr(value)[:500]]


def _call_parameterized(fn, fake_benchmark, suite, module, name, label):
    # Benchmark parameter IDs encode label only; find the corresponding
    # module-level fixture mapping and pass the original worker input.
    # For the protobuf comparison classes, the method suffix chooses the fixture.
    if module == "protobuf":
        suffix = name.rsplit("_", 1)[-1]
        own = suffix in (
            "zerodep",
            "zerodep_small",
            "zerodep_medium",
            "zerodep_large",
        ) or name.endswith("_zerodep")
        # For class comparison methods, node_suffix carries the size label as
        # <size>_obj and the method name itself determines zerodep vs google.
        method_token = name.rsplit("_", 1)[-1]
        if method_token == "zerodep" or "_zerodep_" in name:
            own = True
        size = label[:-4] if label.endswith("_obj") else label
        fixture = ("" if own else "g_") + size + "_obj"
        if fixture not in suite:
            raise TypeError("protobuf fixture unavailable")
        value = suite[fixture]
        if hasattr(value, "__wrapped__"):
            value = value.__wrapped__()
        return fn(fake_benchmark, value)
    if module in ("soup", "multipart"):
        fixture = "_SCALE_HTMLS" if module == "soup" else "_SCALE_BODIES"
        data = suite.get(fixture, {}).get(label)
        if data is None:
            raise TypeError(f"{module} parametrized fixture unavailable")
        return fn(fake_benchmark, data)
    raise TypeError(f"unknown parameterized module: {module}")


def _emit_result(node, module, reference, stage, err, stdout, stderr, calls):
    result = {
        "node": node,
        "exception": err,
        "stdout": stdout.getvalue(),
        "stderr": stderr.getvalue(),
        "calls": [],
    }
    for entry in calls:
        fn = entry.pop("fn")
        path = entry.get("callable_file")
        origin = None
        if path:
            path = str(Path(path).resolve())
            if Path(path) == (stage / f"{module}.py").resolve():
                origin = f"git:{REV}:{module}/{module}.py sha256:{sha(path)}"
            else:
                try:
                    dist = importlib.metadata.distribution(reference)
                    owned = [
                        f
                        for f in dist.files or []
                        if Path(f.locate()).resolve() == Path(path)
                    ]
                    owner = owned[0] if owned else "unowned"
                    origin = f"{dist.metadata['Name']}=={dist.version}:{owner}:" + sha(
                        path
                    )
                except Exception:
                    origin = f"external:{Path(path).name}:{sha(path)}"
        entry["origin"] = origin
        entry["entry"] = getattr(fn, "__qualname__", None)
        result["calls"].append(entry)
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("module")
    ap.add_argument("source_dir", type=Path)
    ap.add_argument("node")
    ap.add_argument("reference")
    a = ap.parse_args()
    if not sys.flags.isolated:
        raise SystemExit("run with -I")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        stage = root / a.module
        inner = a.source_dir / a.module / a.module
        shutil.copytree(
            inner if inner.exists() else a.source_dir / a.module,
            stage,
            dirs_exist_ok=True,
        )
        if a.module == "frontmatter":
            sib = a.source_dir / "yaml" / "yaml"
            if sib.exists():
                shutil.copytree(sib, root / "yaml")
        # Additional sibling deps needed by module import live beside module.
        sys.path.insert(0, str(stage))
        try:
            suite = runpy.run_path(str(stage / f"test_{a.module}_benchmark.py"))
        except BaseException as exc:
            print(json.dumps({"load_error": [type(exc).__qualname__, str(exc)[:500]]}))
            return
        _, cls, method = a.node.split("::")
        obj = suite[cls]()
        node_suffix = method.split("[", 1)[1][:-1] if "[" in method else None
        param_name = method.split("[", 1)[0]
        if (
            a.module == "protobuf"
            and "Comparison" in cls
            and param_name.startswith("test_")
        ):
            suffix_size = param_name.rsplit("_", 1)[-1]
            if suffix_size in ("small", "medium", "large"):
                node_suffix = suffix_size + "_obj"
        calls = []

        stdout, stderr = io.StringIO(), io.StringIO()
        err = None

        def fake_benchmark(fn, *args, **kwargs):
            before = snap(args, a.module)
            out = fn(*args, **kwargs)
            after = snap(args, a.module)
            calls.append(
                {
                    "fn": fn,
                    "before": before,
                    "after": after,
                    "out": snap(out, a.module),
                    "out_type": type(out).__name__,
                    "callable_file": getattr(
                        getattr(fn, "__code__", None), "co_filename", None
                    ),
                }
            )
            return out

        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            try:
                target = (
                    getattr(obj, param_name)
                    if node_suffix is not None
                    else getattr(obj, method)
                )
                if node_suffix is not None:
                    _call_parameterized(
                        target, fake_benchmark, suite, a.module, param_name, node_suffix
                    )
                else:
                    target(fake_benchmark)
            except TypeError as exc:
                err = [type(exc).__qualname__, str(exc)[:1000]]
            except BaseException as exc:
                err = [type(exc).__qualname__, str(exc)[:1000]]
        print(
            json.dumps(
                _emit_result(
                    a.node, a.module, a.reference, stage, err, stdout, stderr, calls
                ),
                ensure_ascii=False,
            )
        )


if __name__ == "__main__":
    main()
