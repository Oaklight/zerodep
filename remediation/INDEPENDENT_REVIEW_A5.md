# Independent review A5 — Workstream A final re-review after A4 fixes

Scope: base `1b01f5b`, branch `fix/production-correctness-remediation`, HEAD `2141cc1` (`b5f3576`, `132e2bb`, `2141cc1` after A4 head `cfc4125`). No source edits, commits, pushes, or merges. All test/probe execution used an isolated `git bundle` clone and detached worktrees (`/tmp/a5-review/{base,a4,head,repo}`) on `ts-build02` with `~/miniforge3/envs/zerodep/bin/python` (CPython 3.12.16, PyYAML 6.0.3, python-frontmatter 1.1.0, mistune 3.3.3). Local pytest was not run.

**Verdict: APPROVE.**

All findings reported in A4 are resolved without regressions in the tested scope.

## Verification performed

- Isolated head worktree `/tmp/a5-review/head`:
  - `pytest -q yaml/test_yaml_correctness.py yaml/test_yaml_safe_names.py markdown/test_markdown_correctness.py frontmatter/test_frontmatter_correctness.py`: **195 passed** (43 + 7 + 86 + 59, matching `REVIEW_NOTES.md`).
  - `pytest -q skills/test_skills_correctness.py`: **94 passed, 1 skipped**.
  - New tests `test_root_block_scalar_explicit_and_marker_indent_match_reference`, `test_root_block_scalar_unindented_and_comment_lines_match_reference`, `test_aligned_indicator_own_line_block_scalars_match_reference`: 3 passed.
  - `zerodep.py manifest --check`: exit 0; `zerodep.py version-check --strict`: exit 0, all modules up-to-date.
  - Manifest `content_hash` matches `zerodep._content_hash` for `yaml` (0.4.6), `markdown` (0.4.5), `frontmatter` (0.3.6), `soup` (0.9.1). `last_updated` matches `git log` for each primary file: `yaml` `2026-12-15T16:37:47-06:00` (`132e2bb`), `frontmatter` `16:17:28-06:00` (`f0957db`), `markdown` `15:01:53-06:00` (`0dba03e`), `soup` `2026-12-12T01:24:16-06:00` (`632781b`, base staleness carry-over with source and hash unchanged). Manifest `generated` `22:37:49Z` is after `132e2bb` commit time.
- A4 exact repro cases (head vs PyYAML, A4 compared for regression):
  - Root explicit/marker: `|2\n  x\n` -> `'x\n'`; `|1\n x\n` -> `'x\n'`; `>2\n  a\n  b\n` -> `'a b\n'`; `|2-\n  x\n` -> `'x'`; `|+2\n  x\n` -> `'x\n'`; `---\n|2\n  x\n` -> `'x\n'`. All match PyYAML; A4 differed on each.
  - Root auto/comment: `|\n#comment\n` and `---\n|\n#comment\n` -> `''` (match PyYAML); `|\nfoo\n` -> `''` (PyYAML raises ParserError; subset returns empty document as documented in test comment, matching A3 behavior).
  - Aligned-indicator own-line: `a:\n  b:\n  |\n    x\n  c: 1\n`, `|2` variant, `>` folded variant, comment-only `a:\n  b:\n  |\n  # c\n  c: 1\n`, sequence `a:\n  -\n  |\n    x\n  - y\n`, `|2` sequence variant, 3-level `a:\n  b:\n    c:\n    |2\n      x\n  d: 1\n` all match PyYAML; A4 returned `None` for these.
