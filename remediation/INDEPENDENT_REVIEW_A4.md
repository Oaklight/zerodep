# Independent review A4 — Workstream A final re-review after A3 fixes

Scope: base `1b01f5b`, branch `fix/production-correctness-remediation`, HEAD `cfc4125` (`cf98c74`, `f0957db`, `cfc4125` after A3 head `d963f7a`). No source edits, commits, pushes, or merges. All test/probe execution used isolated `git archive` trees (`/tmp/a4-review/{base,a2,a3,head}`) on `ts-build02` with `~/miniforge3/envs/zerodep/bin/python` (CPython 3.12.16, PyYAML 6.0.3, python-frontmatter 1.1.0, mistune 3.3.3). Local pytest was not run.

**Verdict: REJECT.** H3-R2, M1-R3, M2-R3 and the listed own-line nested/compact sequence-mapping cases are fixed, and the full suites pass. However, `f0957db`'s parent-indent threading introduced a new root-level block-scalar regression, `manifest.json` carries stale `last_updated` timestamps with an inaccurate current-timestamp claim, and one valid own-line nested form (indicator aligned with the mapping key) remains unhandled.

## Verification performed

- Isolated head archive `/tmp/a4-review/head`:
  - `pytest -q yaml/test_yaml_correctness.py yaml/test_yaml_safe_names.py markdown/test_markdown_correctness.py frontmatter/test_frontmatter_correctness.py skills/test_skills_correctness.py`: **286 passed, 1 skipped** in 0.94s (192 + 94 passed, 1 skipped). Four-suite split: yaml 40, yaml_safe_names 7, markdown 86, frontmatter 59 = 192; matches `REVIEW_NOTES.md:45`.
  - Targeted `test_block_scalar_tab_whitespace_lines_and_shallow_comment_match_reference`, `test_closing_fence_variants_match_reference`, `TestCompareWithReference`: **12 passed**.
  - `zerodep.py manifest --check`: exit 0; `zerodep.py version-check --strict`: exit 0, all modules up-to-date.
  - Manifest `content_hash` for yaml/frontmatter/markdown matches `zerodep._content_hash`; versions `yaml 0.4.5`, `frontmatter 0.3.6`, `markdown 0.4.5`.
  - Pytest plugin probe confirmed the frontmatter test imports real reference `pfm` from site-packages (`/home/pding/miniforge3/envs/zerodep/lib/python3.12/site-packages/frontmatter/__init__.py`), while local `sys.modules["frontmatter"]` remains `/tmp/a4-review/head/frontmatter/frontmatter.py`.
- PyYAML oracle probes:
  - A3 H2-R3 listed own-line cases (`top:\n  a:\n    |...`, `-   a: |2...`, 3-level, comment-only) now match PyYAML; compact sequence-mapping extra-space cases match.
  - Differential fuzz over 4,032 nested/compact constructs: 2,034 PyYAML-valid, 71 head diffs, all pre-existing residual aligned-indicator cases (A3 matched 0 of them).
  - New root regression found; see High finding.
  - H3-R2 fence variants (`--- `, `----`, `---\t`, opening `--- ` / `----`) match real `python-frontmatter`; `_is_closing_fence` (`frontmatter/frontmatter.py:340`) accepts 3+ fence chars with trailing spaces/tabs.
  - Low tab-only / shallow-comment cases (`a: |\n \t \n  x\n`, `a: |\n  \t  \n  x\n`, `a: |\n  \n #c\n`) match PyYAML; `a: | 2` raises `YAMLError`.
- Module docstring `frontmatter/frontmatter.py:47-49` states fenced YAML matches python-frontmatter and JSON/TOML are zerodep extensions; matches behavior and reference.
- No removed test assertions in `d963f7a..HEAD` beyond replacements by oracle loops; no new third-party imports; `yaml`, `markdown` remain stdlib-only, `frontmatter` uses sibling `yaml`.

## Findings

### High — Root block scalars regressed due to `_parse_node(-1)` parent-indent threading
Files: `yaml/yaml.py:252` (`self._parse_node(-1)`), `yaml/yaml.py:291` (`_parse_block_scalar(parent_indent)`), `yaml/yaml.py:572-577` (`content_indent = parent_indent + explicit_indent`, auto `max(parent_indent + 1, max_indent)`).

`parse_stream` parses a root document with `parent_indent=-1`. `f0957db` now passes `-1` into `_parse_block_scalar`, so:
- Explicit root header off-by-one: `load("|2\n  x\n")` returns `' x\n'` (PyYAML `'x\n'`); `load("|1\n x\n")` returns `' x\n'` (PyYAML `'x\n'`); `load(">2\n  a\n  b\n")` returns `' a\n b\n'` (PyYAML `'a b\n'`); `load("|2-\n  x\n")` returns `' x'` (PyYAML `'x'`). Also after a document marker: `load("---\n|2\n  x\n")` returns `' x\n'` vs PyYAML `'x\n'`. A3 head `d963f7a` returned PyYAML-matching values for these cases.
- Auto root header accepts col-0 content/comments that A3 returned empty: `load("|\n#comment\n")` and `load("---\n|\n#comment\n")` return `'#comment\n'` (PyYAML `''`; A3 `''`); `load("|\nfoo\n")` returns `'foo\n'` (PyYAML `ParserError`; A3 `''`).
- Root sequence inline block scalars are unaffected (`- |` passes `indent=0`), so the defect is confined to `_parse_node(-1)` root/non-collection-form fields.

