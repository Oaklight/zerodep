# E1 remaining-cohort semantic audit — checkpoint

Cohort: the 258 pairs disjoint from the 43 pairs in the staged E1 ledger. The
original 301-row ledger is preserved unchanged in `artifacts/semantic_pair_audit.csv`;
the historical 301-pair denominator and module verdicts are unchanged. All source
and fixture extraction uses commit `4e731c6b0481b6a36e74ea8baeb0343d38a2b836`.

## Current outcome

Executed fresh-process, untimed captures for 54 of 258 pairs (11 deterministic
modules). Results: **47 equivalent, 7 discrepant, 204 unverified**. The 204
remaining pairs have no new semantic verdict; they are not treated as passing.
Complete replay batches are `artifacts/replays/batch2/` (41 pairs) and
`artifacts/replays/batch3/` (13 pairs); the prior 21-pair draft was superseded.

| Module | Pairs | Result | Contract / finding |
|---|---:|---|---|
| diff | 3 | 3 equivalent | Typed structural comparison of patch files, hunks, coordinates and lines; concrete wrapper classes ignored. |
| dotenv | 3 | 3 equivalent | Typed dotenv mapping equality. |
| jsonx | 9 | 9 equivalent | Typed JSON-compatible mapping/list equality. |
| cache | 10 | 10 equivalent | Public cache operation return/state snapshots. |
| markdown | 5 | 5 equivalent | Exact UTF-8 rendered HTML text. |
| validate | 5 | 4 equivalent, 1 discrepant | Public validation values agree except schema generation: `TestBenchmarkJsonSchema` includes differing generated `title` fields (`ConstrainedTD` vs `ConstrainedPydantic`, and nested `Name`/`Price`/`Quantity` titles). This is a schema-output discrepancy under the declared typed return contract, not a performance verdict. |
| config | 4 | 4 equivalent | Typed values from env lookup and cast calls. |
| sse | 3 | 3 equivalent | Typed parsed event sequences (public event/data/id/retry fields). |
| structlog | 4 | 4 equivalent | Rendered log output text/captured output. |
| jsonschema | 2 | 2 equivalent | Validation result for frozen schema and instance. |
| frontmatter | 6 | 6 discrepant | Exact document/text comparison finds trailing-newline differences. Parse side: zerodep content retains `\n` where reference Post content omits it. Serialize side: zerodep emits one newline before body while reference emits a blank line (`---\n\nA short post.`). Both are preserved as observed discrepancies. |

## Reproducibility and limits

- `audit.py` inventories the immutable 258-row cohort and refuses a changed
  historical digest. `verify_scope.py` proves the cohort excludes the 43 original
  audited pairs. `worker.py` captures one historical benchmark side in a fresh
  isolated process and records import origins, callable names, argument snapshots,
  output types and raw values; `run_audit.py` executes both sides and applies
  module-specific consumer contracts; `merge_results.py` merges only rows keyed
  to the 258-pair inventory.
- The 54 executed pairs are not a statistical sample of the remaining 204. No
  estimate of overall substitutability should be inferred. In particular,
  protocol/network, image, multiprocessing, optional-reference, and stateful
  workloads remain unverified without predeclared fixtures and appropriate isolated
  references.
- Replay uses the project test host (`ts-build02`) Python environment and does not
  run or reproduce historical benchmark timings. Committed rows point to
  repository-relative evidence (`artifacts/replays/batch2/raw.jsonl` and
  `artifacts/replays/batch3/raw.jsonl`); both raw JSONL files preserve pre-fix
  observations and are provenance, not production test oracles. Entries with missing reference installations or harness failures remain
  `unverified` rather than passing.
- Current stratified summary in `artifacts/summary.csv`: Faster 5/0/10, Parity
  13/6/22, Slower 0/0/39, Mixed 29/1/133 (equivalent/discrepant/unverified), total
  **47/7/204** out of 258. No `not_replayable` verdict is recorded yet.
- Workstream A classification proposal: `frontmatter` newline discrepancies are
  supported-contract candidates (parse retains a trailing newline; serialize emits
  `---\n\n` before body) and need independent adjudication; `validate`
  `TestBenchmarkJsonSchema` title differences are an output-identity discrepancy
  that may be a comparator/schema-metadata issue rather than a behavioral defect,
  so retain as `discrepant` pending review. No production fix is included here.
- No production module, frozen research snapshot, historical benchmark record, or
  E1-E3 archive was modified. No merge or push was performed.
