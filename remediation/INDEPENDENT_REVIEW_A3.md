# Independent review A3 — production correctness remediation final re-review

Scope: base `1b01f5b`, Workstream A branch `fix/production-correctness-remediation` in worktree `/home/pding/projects/zerodep-worktrees/production-correctness-remediation`, current HEAD `d963f7a`. Reviewed all commits after A2's head `80d5d5a`: `0dba03e`, `d8dd381`, `ef669c9`, `a3f96b2`, `460ca4e`, `ffd65a7`, `bdea33e`, `d963f7a`, plus the full diff `1b01f5b..HEAD` for context. No source files were edited, no git commits/pushes/merges were performed, and no local pytest was run. All test and probe execution used isolated `git archive` trees on `ts-build02` with `~/miniforge3/envs/zerodep/bin/python` (CPython 3.12.16, PyYAML 6.0.3, mistune 3.3.3, markdown-it 4.3.0).

**Verdict: REJECT.** The A2 target fixes for inline nested block scalars, multiline dump edge cases, Markdown ATX headings, and most evidence/version/manifest items are verified. However, H2 remains incomplete for own-line nested block scalars (with a regression relative to A2 for explicit indentation), a new regression in `frontmatter._split_fenced` drops metadata for valid closing fences with trailing whitespace or 4+ dashes, and the new frontmatter reference test is self-referential because `pfm` resolves to the local zerodep module rather than python-frontmatter.

## Verification performed (ts-build02, isolated archives)

- Archives: `base` = `1b01f5b`, `a2base` = `80d5d5a`, `head` = `d963f7a`, exported with `git archive` and unpacked under `/tmp/a3-review/` on `ts-build02`.
- Tests:
  - Head `d963f7a` four suites (`yaml/test_yaml_correctness.py yaml/test_yaml_safe_names.py markdown/test_markdown_correctness.py frontmatter/test_frontmatter_correctness.py`): **187 passed** in 0.48s (37 + 7 + 86 + 57). `skills/test_skills_correctness.py`: **94 passed, 1 skipped**. Matches `REVIEW_NOTES.md:45`.
  - Base `1b01f5b` four suites: **149 passed** (matches `before-correctness.log`). A2 head `80d5d5a` four suites: **174 passed**.
  - Head test files copied onto base sources: **32 failed, 155 passed**. Head test files copied onto A2 sources: **11 failed, 176 passed** (A2 failures include the folded/header/frontmatter tests added later plus the unfixed frontmatter JSON-dumps assertion).
- Repo checks on head archive: `zerodep.py manifest --check` exit 0; `zerodep.py version-check --strict` exit 0; all 52 manifest `content_hash` values match `zerodep._content_hash` of primary files.
- YAML PyYAML oracle probes:
  - A2 inline cases fixed: `top:\n  a: |\n  b: 2\n` -> `{'top': {'a': '', 'b': 2}}`; `top:\n  - |\n  - y\n` -> `{'top': ['', 'y']}`; nested sequence-mapping cases match PyYAML; root empty/comment cases match.
  - H3 listed values (`"\n"`, `"x\ny\n  \n"`, `"\tfoo\nbar\n"`, `[{"a": "  x\ny\n"}]`, `{"a": {"b": "  x\ny\n"}}`, `line1\nline2`, `line1\nline2\n\n`) round-trip with both PyYAML and zerodep; `indent=4` cases also pass.
  - Folded/literal fuzz over 2,064 constructs (headers `|`, `>`, `|-`, `>-`, `|+`, `>+`, `|2`, `>2`; 1–3 content lines) found 0 value differences where PyYAML accepted; a wider 11,704-case grammar with whitespace-only lines containing tabs found residual differences (see Low findings).
  - Own-line nested block scalar probes still fail; see High H2.
- Markdown probes: 25 explicit ATX cases and 22,620 generated ATX heading combinations matched `mistune.html` with 0 differences. `markdown-it` CommonMark checks for the E4.2 heading examples matched except the documented example 69 `<pre><code># foo</code></pre>` trailing-newline boundary; pre-existing list-continuation differences (`- foo\n    bar\n`, `1. x\n   y\n`) remain and are out of scope.
- Frontmatter probes against installed python-frontmatter:
  - Fenced YAML whitespace cases (`body`, leading blank line, internal indentation, `  body  `, adjacent `---\n---\nbody`, serialization blank line and outer strip) match reference.
  - Reference does not detect `+++` TOML as frontmatter (`loads('+++\ntitle = "x"\n+++\n  body  \n')` -> `{}`, whole text as content); zerodep's TOML behavior is an extension.
  - New regression on closing fence forms; see High H3.
