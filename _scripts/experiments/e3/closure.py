"""Measure sibling closures from pinned Git blobs without importing any module."""

import argparse
import csv
import hashlib
import json
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

REVISION = "4e731c6b0481b6a36e74ea8baeb0343d38a2b836"
SURVEY = "df05ea1af0f0f83f514c3f346a50a467ef4ed0bd7bab0e0dbb0080dbc80bd9de"
MANIFEST = "0f943e9ac91c24d73c0e4533ad9f0cdba59a40ce779ed1e54dba84386b2f7ae0"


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
        if node["primary_file"] not in node["files"]:
            raise ValueError(f"{name}: missing primary file in manifest")
        for dep in node["deps"]:
            visit(dep, path)
        visited.add(name)
        files.update(node["files"])

    visit(root, ())
    return sorted(visited), sorted(files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("survey", type=Path)
    args = parser.parse_args()

    @lru_cache(None)
    def blob(path):
        return subprocess.check_output(
            ["git", "-C", args.repo, "cat-file", "blob", f"{REVISION}:{path}"]
        )

    raw, manifest = args.survey.read_bytes(), blob("manifest.json")
    if digest(raw) != SURVEY or digest(manifest) != MANIFEST:
        raise ValueError("survey or manifest checksum mismatch")
    cohort, modules = json.loads(raw)["modules"], json.loads(manifest)["modules"]
    if len(cohort) != 39:
        raise ValueError("expected 39 survey modules")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(
        (
            "module",
            "revision",
            "status",
            "entry_bytes",
            "sibling_bytes",
            "closure_bytes",
            "module_count",
            "file_count",
            "modules",
            "file_sha256",
            "error",
        )
    )
    failed = False
    for name in sorted(cohort):
        try:
            names, files = closure(modules, name)
            total = sum(len(blob(path)) for path in files)
            entry = len(blob(modules[name]["primary_file"]))
            hashes = {path: digest(blob(path)) for path in files}
            writer.writerow(
                (
                    name,
                    REVISION,
                    "ok",
                    entry,
                    total - entry,
                    total,
                    len(names),
                    len(files),
                    ";".join(names),
                    json.dumps(hashes, sort_keys=True),
                    "",
                )
            )
        except (ValueError, KeyError, subprocess.CalledProcessError) as exc:
            failed = True
            writer.writerow(
                (name, REVISION, "blocked", "", "", "", "", "", "", "", str(exc))
            )
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
