"""Replay selected historical YAML calls (see PROTOCOL.md); do not measure time."""

import argparse
import contextlib
import csv
import gzip
import hashlib
import importlib.metadata
import importlib.util
import io
import json
import platform
import re
import subprocess
import sys
import tempfile
from pathlib import Path

SOURCE = "4e731c6b0481b6a36e74ea8baeb0343d38a2b836"
COHORT = "90696cfe28d013ebe984e6899e642f99c6c585aa344e3b998fd82fcb47009da2"
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode()


def typed(value, *, canonical=False):
    ty = type(value).__name__
    if isinstance(value, dict):
        pairs = [
            [typed(k, canonical=canonical), typed(v, canonical=canonical)]
            for k, v in value.items()
        ]
        return [
            ty,
            sorted(pairs, key=lambda item: encode(item[0])) if canonical else pairs,
        ]
    if isinstance(value, list):
        return [ty, [typed(v, canonical=canonical) for v in value]]
    if value is None or type(value) in (int, float, str, bool):
        return [ty, value]
    raise TypeError(f"unsupported type in audit: {ty}")


def require(check, reason):
    if not check:
        raise RuntimeError(reason)


def load_benchmark(stage):
    files = [
        "yaml.py",
        "test_yaml_benchmark.py",
        "fixtures/docker-compose.yml",
        "fixtures/github-actions.yml",
        "fixtures/k8s-deployment.yml",
    ]
    hashes = {}
    for name in files:
        data = subprocess.check_output(
            ["git", "-C", REPO, "show", f"{SOURCE}:yaml/{name}"]
        )
        path = stage / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        hashes[name] = digest(data)
    dist = importlib.metadata.distribution("PyYAML")
    require(dist.version == "6.0.3", "reference version mismatch")
    origin = Path(dist.locate_file("yaml/__init__.py")).resolve()
    require(
        any(str(f) == "yaml/__init__.py" for f in dist.files or []),
        "reference package not owned by distribution",
    )
    require("yaml" not in sys.modules, "use a fresh interpreter")
    spec = importlib.util.spec_from_file_location(
        "historical_bench", stage / "test_yaml_benchmark.py"
    )
    bench = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bench)
    zd = sys.modules["yaml"]
    ref = bench._pyyaml
    require(
        ref is not zd and Path(ref.__file__).resolve() == origin,
        "wrong reference origin",
    )
    require(Path(zd.__file__).resolve() == stage / "yaml.py", "wrong zerodep origin")
    require(ref.__version__ == dist.version, "wrong imported reference version")
    for fn in (ref.safe_load, ref.safe_load_all, ref.dump):
        require(
            Path(fn.__code__.co_filename).resolve() == origin,
            "wrong reference callable",
        )
    for fn in (zd.load, zd.load_all, zd.dump):
        require(
            Path(fn.__code__.co_filename).resolve() == stage / "yaml.py",
            "wrong implementation callable",
        )
    return (
        bench,
        zd,
        ref,
        {
            "python": platform.python_version(),
            "source": SOURCE,
            "source_sha256": hashes,
            "reference": str(origin),
            "reference_version": dist.version,
            "reference_sha256": digest(origin.read_bytes()),
            "protocol_sha256": digest((HERE / "PROTOCOL.md").read_bytes()),
            "isolated": sys.flags.isolated,
        },
    )


def replay(bench, zd, ref, node, dump, is_ref, events):
    cls, test = node.split("::")[1:]
    method, label = re.fullmatch(r"(\w+)(?:\[([^\]]+)\])?", test).groups()
    calls = []

    def capture(fn, *args, **kwargs):
        k8s = cls == "TestFixtureLoadK8sDeployment"
        if k8s:
            require(
                not args and len(fn.__defaults__) == 1, "unexpected multi-document call"
            )
            require(fn.__globals__ is vars(bench), "wrong benchmark closure")
            if is_ref:
                require(
                    bench._pyyaml_safe_load_all is ref.safe_load_all,
                    "wrong reference closure target",
                )
            else:
                require(
                    __import__("yaml").load_all is zd.load_all,
                    "wrong dynamic load_all import",
                )
            fixture = fn.__defaults__[0]
        else:
            target = (
                (ref.dump if dump else ref.safe_load)
                if is_ref
                else (zd.dump if dump else zd.load)
            )
            require(fn is target and len(args) == 1, "unexpected timed target or arity")
            fixture = args[0]
        require(
            kwargs == ({"default_flow_style": False} if dump and is_ref else {}),
            "unexpected options",
        )
        before = typed(fixture)
        stdout, stderr = io.StringIO(), io.StringIO()
        error, output = None, None
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            events.clear()
            events.append("capture")
            try:
                output = fn(*args, **kwargs)
            except Exception as exc:
                error = [type(exc).__name__, str(exc)]
            finally:
                audited = events[1:]
                events.clear()
        record = {
            "node": node,
            "kwargs": kwargs,
            "input": before,
            "output": typed(output),
            "exception": error,
            "mutation": before != typed(fixture),
            "events": audited,
            "stdout": stdout.getvalue(),
            "stderr": stderr.getvalue(),
        }
        calls.append((fixture, output, record))
        return output

    getattr(getattr(bench, cls)(), method)(capture, *([label] if label else []))
    require(len(calls) == 1, "expected one call")
    return calls[0]


