"""Measure mcp's sibling closure from pinned Git blobs, same methodology as
e3/closure.py, but at the current working-tree HEAD rather than the frozen
September survey revision (4e731c6b...), because mcp postdates that revision
and has no row in e3/sibling_closure.csv or results/install_footprint.json.

Deliberately a separate file, not an append to e3/sibling_closure.csv: that
file is pinned to one revision and checksum-verified against one frozen
39-module survey (see closure.py's SURVEY/MANIFEST digests); mixing a
different revision into it would break that invariant silently.
"""

import csv
import hashlib
import json
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent.parent.parent


def digest(data):
    return hashlib.sha256(data).hexdigest()


def closure(modules, root):
    visited, files = set(), set()

    def visit(name, parents):
        path = (*parents, name)
        if name in parents:
            raise ValueError("cycle: " + " -> ".join(path))
        if name not in modules:
            raise ValueError("missing module: " + " -> ".join(path))
        if name in visited:
            return
        node = modules[name]
        for dep in node["deps"]:
            visit(dep, path)
        visited.add(name)
        files.add(node["primary_file"])

    visit(root, ())
    return sorted(visited), sorted(files)


def main():
    revision = subprocess.check_output(["git", "-C", REPO, "rev-parse", "HEAD"]).decode().strip()

    @lru_cache(None)
    def blob(path):
        return subprocess.check_output(["git", "-C", REPO, "cat-file", "blob", f"{revision}:{path}"])

    manifest = json.loads(blob("manifest.json"))["modules"]
    tracked = ["manifest.json"] + sorted(manifest[dep]["primary_file"] for dep in closure(manifest, "mcp")[0])
    dirty = subprocess.check_output(["git", "-C", REPO, "status", "--porcelain", *tracked]).decode().strip()
    if dirty:
        raise SystemExit(f"blobs this closure reads are dirty; refusing to claim they are at HEAD:\n{dirty}")
    names, files = closure(manifest, "mcp")
    total = sum(len(blob(path)) for path in files)
    entry = len(blob(manifest["mcp"]["primary_file"]))
    hashes = {path: digest(blob(path)) for path in files}

    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(
        (
            "module", "revision", "status", "entry_bytes", "sibling_bytes",
            "closure_bytes", "module_count", "file_count", "modules",
            "file_sha256", "error",
        )
    )
    writer.writerow(
        (
            "mcp", revision, "ok", entry, total - entry, total,
            len(names), len(files), ";".join(names),
            json.dumps(hashes, sort_keys=True), "",
        )
    )


if __name__ == "__main__":
    main()
