"""Replay the pinned XML or grid-table methods, without timing."""

import argparse
import base64
import contextlib
import csv
import gzip
import hashlib
import io
import json
import platform
import runpy
import subprocess
import sys
import tempfile
from importlib import metadata
from pathlib import Path

REV = "4e731c6b0481b6a36e74ea8baeb0343d38a2b836"
REF = {"xml": ("xmltodict", "1.0.4"), "tabulate": ("tabulate", "0.10.0")}
HERE = Path(__file__).resolve().parent


def dump(obj):
    return json.dumps(
        obj, ensure_ascii=False, allow_nan=False, sort_keys=True, separators=(",", ":")
    )


def sha(data):
    return hashlib.sha256(data).hexdigest()


def _origin(fn, dist, local):
    path = Path(fn.__code__.co_filename).resolve()
    digest = sha(path.read_bytes())
    if local is not None:
        if path != local or digest != sha(local.read_bytes()):
            raise ValueError(f"Wrong implementation: {path}")
        return f"git:{REV}:{local.parent.name}/{local.name} sha256:{digest}"
    for item in dist.files or []:
        if item.locate().resolve() != path:
            continue
        b64 = base64.urlsafe_b64encode(bytes.fromhex(digest)).decode().rstrip("=")
        if item.hash and item.hash.mode == "sha256" and item.hash.value == b64:
            return f"{dist.metadata['Name']}=={dist.version}:{item} sha256:{digest}"
    raise ValueError(f"Reference not verified by distribution RECORD: {path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("module", choices=REF)
    parser.add_argument("operations", type=Path)
    parser.add_argument(
        "output",
        type=Path,
        help="New directory; raw.json.gz and rows.csv are written here.",
    )
    args = parser.parse_args()
    if not sys.flags.isolated:
        parser.error("run with python -I")
    mod = args.module
    ref, version = REF[mod]
    dist = metadata.distribution(ref)
    if dist.version != version:
        parser.error(f"{ref}=={version} required, found {dist.version}")
    with args.operations.open() as stream:
        ops = [r for r in csv.DictReader(stream) if r["module"] == mod]
    if len(ops) != (6 if mod == "xml" else 3):
        raise ValueError("Incomplete historical selection")
    raw, rows, active = [], [], []

    def audit(event, params):
        if active and (
            event == "open" or event.startswith(("socket.", "subprocess.", "os."))
        ):
            active[0].append([event, repr(params)])

    sys.addaudithook(audit)
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp) / mod
        folder.mkdir()
        local = folder / f"{mod}.py"
        bench = folder / f"test_{mod}_benchmark.py"
        for path in [local, bench]:
            path.write_bytes(
                subprocess.check_output(
                    ["git", "-C", HERE, "show", f"{REV}:{mod}/{path.name}"]
                )
            )
        suite = runpy.run_path(str(bench))
        for op in ops:
            pair = []
            for side in ["zd_node", "ref_node"]:
                _, cls, method = op[side].split("::")

                def capture(fn, *a, **kw):
                    origin = _origin(fn, dist, local if side == "zd_node" else None)
                    before = dump([a, kw])
                    out, err, events = io.StringIO(), io.StringIO(), []
                    exc, result = None, None
                    with (
                        contextlib.redirect_stdout(out),
                        contextlib.redirect_stderr(err),
                    ):
                        active.append(events)
                        try:
                            result = fn(*a, **kw)
                        except Exception as ex:
                            exc = [type(ex).__qualname__, str(ex)]
                        finally:
                            active.clear()
                    pair.append(
                        dict(
                            node=op[side],
                            origin=origin,
                            entry=fn.__qualname__,
                            args=json.loads(before),
                            args_after=json.loads(dump([a, kw])),
                            result=result,
                            exception=exc,
                            output_type=type(result).__name__,
                            stdout=out.getvalue(),
                            stderr=err.getvalue(),
                            events=events,
                        )
                    )
                    return result

                getattr(suite[cls](), method)(capture)
            a, b = pair
            tree = mod == "xml" and cls.startswith("TestParse")
            kind = dict if tree else str
            checks = dict(
                identical_fixture=dump(a["args"]) == dump(b["args"]),
                success=all(r["exception"] is None for r in pair),
                output_type=all(type(r["result"]) is kind for r in pair),
                value=dump(a["result"]) == dump(b["result"]),
                unchanged=all(dump(r["args"]) == dump(r["args_after"]) for r in pair),
                io=not any(r["stdout"] or r["stderr"] or r["events"] for r in pair),
            )
            failed = ", ".join(k for k, v in checks.items() if not v)
            result = "discrepant" if failed else "equivalent"
            if not checks["identical_fixture"] or not checks["io"]:
                result = "unverified"
            raw.append(dict(operation=op["operation"], sides=pair, checks=checks))
            rows.append(
                dict(
                    zd_node=a["node"],
                    ref_node=b["node"],
                    result=result,
                    failure_detail=failed,
                    fixture_hash=sha(dump(a["args"]).encode()),
                    comparator_id="json-tree-v1" if tree else "utf8-text-v1",
                    comparator_justification=(
                        "Mapping consumer reads typed tree and list order."
                    )
                    if tree
                    else "Verbatim text consumer preserves UTF-8 bytes.",
                    artifacts=f"text_replay/{mod}/raw.json.gz",
                    reviewer="automated E1 replay; no independent human review",
                    output_type=f"{a['output_type']} / {b['output_type']}",
                    exception=dump([r["exception"] for r in pair]),
                    state_mutation="no argument change"
                    if checks["unchanged"]
                    else "argument mutation",
                    io_effects="no console or audited I/O events"
                    if checks["io"]
                    else "see raw events",
                    nondeterministic_fields="none excluded",
                    import_identity=" | ".join(r["origin"] for r in pair),
                    fixture="raw sides[].args; SHA-256 compact sorted JSON UTF-8",
                    original_output_check="none in selected timed methods",
                )
            )
    args.output.mkdir(parents=True, exist_ok=False)
    evidence = dict(
        python=sys.version,
        platform=platform.platform(),
        contract_sha256=sha((HERE / "contract.md").read_bytes()),
        optional_wcwidth=metadata.version("wcwidth") if mod == "tabulate" else None,
        pairs=raw,
    )
    (args.output / "raw.json.gz").write_bytes(
        gzip.compress(dump(evidence).encode(), mtime=0)
    )
    with (args.output / "rows.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    for r in rows:
        print(r["zd_node"], r["result"], r["failure_detail"])


if __name__ == "__main__":
    main()