- Differential probes:
  - A4 `fuzz3.py` (4,312 nested/compact layouts) with A4 vs head: **0 regressions** (A4 matched PyYAML, head differs). Changed-but-not-fixed: 83 cases, all head returns `"err"` where PyYAML returns `"err"` too (only exception name/detail differs); no head mismatch on PyYAML-valid input.
  - A4 `nested_valid2.py` (4,032 nested/compact constructs): 2,034 PyYAML-valid; **0 head diffs** (A4 had 71).
  - Own 3,552-case differential across root, aligned-indicator, nested, inline, compact layouts: **718 cases fixed** (A4 diff, head now matches PyYAML), **0 regressions**. Remaining 1,389 diffs: 1,256 are PyYAML-error inputs where head is permissive/different (pre-existing subset behavior; 0 valid-case diffs); 133 are `root_noeol` cases with no trailing newline at EOF (`|\n  x` expected `'x'`, head `'x\n'`), all pre-existing in both base and A4 (130/133 also differ in base), not introduced by `132e2bb`.
  - Aligned-indicator aligned-bucket exhaustive (`hind` 0/2/4/6, content indent 1..8, map/sequence/3-level/compact): remaining valid-input diffs **0**; all remaining diffs are PyYAML-invalid inputs.
- Edge probes: mixed mapping/sequence aligned indicator, multiple aligned scalars, aligned-with-root-key `a:\n|\n  x\nb: 1\n`, aligned de-chomp `|-`, keep `|+`, comment header `| # c`, folded `>2`, blank lines, sibling mappings and sequences after aligned scalar: all match PyYAML. Residual permissive subset edges remain as documented (`a: |\t# c`, malformed `-   a: |2`).
- Docs/version accuracy:
  - Version bump chain in `REVIEW_NOTES.md` matches git: `1b01f5b` (0.4.0/0.4.1/0.3.1) through `132e2bb` (0.4.6/0.4.5/0.3.6); release notes list final versions correctly.
  - `REVIEW_NOTES.md` verification counts match measured 195/94+1-skip; manifest timestamp/normalization statements accurate; residual edges and 3.10/unverified external corpus limits stated honestly.
  - Module docstrings: `frontmatter/frontmatter.py` correctly states YAML matches python-frontmatter and JSON/TOML are zerodep extensions (verified against installed python-frontmatter 1.1.0).
  - No out-of-scope source changes since base: only `yaml/`, `markdown/`, `frontmatter/`, tests, `manifest.json`, and `remediation/`. No new third-party source imports; `yaml`/`markdown` remain stdlib-only.

## Findings

### Low — Minor test-name/docstring wording for root unindented case
`yaml/test_yaml_correctness.py:573-579` names the test `test_root_block_scalar_unindented_and_comment_lines_match_reference`, but the `|\nfoo\n` assertion is not compared to PyYAML (PyYAML raises `ParserError`); it hard-codes `""`. `remediation/REVIEW_NOTES.md:82` likewise says "unindented-line behavior covered against PyYAML oracle." The test comment explains the divergence, so this is wording only and matches the documented subset contract. Suggested fix (non-blocking, optional): reword the claim to "comment-only behavior compared to PyYAML; unindented plain scalar returns empty document per subset contract after PyYAML rejects it."

## A4 finding disposition

- High root block-scalar regression: fixed by `max(parent_indent, 0)` in `_parse_block_scalar` (`yaml/yaml.py:520`); all A4 repro cases and 486 differential root cases now match PyYAML; 0 regressions vs A4.
- Medium aligned-indicator own-line scalar dropped: fixed in `_parse_block_mapping` (`yaml/yaml.py:412-417`) and `_parse_sequence_item` (`yaml/yaml.py:471-472`); all A4 repros and exhaustive aligned-indicator valid cases match PyYAML; 0 valid-case diffs.
- Medium stale manifest timestamps: fixed; `manifest.json` regenerated after `132e2bb`, all four `last_updated` values match `git log`, hashes match source, `manifest --check` and `version-check --strict` exit 0.
- Low A3 resolution/honesty table: updated; root/aligned-indicator coverage now present; residual permissive edges and pre-existing `\r`/flow-style limits documented. Only the minor test-name wording above remains.
- A4 residual permissive edges (`a: |\t# c`, `-   a: |2`): unchanged and documented; not new blockers.