- Evidence checks: `d87851f` raw benchmark JSON SHA-256 digests match `SHA256SUMS` all six files; `benchmark-summary.json` matches every raw fullname, mean, and round count exactly (0 errors); >5% changes recompute to YAML 23/56, Markdown 2/10, frontmatter 0/12, and 19/56 excluding the four fixture-dump items; raw timestamps match stated post-fix (19:14:42–19:14:56Z) and baseline (19:18:00–19:18:14Z) order; tree hashes match git (`1b01f5b` tree `3eb6a3640921eb2991042523f41fcce04be5dd34`, `b4dc03d` tree `25c093ae38a580ab359174626484e877b68bc589`); fixture repr lengths confirmed (Docker Compose 49 vs 2932, K8s 1384 vs 4109); GitHub Actions dump is PyYAML-safe-loadable and typed-tree equal; Kubernetes `load_all` yields 3 documents equal to PyYAML `safe_load_all`.
- Manifest/version: source and manifest final versions match (`yaml 0.4.4`, `markdown 0.4.5`, `frontmatter 0.3.5`); bump chain matches git; manifest `last_updated` for yaml/frontmatter is `15:25:54` (bdea33e) and markdown `15:01:53` (0dba03e); inherited `soup.last_updated` carry-over is explained at `REVIEW_NOTES.md:49`.

## High severity

### H2-R3 (remaining H2): Own-line nested block scalars still consume siblings and corrupt indentation; explicit-indent behavior regressed from A2
`yaml/yaml.py:271-303` (`_parse_node` ignores its `parent_indent` for the block-scalar branch at lines 289-291), `yaml/yaml.py:481-486` (`_parse_block_scalar` hard-codes `parent_indent=0`), `yaml/yaml.py:514-562` (`_collect_scalar_lines`), and `yaml/yaml.py:595-610`.

The A2 fix threaded `parent_indent` through inline value callers (`_parse_inline_value` at `367-377`, mapping at `405`, sequence mapping at `426`, sequence item at `455-458`), but the own-line form (`key:\n  |...\n`) reaches `_parse_node` -> `_parse_block_scalar`, which passes `0` and loses the enclosing mapping/sequence indent. Confirmed on head vs PyYAML:

- `load("top:\n  a:\n    |\n  b: 2\n")` -> `{'top': {'a': 'b: 2\n'}}`; PyYAML -> `{'top': {'a': '', 'b': 2}}`. Sibling `b` lost.
- `load("top:\n  a:\n    |2\n  b: 2\n")` -> `{'top': {'a': 'b: 2\n'}}`; PyYAML -> `{'top': {'a': '', 'b': 2}}`. Sibling lost.
- `load("top:\n  a:\n    |2\n      x\n  b: 2\n")` -> `{'top': {'a': '    x\nb: 2\n'}}`; PyYAML -> `{'top': {'a': '  x\n', 'b': 2}}`. This case was `{'top': {'a': 'x\n', 'b': 2}}` at A2 head `80d5d5a` and regressed to the base result in `bdea33e`; sibling `b` is lost and indentation is wrong.
- `load("top:\n  -\n    |2\n      x\n  - y\n")` -> `{'top': ['    x\n- y\n']}`; PyYAML -> `{'top': ['  x\n', 'y']}`.
- `load("a:\n  b:\n    c:\n      |2\n        x\n    d: 2\n")` -> `{'a': {'b': {'c': '      x\n  d: 2\n'}}}`; PyYAML -> `{'a': {'b': {'c': '  x\n', 'd': 2}}}`.
- `load("top:\n  a:\n    |\n  # c\n  b: 2\n")` -> `{'top': {'a': '# c\nb: 2\n'}}`; PyYAML -> `{'top': {'a': '', 'b': 2}}`.

Related compact sequence-mapping spacing forms also fail: `load("-   a: |2\n      x\n    b: 2\n")` -> `[{'a': '  x\nb: 2\n'}]`; PyYAML -> `[{'a': 'x\n', 'b': 2}]`; `load("-   a: |\n    b: 2\n")` -> `[{'a': 'b: 2\n'}]`; PyYAML -> `[{'a': '', 'b': 2}]`.

