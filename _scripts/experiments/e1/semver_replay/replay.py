"""Replay six archived semver benchmarks without running pytest or taking timings."""

import argparse
import ast
import contextlib
import copy
import csv
import hashlib
import io
import json
import os
import platform
import subprocess
import sys
import tempfile
from pathlib import Path

REV = "4e731c6b0481b6a36e74ea8baeb0343d38a2b836"
WHEEL = "packaging-26.1-py3-none-any.whl"
WHEEL_SHA = "5d9c0669c6285e491e0ced2eee587eaf67b670d94a19e94e3984a481aba6802f"
BENCH = "semver/test_semver_benchmark.py"
FIELDS = (
    "epoch release pre post dev local is_prerelease is_devrelease is_postrelease "
    "major minor micro base_version public"
).split()
CASES = {
    "TestCompare": ("SORT_LIST", "_parsed", "adjacent-relations-v1"),
    "TestPropertyAccess": ("PRERELEASE_VERSIONS", "_pre", "version-properties-v1"),
    "TestSort": ("SORT_LIST", "_parsed", "pep440-fields-v1"),
    "TestParseComplex": ("COMPLEX_VERSIONS", "", "pep440-fields-v1"),
    "TestParsePrerelease": ("PRERELEASE_VERSIONS", "", "pep440-fields-v1"),
    "TestParseSimple": ("SIMPLE_VERSIONS", "", "pep440-fields-v1"),
}
WHY = {
    "pep440-fields-v1": (
        "Consumes ordered public PEP 440 values rather than concrete "
        "package class identity."
    ),
    "adjacent-relations-v1": (
        "Consumes each adjacent less-than and equality result discarded "
        "by the original callback."
    ),
    "version-properties-v1": (
        "Consumes each release flag and version string discarded "
        "by the original callback."
    ),
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def typed(x):
    return [
        type(x).__name__,
        [typed(v) for v in x] if isinstance(x, (tuple, list)) else x,
    ]


def describe(v):
    return {k: typed(getattr(v, k)) for k in FIELDS} | {"str": typed(str(v))}


class ObserveAssignments(ast.NodeTransformer):
    def visit_Assign(self, node):
        if (
            len(node.targets) == 1
            and isinstance(node.targets[0], ast.Name)
            and node.targets[0].id == "_"
        ):
            return ast.copy_location(
                ast.Expr(ast.Call(ast.Name("emit", ast.Load()), [node.value], [])), node
            )
        return node


def one_side(node, fixture, parsed, src, cls, env, events):
    _, case, method = node.split("::")
    side = "_zd" if method == "test_zerodep" else "_pkg"
    actual = env[side + parsed] if parsed else env[fixture]

    def state():
        return [describe(v) for v in actual] if parsed else copy.deepcopy(actual)

    before, streams, calls, observed = state(), [], [], []
    err = None
    raw = None
    out, stderr = io.StringIO(), io.StringIO()

    def capture(fn, *args):
        calls.append(1)
        return fn(*args)

    def benchmark(fn, *args):
        nonlocal raw
        raw = capture(fn, *args)
        return raw

    events.clear()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(stderr):
        try:
            getattr(env[case](), method)(benchmark)
        except Exception as exc:
            err = [type(exc).__qualname__, str(exc)]
    streams.extend([out.getvalue(), stderr.getvalue()])
    io_events = events.copy()
    after = state()
    is_list = isinstance(raw, list)
    actual_types = (
        sorted({f"{type(v).__module__}.{type(v).__qualname__}" for v in raw})
        if is_list
        else []
    )
    values = (
        [describe(v) for v in raw]
        if is_list and all(type(v) is cls for v in raw)
        else None
    )
    if not err and case in ("TestCompare", "TestPropertyAccess"):
        tree = ObserveAssignments().visit(copy.deepcopy(src))
        env["emit"] = lambda x: observed.append(typed(x))
        exec(compile(ast.fix_missing_locations(tree), BENCH, "exec"), env)
        getattr(env[case](), method)(capture)
        expected = (len(actual) - 1) * 2 if case == "TestCompare" else len(actual) * 3
        if len(observed) != expected:
            raise ValueError(f"Incomplete discarded-value observer: {node}")
    if not err and len(calls) != (2 if observed else 1):
        raise ValueError(f"Unexpected benchmark invocation count: {node}")
    return dict(
        node=node,
        exception=err,
        return_type=type(raw).__name__,
        item_types=actual_types,
        public_values=values,
        discarded_values=observed,
        input_before=before,
        input_after=after,
        stdout=streams[0],
        stderr=streams[1],
        audited_io=io_events,
        expected_output=(values is not None and len(values) == len(actual))
        if not observed
        else raw is None,
    )


def run(repo, archive, output, tmp):
    def from_git(path):
        return subprocess.check_output(["git", "-C", repo, "show", f"{REV}:{path}"])

    with (archive / "runtime_evidence/operations.csv").open() as f:
        pairs = [r for r in csv.DictReader(f) if r["module"] == "semver"]
    if len(pairs) != 6 or {r["operation"] for r in pairs} != CASES.keys():
        raise ValueError("Unexpected archived population")
    pin = from_git("pyproject.toml")
    wheel = archive / "experiments/unified" / WHEEL
    if sha(wheel.read_bytes()) != WHEEL_SHA or b'"packaging==26.1"' not in pin:
        raise ValueError("Reference pin mismatch")
    source = from_git("semver/semver.py")
    bench = from_git(BENCH)
    module = tmp / "semver.py"
    module.write_bytes(source)
    sys.path[:0] = [str(wheel.resolve()), str(tmp)]
    import packaging
    import packaging.version as pv

    import semver

    if (
        Path(semver.__file__).resolve() != module
        or pv.Version.__module__ != "packaging.version"
        or semver.Version.__module__ != "semver"
        or packaging.__version__ != "26.1"
        or pv.__file__ != str(wheel.resolve() / "packaging/version.py")
        or pv.Version is semver.Version
    ):
        raise ValueError("Reference or implementation imported from wrong origin")
    identity = dict(
        zerodep_blob_sha256=sha(source),
        zerodep_origin=str(module),
        reference_origin=pv.__file__,
        reference_version=packaging.__version__,
        wheel_sha256=WHEEL_SHA,
    )
    tree = ast.parse(bench)
    tree.body = [s for s in tree.body if isinstance(s, (ast.Assign, ast.ClassDef))]
    env = {"ZdVersion": semver.Version, "PkgVersion": pv.Version}
    normal = compile(tree, BENCH, "exec")
    events = []

    def audit(name, args):
        if name == "open" or name.startswith(("socket.", "subprocess.", "os.")):
            events.append([name, repr(args)])

    sys.addaudithook(audit)
    raw_rows, rows = [], []
    for r in pairs:
        case = r["operation"]
        fixture, parsed, comparator = CASES[case]
        sides = []
        for col, method, cls in [
            ("zd_node", "test_zerodep", semver.Version),
            ("ref_node", "test_packaging", pv.Version),
        ]:
            if r[col] != f"{BENCH}::{case}::{method}" or r["reference"] != "packaging":
                raise ValueError(f"Unexpected archived node: {r[col]}")
            exec(normal, env)
            sides.append(one_side(r[col], fixture, parsed, tree, cls, env, events))
        a, b = sides
        fixture_hash = sha(json.dumps(env[fixture], separators=(",", ":")).encode())
        same = all(
            a[k] == b[k]
            for k in (
                "return_type",
                "public_values",
                "discarded_values",
                "input_before",
            )
        )
        passed = same and all(
            s["expected_output"]
            and s["input_before"] == s["input_after"]
            and not any([s["exception"], s["stdout"], s["stderr"], s["audited_io"]])
            for s in sides
        )
        raw_rows.append(
            dict(
                operation=case,
                fixture_name=fixture,
                fixture=env[fixture],
                fixture_hash=fixture_hash,
                comparator_id=comparator,
                sides=sides,
            )
        )
        rows.append(
            dict(
                zd_node=r["zd_node"],
                ref_node=r["ref_node"],
                result="equivalent" if passed else "discrepant",
                failure_detail=""
                if passed
                else f"Contract violation: inspect raw.json {case}",
                fixture_hash=fixture_hash,
                comparator_id=comparator,
                comparator_justification=WHY[comparator],
                artifacts="semver_replay/contract.md;semver_replay/raw.json;semver_replay/replay.py",
                reviewer="automated replay (no independent human review)",
                output_type=" / ".join(
                    s["return_type"]
                    + (f"[{','.join(s['item_types'])}]" if s["item_types"] else "")
                    for s in sides
                ),
                exception=json.dumps([s["exception"] for s in sides]),
                state_mutation="no observable change"
                if all(s["input_before"] == s["input_after"] for s in sides)
                else "see raw.json",
                io_effects="none observed"
                if all(
                    not any([s["stdout"], s["stderr"], s["audited_io"]]) for s in sides
                )
                else "see raw.json",
                nondeterministic_fields="none in contract",
                import_identity=(
                    "checked pinned git source and independent packaging "
                    "wheel (raw.json)"
                ),
                fixture=f"{BENCH}:{fixture}",
                original_output_check=(
                    "none; historical method discarded benchmark result"
                ),
            )
        )
    output.mkdir(parents=True, exist_ok=True)
    with (output / "raw.json").open("x") as f:
        json.dump(
            dict(
                source_commit=REV,
                benchmark_sha256=sha(bench),
                contract_sha256=sha(
                    Path(__file__).with_name("contract.md").read_bytes()
                ),
                runtime=platform.python_version(),
                executable=sys.executable,
                identity=identity,
                pairs=raw_rows,
            ),
            f,
            indent=1,
        )
        f.write("\n")
    with (output / "rows.csv").open("x", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
    print(
        {k: sum(r["result"] == k for r in rows) for k in ("equivalent", "discrepant")}
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if not sys.flags.isolated or os.environ.get("PYTHONINSPECT"):
        parser.error("run with python -I")
    with tempfile.TemporaryDirectory() as temp:
        run(args.repo.resolve(), args.archive.resolve(), args.out, Path(temp))
