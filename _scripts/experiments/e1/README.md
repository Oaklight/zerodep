# E1: semantic audit checkpoint

`results/semantic_pair_audit.csv` contains every historical pair in its original order. `results/summary.csv` compares the historical denominator with the new results by historical module regime. Of 301 pairs, 40 met their predeclared consumer contracts, 3 violated them, and 258 have not been replayed. The replay covers all historical pairs in YAML, semver, XML and tabulate. It is a convenience subset, not a sample for estimating the proportion of compatible operations. In particular, no pair from a historically Slower module has been replayed. Do not use this checkpoint to recompute module-level performance verdicts.

The three discrepancies are preserved in `yaml_replay/cases/`: the GitHub Actions dump could not be parsed by the safe reader, the Compose load lost top-level keys, and the Kubernetes stream load returned 10 documents where the reference returned 3. They are failures of the specified fixture contracts. No production changes were made.

## Provenance and interpretation

- The companion paper's `arxiv/runtime_evidence/operations.csv` selects the historical pairs. `nodes.csv` supplies the two timed calls; `modules.csv` supplies historical regimes. The builder checks their SHA-256 hashes and that of `provenance.json`. The fixture source is zerodep commit `4e731c6b0481b6a36e74ea8baeb0343d38a2b836`, not this checkout's HEAD. The original 301 pairs, 29/36 module verdict, and 14/17 Mixed verdict remain historical evidence.
- `release_install_excerpt.txt` is the three printable installation/resolution lines from [release benchmark job 150877306290](https://github.com/Oaklight/zerodep/actions/runs/49050232144/job/150877306290). The job metadata reports the same source commit. Every selected reference has an installed version in that log, including packages that had only a lower bound in the release requirements. An installed version does not establish which callable an original process imported.
- Each replay directory contains its predeclared contract, script, observations and fixture material or a pinned recipe. Check the contract for each fixture hash convention. `equivalent` means that exact consumer contract passed in the recorded replay environment, not that the libraries are interchangeable. Historical methods in the replay subset did not check the paired outputs. The new replay is untimed; it does not reproduce historical throughput or the historical Python environment.
- Path references in replay rows are relative to `e1/`. For pending rows, use the node IDs, source lines, timed calls and parameter IDs to design a comparator; blank fixture hashes and `not assessed` fields mean no observation, not empty output or an absence of effects. Reviewer labels identify automated checks, not human sign-off.

## Reproduce

From the zerodep repository root, with the companion paper checkout next to it:

```bash
E=_scripts/experiments/e1
A=../zerodep-paper/arxiv/runtime_evidence
conda run -n zerodep python -I "$E/build_ledger.py" "$A" /tmp/e1-new-ledger \
  "$E"/*_replay/rows.csv "$E"/text_replay/*/rows.csv
```

Use a new destination. To repeat the XML and table comparisons, run `conda run -n zerodep python -I "$E/text_replay/replay.py" xml "$A/operations.csv" /tmp/new-xml`; substitute `tabulate` and another new directory for the table comparison. See `yaml_replay/PROTOCOL.md` and `semver_replay/contract.md` for their replay commands.

Protocol log: this checkpoint stages E1 by module; it does not narrow the historical population. Record runtime differences as replay context. No comparator was relaxed in response to a failed case. Further batches need their own predeclared contracts and independent import checks before a pending row can change status.
