"""Regenerate the stratified summary from the current remaining-cohort ledger."""

import csv
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ART = HERE / "artifacts"
RESULTS = ("equivalent", "discrepant", "unverified", "not_replayable")


def main():
    rows = list(csv.DictReader((ART / "remaining_pair_audit.csv").open()))
    if len(rows) != 258:
        raise SystemExit(f"expected 258 remaining rows, found {len(rows)}")
    with (ART / "summary.csv").open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["historical_module_regime", "remaining_pairs", *RESULTS])
        for regime in ("Faster", "Parity", "Slower", "Mixed", "All"):
            selected = [
                r for r in rows if regime == "All" or r["historical_regime"] == regime
            ]
            counts = Counter(r["result"] for r in selected)
            writer.writerow([regime, len(selected), *(counts[k] for k in RESULTS)])
    print(Counter(r["result"] for r in rows))


if __name__ == "__main__":
    main()

# ruff: noqa: E501