def compare(ref, dump, left, right):
    records = [left[2], right[2]]
    if records[0]["input"] != records[1]["input"]:
        return "unverified", "unequal timed inputs"
    if any(
        r[k]
        for r in records
        for k in ("exception", "events", "stdout", "stderr", "mutation")
    ):
        return "discrepant", "timed exception, input mutation or I/O; see raw case"
    if dump:
        for name, (_, output, r) in zip(("zerodep", "reference"), (left, right)):
            if type(output) is not str:
                return "discrepant", name + " did not return str"
            try:
                decoded = ref.safe_load(output)
            except Exception as exc:
                return (
                    "discrepant",
                    f"{name} output rejected by safe_load: {type(exc).__name__}: {exc}",
                )
            if typed(decoded, canonical=True) != typed(left[0], canonical=True):
                return "discrepant", name + " output does not round-trip to typed input"
    elif typed(left[1], canonical=True) != typed(right[1], canonical=True):
        return "discrepant", "decoded typed trees differ"
    return "equivalent", ""


def run(operations, out):
    require(sys.flags.isolated, "run with python -I")
    require(
        digest(operations.read_bytes()) == COHORT, "historical cohort digest mismatch"
    )
    with operations.open() as stream:
        pairs = [r for r in csv.DictReader(stream) if r["module"] == "yaml"]
    require(len(pairs) == 28, "historical YAML pair count mismatch")
    out.mkdir(parents=True, exist_ok=True)
    raw = out / "cases"
    raw.mkdir()  # refuse to overwrite a previous run
    events = []

    def audit(event, args):
        if events and (
            event == "open"
            or event.startswith(
                (
                    "socket.",
                    "subprocess.",
                    "os.system",
                    "os.exec",
                    "os.spawn",
                    "os.posix_spawn",
                )
            )
        ):
            events.append(event)

    sys.addaudithook(audit)
    rows = []
    with tempfile.TemporaryDirectory() as stage:
        bench, zd, ref, identity = load_benchmark(Path(stage))
        (out / "identity.json").write_text(json.dumps(identity, indent=2) + "\n")
        for pair in pairs:
            dump = "dump" in pair["operation"].lower()
            left, right = [
                replay(bench, zd, ref, pair[key], dump, is_ref, events)
                for key, is_ref in (("zd_node", False), ("ref_node", True))
            ]
            status, detail = compare(ref, dump, left, right)
            filename = (
                re.sub(r"[^a-zA-Z0-9]+", "_", pair["operation"]).strip("_") + ".json.gz"
            )
            a, b = left[2], right[2]
            case = {
                "zerodep": a,
                "reference": b,
                "result": status,
                "failure_detail": detail,
                "output_bytes_equal": left[1] == right[1] if dump else None,
            }
            (raw / filename).write_bytes(gzip.compress(encode(case), mtime=0))
            rows.append(
                {
                    "zd_node": a["node"],
                    "ref_node": b["node"],
                    "result": status,
                    "failure_detail": detail,
                    "fixture_hash": digest(encode(a["input"])),
                    "comparator_id": "yaml.dump.safe-roundtrip.v1"
                    if dump
                    else "yaml.load.typed-tree.v1",
                    "comparator_justification": (
                        "Serialized text must preserve the typed input "
                        "for a safe reader."
                    )
                    if dump
                    else "Reader consumes typed values, not mapping insertion order.",
                    "artifacts": "yaml_replay/cases/" + filename,
                    "reviewer": "automated:yaml_replay",
                    "output_type": "/".join(x["output"][0] for x in (a, b)),
                    "exception": json.dumps([x["exception"] for x in (a, b)]),
                    "state_mutation": json.dumps([x["mutation"] for x in (a, b)]),
                    "io_effects": "see cases: stdout, stderr, events",
                    "nondeterministic_fields": "none masked",
                    "import_identity": "yaml_replay/identity.json",
                    "fixture": "typed exact inputs in "
                    + "yaml_replay/cases/"
                    + filename,
                    "original_output_check": (
                        "No output assertion in either timed test."
                    ),
                }
            )
        with (out / "rows.csv").open("x", newline="") as stream:
            writer = csv.DictWriter(
                stream, fieldnames=list(rows[0]), lineterminator="\n"
            )
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operations", type=Path)
    parser.add_argument("output", type=Path)
    arguments = parser.parse_args()
    run(arguments.operations, arguments.output)