Suggested fix: pass the enclosing collection/key indentation through `_parse_node` to `_parse_block_scalar` and `_collect_scalar_lines`; compute explicit indentation relative to the parent node/key indentation (not a hard-coded 0 or the indicator line's full indent); compute compact sequence-mapping key column from the `- ` content column rather than `indent + 2`; add PyYAML-oracle tests for own-line nested mapping/sequence forms (empty, comment-only, explicit `|2`), compact sequence mappings with extra spaces after `-`, and 3-level nesting.

### H3-R2 (new regression): Frontmatter closing fence must match the line exactly, dropping metadata for valid reference-compatible fences
`frontmatter/frontmatter.py:323-350` (`_split_fenced`, exact check `if line.rstrip("\r") == fence:` at line 342).

The new line-by-line parser requires the closing fence line to be exactly `---` (plus optional CR). The reference boundary is `^-{3,}\s*$` (`python-frontmatter` YAMLHandler), and both base and A2 accepted closing fences with trailing spaces/tabs or extra dashes. On head:

- `loads("---\ntitle: x\n--- \nbody\n")` -> `metadata={}, content='---\ntitle: x\n--- \nbody\n'`; reference/base/A2 -> `metadata={'title': 'x'}, content='body'`.
- `loads("---\ntitle: x\n----\nbody\n")` -> `metadata={}, content='---\ntitle: x\n----\nbody\n'`; reference/base/A2 -> `metadata={'title': 'x'}, content='body'`.
- `loads("---\ntitle: x\n---\t\nbody\n")` -> `metadata={}, content='---\ntitle: x\n---\t\nbody\n'`; reference -> `metadata={'title': 'x'}, content='body'`.

This is a new compatibility regression introduced in `0dba03e`, silently discarding frontmatter metadata on valid YAML frontmatter. Suggested fix: accept a closing fence line that matches the reference boundary (for YAML, a run of at least three `-` plus optional spaces/tabs before CR/LF; for the TOML extension, `+++` plus optional spaces/tabs), and add reference-oracle tests for trailing whitespace and `----`. Also consider whether opening-fence trailing whitespace (`---  \n...`) should be accepted as reference does; that gap is pre-existing, not a regression, but can be fixed alongside.

Note: the new `test_adjacent_empty_fences_match_reference` does not catch this because it uses `pfm`, which is shadowed (see M1-R3).

## Medium severity

### M1-R3: New frontmatter reference test is self-referential; TOML case would fail against the real reference
`frontmatter/test_frontmatter_correctness.py:10` (`sys.path.insert(0, os.path.dirname(__file__))`), `:12-22` (`from frontmatter import ...`), `:24` (`pfm = pytest.importorskip("frontmatter")`), and `:450-462` (`test_adjacent_empty_fences_match_reference`).

The local directory is inserted before importing, and the local module is imported into `sys.modules["frontmatter"]`; `pytest.importorskip("frontmatter")` therefore returns the zerodep module, not python-frontmatter. Confirmed on `ts-build02`: both `from frontmatter import loads` and `pfm` resolve to `/tmp/a3-review/head/frontmatter/frontmatter.py`. The new test compares zerodep to itself and cannot detect reference mismatches. In addition, the TOML case `+++\n+++\n  body  \n` is appended to the reference-comparison list at lines 456-457, but the installed python-frontmatter does not detect `+++` as frontmatter (returns `{}` and the whole text as content); with a real reference import, that case would fail. Existing `TestCompareWithReference` (`:161-173`) has the same pre-existing shadowing issue, so its reference comparisons are also self-comparisons.

Suggested fix: load the installed reference module without local shadowing (for example, locate it with `importlib.util.find_spec` from `sys.path` with the local directory temporarily removed, or follow the markdown test's import workaround), and restrict the reference comparison to YAML cases; assert TOML adjacent-empty-fence behavior separately against the documented zerodep extension contract.

### M2-R3: Frontmatter module docstring contradicts the documented extension/reference split for TOML
`frontmatter/frontmatter.py:47-49` says: "Fenced YAML/TOML bodies and JSON bodies have surrounding whitespace stripped on load; serialization strips outer content whitespace consistently. JSON support is a zerodep extension; fenced YAML/TOML behavior matches python-frontmatter." `REVIEW_NOTES.md:17` states the opposite for TOML: "JSON/TOML are zerodep extensions not supported as frontmatter formats by the reference library", and the installed reference does not detect `+++`. Clarify the module docstring to say fenced YAML matches python-frontmatter while JSON and TOML are zerodep extensions, and state the JSON/TOML body-stripping contract without claiming reference parity.

### M3-R3: Resolution table and defect register overstate that A2 findings are fully addressed
`remediation/REVIEW_NOTES.md:32` claims H2/H2-R/H2-R2 addressed by "Parent-indent guard for auto-detected scalars; nested mapping, nested sequence, and nested sequence-mapping cases"; `:35` claims M1/M1-R including adjacent empty fence reference test; `:38-39` claims M4/M5 resolved; `:54` says findings "are addressed in the commits listed above"; `remediation/DEFECT_REGISTER.md:9,13,16` says nested/root/sequence oracle tests pass and findings are addressed. In fact own-line nested block scalars still lose siblings (H2-R3), the closing-fence regression is new, and the new reference test is self-referential (M1-R3). Update the resolution/status text and defect register after fixing H2-R3/H3-R2/M1-R3, or mark these cases as unresolved.

## Low severity / notes

- Residual block-scalar parity differences where PyYAML accepts: whitespace-only lines containing tabs or shallow comment-like lines, e.g. `load("a: |\n \t \n  x\n")` -> `{'a': '\nx\n'}` vs PyYAML `{'a': '\t \n x\n'}`; `load("a: |\n  \n #c\n")` -> `{'a': '\n#c\n'}` vs PyYAML `{'a': ''}`. `_collect_scalar_lines` (`yaml/yaml.py:528-560`) uses `raw.strip()` to classify blank lines and `lstrip(" ")` for indentation; whitespace-only lines with tabs are collapsed. The existing tests cover `\tfoo` content but not tab-only whitespace lines. If this subset is intended, document it; otherwise align blank-line handling with PyYAML.
- Permissive malformed header: `load("a: | 2\n    x\n")` -> `{'a': '  x\n'}` while PyYAML raises `ScannerError`; `_block_header` (`yaml/yaml.py:488-512`) strips the header before checking spaces, so a space before an indentation digit is accepted. Prior review noted permissive-subset behavior for some invalid headers; A-08 now says malformed headers raise `YAMLError`, so either reject `| 2` too or qualify A-08.
- Dumper residual (pre-existing, non-blocking): strings containing `\r` (for example `dump({"a": "a\rb"})`) emit an unquoted carriage return (`a: a\rb\n`) that PyYAML rejects and zerodep loads as `{'a': 'a'}`; `_represent_str` (`yaml/yaml.py:980-999`) only escapes `\r` inside the multiline branch. `default_flow_style=True` with multiline strings also emits invalid flow YAML. Not introduced by this range; note for future coverage.
- `REVIEW_NOTES.md:47` CPython 3.10.20 local run (281 passed, 1 skipped) could not be reproduced on `ts-build02` (no 3.10 environment listed there); mark as `未验证`/unreproduced here rather than `已验证`, or record the environment.
- Nested empty/comment and sequence empty-block-scalar tests (`yaml/test_yaml_correctness.py:433-442`) assert hard-coded expected values rather than `_reference_safe_load`; values match PyYAML in my probes, but adding the oracle comparison would match the M5-R convention used by the newer tests.
- No oracle weakening found: `git diff 1b01f5b..HEAD -- '*/test_*.py'` has 0 removed test lines. No third-party imports added: `yaml`, `markdown` remain stdlib-only; `frontmatter` uses optional sibling `yaml`; manifest deps match imports.

## Prior finding disposition summary

- H2/H2-R/H2-R2: partially resolved. Inline nested mapping/sequence/sequence-mapping cases fixed; own-line nested forms and compact sequence-mapping spacing remain broken (H2-R3), with an explicit-indent regression from A2.
- H3/H3-R: resolved for all listed A2 cases and our dump/load fuzz (excluding pre-existing `\r` and flow-style issues). Low residual whitespace-tab parser differences remain.
- H4: resolved. 22,620 generated ATX cases match mistune; markdown-it CommonMark matches except documented example 69 boundary.
- H1: resolved (root scalar PyYAML acceptance and round-trip).
- M1/M1-R: mostly resolved (real TOML assertions added in `test_json_and_toml_frontmatter_body_behavior_is_explicit`, docs/tests for JSON/TOML behavior), but the new adjacent-fence reference test is self-referential (M1-R3) and TOML docstring is inaccurate (M2-R3).
- M2/M2-R: resolved in `PROPOSED_RELEASE_NOTES.md:12` (final versions verified).
- M3/M3-R: resolved and verified (counts, artifact history/hashes, confound note, timestamps, tree hashes, summary integrity).
- M4/M4-R: resolved and verified (manifest regenerated after final source commit; soup carry-over explained; `manifest --check` and `version-check --strict` exit 0).
- M5/M5-R: mostly resolved; missing regression tests for own-line nested scalars and trailing-whitespace closing fences; some nested tests hard-code oracle values.
- Low items: dead chomping code removed, all-blank keep fixed, tabs in content preserved for `\tfoo`, invalid headers raise for listed cases; `| 2` still permissive and tab-only blank lines still differ.

## Suggested fixes before approval

1. Fix H2-R3: thread enclosing indent/key column through `_parse_node`/`_parse_block_scalar` for own-line scalars and compact sequence mappings; add PyYAML-oracle tests.
2. Fix H3-R2: accept reference-compatible closing fence lines (trailing whitespace, 3+ dashes) in `_split_fenced`; add tests.
3. Fix M1-R3/M2-R3/M3-R3: make the frontmatter reference test load the real python-frontmatter, compare only YAML cases to reference, correct the module docstring, and update resolution/status docs.
4. Optional: tighten residual header/blank-line parity and add oracle assertions to nested tests.
