"""Reconcile the two E3 summaries with the six saved command environments."""

import argparse
import hashlib
import json
from pathlib import Path


def _load(path):
    return json.loads(path.read_bytes())


def _require(ok, label):
    if not ok:
        raise ValueError(label)


def verify(root):
    """Verify installed payload totals, parser identities and CLI observations."""
    raw = root / "trials"
    inputs = _load(raw / "inputs.json")
    wheel = _load(root / "reference-wheel.json")["wheel"]
    _require(inputs["wheel_sha256"] == wheel["digests"]["sha256"], "wheel hash")
    _require(inputs["wheel"] == wheel["filename"], "wheel filename")
    result = _load(root / "application_dependency_diff.json")
    trials = _load(raw / "application_dependency_diff.json")["trials"]
    _require(result["status"] == "measured" and result["trials"] == trials, "summary")
    _require([row["trial"] for row in trials] == [1, 2, 3], "trial coverage")
    for row in trials:
        manifests, outputs = [], []
        for arm in ("before", "after"):
            directory = raw / f"{row['trial']}-{arm}"
            env = _load(directory / "environment.json")
            _require(env["interpreter_sha256"] == inputs["interpreter_sha256"], arm)
            files = env["files"]
            total = sum(item["counted_bytes"] for item in files.values())
            _require(total == env["bytes"] == row[f"{arm}_bytes"], "payload bytes")
            _require(env["parser_origin"] in files, "parser file absent")
            expected = {"pyyaml": "6.0.3"} if arm == "before" else {}
            _require(env["distributions"] == expected, "distribution inventory")
            pos, neg = (
                _load(directory / f"{k}.json") for k in ("positive", "negative")
            )
            _require(pos["exit"] == 0 and not pos["stderr"], "positive control")
            _require(neg["exit"] == 1, "negative control")
            outputs.append((pos, neg))
            manifests.append((directory / "manifest.json").read_bytes())
        _require(outputs[0] == outputs[1], "stdout/stderr/exit differ")
        _require(manifests[0] == manifests[1], "manifest bytes differ")
        _require(
            hashlib.sha256(manifests[0]).hexdigest() == row["manifest_sha256"],
            "manifest digest",
        )
        _require(
            row["before_bytes"] + row["delta_bytes"] == row["after_bytes"], "byte delta"
        )
        _require(row["removed"] == ["pyyaml"] and row["added"] == [], "package delta")
    print("Verified three trial pairs: inventories, CLI outputs and manifests.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, nargs="?", default=Path(__file__).parent)
    verify(parser.parse_args().root)
