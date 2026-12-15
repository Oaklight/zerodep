"""Verify the remaining 258-row ledger excludes the 43 audited pairs."""

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
ART = HERE / "artifacts"


def main():
    original = list(csv.DictReader((ART / "semantic_pair_audit.csv").open()))
    remaining = list(csv.DictReader((ART / "remaining_pair_audit.csv").open()))
    assert len(original) == 301 and len(remaining) == 258
    done = {
        (r["zd_node"], r["ref_node"]) for r in original if r["result"] != "unverified"
    }
    current = {(r["zd_node"], r["ref_node"]) for r in remaining}
    assert len(done) == 43 and not done & current
    assert current <= {(r["zd_node"], r["ref_node"]) for r in original}
    print("Verified 258 distinct remaining pairs exclude the 43 already-audited pairs.")


if __name__ == "__main__":
    main()

# ruff: noqa: E501
