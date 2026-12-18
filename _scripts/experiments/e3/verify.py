"""Check the cohort with an independent traversal of pinned Git blobs."""

import csv
import json
import runpy
import subprocess
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIB = runpy.run_path(str(HERE / "closure.py"))
ROOT = HERE.parents[2]
REV = LIB["REVISION"]


def node(name, *deps):
    return {"deps": deps, "primary_file": name, "files": [name]}


def main():
    walk = LIB["closure"]
    graph = {
        k: node(k, *v) for k, v in {"a": "bc", "b": "d", "c": "d", "d": ""}.items()
    }
    graph["c"]["files"].append("b")
    assert walk(graph, "a") == (list("abcd"), list("abcd"))
    for edge, error in [("a", "cycle"), ("x", "missing module")]:
        graph["d"]["deps"] = [edge]
        try:
            walk(graph, "a")
        except ValueError as exc:
            assert error in str(exc)
        else:
            raise AssertionError(f"did not detect {error}")

    def git(path):
        return subprocess.check_output(["git", "-C", ROOT, "show", f"{REV}:{path}"])

    manifest = json.loads(git("manifest.json"))["modules"]
    survey = (HERE.parent / "results/install_footprint.json").read_bytes()
    assert sha256(survey).hexdigest() == LIB["SURVEY"]
    rows = list(csv.DictReader((HERE / "sibling_closure.csv").read_text().splitlines()))
    assert (
        len(rows) == 39
        and {r["module"] for r in rows} == json.loads(survey)["modules"].keys()
    )
    for row in rows:
        name = row["module"]
        seen = {name}
        while more := {dep for m in seen for dep in manifest[m]["deps"]} - seen:
            seen.update(more)
        files = {f: git(f) for mod in seen for f in manifest[mod]["files"]}
        size = sum(map(len, files.values()))
        entry = len(files[manifest[name]["primary_file"]])
        assert row["status"] == "ok" and row["revision"] == REV
        assert row["modules"].split(";") == sorted(seen)
        assert json.loads(row["file_sha256"]) == {
            k: sha256(v).hexdigest() for k, v in files.items()
        }
        assert list(
            map(
                int,
                [
                    row[k]
                    for k in (
                        "entry_bytes",
                        "sibling_bytes",
                        "closure_bytes",
                        "module_count",
                        "file_count",
                    )
                ],
            )
        ) == [entry, size - entry, size, len(seen), len(files)]
    print("Verified 39 closure rows, file deduplication, missing edges, and cycles.")


if __name__ == "__main__":
    main()
