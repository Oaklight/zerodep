"""Merge replay rows into the 258-row inventory without rerunning historical verdicts."""

import argparse
import csv
from collections import Counter
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("overlay", type=Path, nargs="+")
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).resolve().parent
        / "artifacts"
        / "remaining_pair_audit.csv",
    )
    args = parser.parse_args()
    rows = list(csv.DictReader(args.out.open()))
    key_to_index = {(r["zd_node"], r["ref_node"]): i for i, r in enumerate(rows)}
    for path in args.overlay:
        for r in csv.DictReader(path.open()):
            key = (r["zd_node"], r["ref_node"])
            if key not in key_to_index:
                raise ValueError(f"overlay key not in 258-row cohort: {key}")
            idx = key_to_index[key]
            row = rows[idx]
            row.update(
                {
                    k: v
                    for k, v in r.items()
                    if k in row
                    and k
                    not in (
                        "module",
                        "operation",
                        "source_commit",
                        "historical_reference",
                    )
                }
            )
    with args.out.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(Counter(r["result"] for r in rows))


if __name__ == "__main__":
    main()

# ruff: noqa: E501