Suggested fix: use a root-indent baseline of `0` for block scalars (clamp `max(parent_indent, 0)` before passing to `_parse_block_scalar`, or pass `0` from `parse_stream`), keeping `-1` only for block collection termination. Add PyYAML-oracle tests for root `|2`, `>2`, `|2-`, `|+2`, `---\n|2`, and root `|` with unindented/comment lines.

### Medium — Valid own-line nested block scalar with indicator aligned to the parent key is still dropped (H2-R3 incomplete)
File: `yaml/yaml.py:406-411` (`_parse_block_mapping` requires `nxt.indent > indent` before `_parse_node`).

Repro: `load("a:\n  b:\n  |\n    x\n  c: 1\n")` returns `{'a': {'b': None}}`; PyYAML returns `{'a': {'b': 'x\n', 'c': 1}}`. This is valid YAML: the `|` indicator may be aligned with key `b` and content indented under it. Same pattern inside sequences fails equivalently. It also affects some of the 71 differential fuzz diffs. This is pre-existing from A3 (not introduced by `f0957db`), but it is the same own-line parent-indentation family as A3 H2-R3 and was not covered by the added tests.

Suggested fix: when a mapping key has an empty value and the next line is a block-scalar indicator (`|` or `>`) with `indent >= indent` (and not deeper mapping content), parse it as the value with the key's parent indentation; add oracle tests for aligned-indicator mapping and sequence forms.

### Medium — Stale manifest `last_updated` for yaml/frontmatter and inaccurate documentation claim
Files: `manifest.json:183` (`frontmatter` `last_updated` `2026-12-15T15:25:54-06:00`), `manifest.json:705` (`yaml` same); `remediation/REVIEW_NOTES.md:38` claims "manifest regenerated after final source commits ... so scoped modules carry current timestamps"; `remediation/DEFECT_REGISTER.md` validation claims final source head.

`f0957db` (committed `2026-12-15T16:17:28-06:00`) is the last commit touching `yaml/yaml.py` and `frontmatter/frontmatter.py`; `_git_last_updated` on the committed worktree returns `2026-12-15T16:17:28-06:00`, but the manifest still stores `bdea33e`'s `15:25:54` timestamp. `manifest --check` passes only because `_MANIFEST_SOURCE_FIELDS` excludes `last_updated`/`generated`. The manifest `generated` value is `22:17:28Z` (the `f0957db` commit time), confirming it was generated before the commit and therefore saw `bdea33e` in `git log`.

Suggested fix: regenerate `manifest.json` from a committed tree whose source files already carry `f0957db` (a fresh commit running `make manifest`), or correct `REVIEW_NOTES.md:38` if timestamps are intentionally stale. Keep `soup` carry-over note as is.

### Low — A3 resolution/honesty table still overstates H2-R3 and root coverage
Files: `remediation/REVIEW_NOTES.md:32` ("A3 finding H2-R3 is fixed in `f0957db`"), `:60`; `remediation/DEFECT_REGISTER.md:9` ("nested/root/sequence/own-line and compact sequence-mapping oracle tests pass").

With the High root regression and Medium aligned-indicator residual, root block scalars are not currently oracle-tested and fail PyYAML for valid explicit-indent forms, and own-line nested coverage is incomplete. Update these statements after fixing the High/Medium items and adding the missing oracle cases; also avoid claiming the test verifies the reference module path literally (it asserts `loads`/`Post` attributes; the path was independently confirmed here).

### Low — Residual permissive malformed-input edges (not new blockers)
- `_scan` strips inline comments before `_block_header` sees the line, so `a: |\t# c\n  y\n` is accepted as header `|` even though PyYAML rejects the tab after `|`.
- `-   a: |2\n    x\n    b: 2\n` is accepted as `[{'a': ''}]` while PyYAML raises `ScannerError`.
- `\r` in dumped strings and `default_flow_style=True` multiline strings remain pre-existing documented limits (`REVIEW_NOTES.md:40`), appropriately noted as not fixed.

## A3 finding disposition

- H2-R3 listed cases + compact sequence-mapping spacing: listed cases fixed; root regression and aligned-indicator residual remain.
- H3-R2 closing fence variants: fixed and verified against real python-frontmatter.
- M1-R3 real reference import + TOML contract: fixed; verified via pytest plugin probe and TOML extension test.
- M2-R3 docstring: fixed.
- M3-R3 honesty: partially fixed; manifest timestamp claim and root/H2 coverage wording remain inaccurate.
- Low tab/shallow comment/header: tab-only lines, shallow comment, `| 2` fixed/tested; permissive comment-tab and malformed compact-header edges remain.
- No oracle weakening; manifest content hashes/versions accurate; `manifest --check` and `version-check --strict` exit 0.
