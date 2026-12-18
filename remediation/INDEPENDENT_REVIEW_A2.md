# Independent review A2 — production correctness remediation re-review

Scope: base `1b01f5b`, commits `1dd21e2` and `80d5d5a`, plus full branch HEAD `80d5d5a` in worktree `/home/pding/projects/zerodep-worktrees/production-correctness-remediation` (branch `fix/production-correctness-remediation`). No source files were edited, no commits/pushes/merges were performed, and no local pytest was run. All test/probe execution used isolated `git archive` trees on `ts-build02` with `~/miniforge3/envs/zerodep/bin/python` (CPython 3.12.16, PyYAML 6.0.3, mistune 3.3.3, python-frontmatter 1.1.0).

**Verdict: REJECT.** The main target fixes in H1, H4, and the root-level H2/H3 cases work, and the new PyYAML/mistune tests are real oracle tests. However, H2 remains incomplete (nested empty/comment block scalars still consume or lose siblings, including a nested-sequence regression), H3 has remaining round-trip failures, and evidence/version documentation is still inaccurate (M1-M5 partly unresolved). Remaining issues are listed below by severity.

## Verification performed (ts-build02, isolated archives)

- Head `80d5d5a` archive, four suites (`yaml/test_yaml_correctness.py yaml/test_yaml_safe_names.py markdown/test_markdown_correctness.py frontmatter/test_frontmatter_correctness.py`): **174 passed** (27 + 7 + 85 + 55). `skills/test_skills_correctness.py`: **94 passed, 1 skipped**.
- Prior `5ddfffb` archive, four suites: **166 passed**. Base `1b01f5b` archive, four suites: **149 passed** (matches `before-correctness.log`).
- Head tests copied onto base sources: **20 failed, 147 passed**. Head tests copied onto prior `5ddfffb` sources: **5 failed, 162 passed**. Failures are the intended new regression cases plus the 5 prior findings.
- PyYAML oracle probes on head:
  - H1 root scalar: `dump("a\nb\n")` -> `'|\n  a\n  b\n'`, PyYAML and zerodep both load `'a\nb\n'`. **Fixed.**
  - H2 root empty/comment: `a: |\nb: 2\n` -> `{'a': '', 'b': 2}`; `a: |\n  # c\nb: 2\n` -> `{'a': '# c\n', 'b': 2}`; `- |\n- x\n` -> `['', 'x']`. **Root cases fixed.**
  - H2 nested: `top:\n  a: |\n  b: 2\n` -> `{'top': {'a': 'b: 2\n'}}` (PyYAML `{'top': {'a': '', 'b': 2}}`); `top:\n  a: |\n  # c\n  b: 2\n` -> `{'top': {'a': '# c\nb: 2\n'}}` (PyYAML `{'top': {'a': '', 'b': 2}}`); `top:\n  - |\n  - y\n` -> `{'top': ['- y\n']}` (PyYAML `{'top': ['', 'y']}`; base was `{'top': ['|', 'y']}`). **Not fixed; nested-sequence form is a regression from base.**
  - H3 explicit requested values: nested `{"a": {"b": "  indented\nline\n"}}`, `"line1\nline2"`, `"line1\nline2\n\n"` all match PyYAML and round-trip in zerodep; output uses `|2`, `|-`, `|+`. Sequence list and `indent=4` nested cases also pass PyYAML.
  - H3 residual failures: `dump("\n")` -> `'|\n  \n'`, PyYAML and zerodep load `''` (not `'\n'`); `dump({"top": {"a": "x\ny\n  \n"}})` loads in zerodep as `'x\ny\n'` (loses `"  "` line, PyYAML preserves); `dump({"a": {"b": "\tfoo\nbar\n"}})` loads in zerodep as `'foo\n'` (leading tab and rest lost, PyYAML preserves); `[{"a": "  x\ny\n"}]` dumps to `- a: |2\n      x\n    y\n` which PyYAML parses correctly but zerodep loads as `[{'a': '    x\n  y\n'}]` (own-parser explicit-indent bug in compact sequence mapping).
  - H4 Markdown: all four added cases plus 2,457 generated ATX heading cases (atoms `a`, `#`, `\#`, `\`, `##`, `###`, space, `\ `, `x#`) match `mistune.html` with **0 differences**. Existing `-` and `1. x\n   y` list differences from mistune are pre-existing in base.
- E1 fixtures on head: GitHub Actions dump is PyYAML-safe-loadable and typed-tree equal; Compose retains `services`, `volumes`, `networks` with `x-common-env: '&common-env'`; Kubernetes `load_all` yields 3 documents equal to PyYAML. Confirmed.
- Frontmatter reference probes: fenced YAML body strip cases match `python-frontmatter` 1.1.0 (`body`, internal spaces, leading indent, empty body, multiline body); `dumps` blank line and `.strip()` match. JSON/TOML are not supported by the reference library and remain Python-frontmatter-extension behavior.
- Manifest/version: all 52 manifest `content_hash` values match `_content_hash` of primary files; `zerodep.py manifest --check` exits 0; `zerodep.py version-check --strict` exits 0. Source vs manifest versions match (`yaml 0.4.2`, `markdown 0.4.4`, `frontmatter 0.3.3`).
- Benchmark artifacts: the six raw JSONs absent from the current tree exist at `d87851f:remediation/measurements/*`; their SHA-256 digests match `SHA256SUMS` exactly. `benchmark-summary.json` matches raw JSON full names, means, and round counts exactly. Recomputed >5% changes: YAML 23/56, Markdown 2/10 (`TestRenderGFMMedium::test_zerodep` +6.2%, `TestRenderGFMLarge::test_mistune` -7.0%), frontmatter 0/12.

## High severity

### H2-R. Nested block scalars still consume/lose sibling mappings and sequence items (H2 incomplete; nested sequence is a regression)
`yaml/yaml.py:533-555` (`_collect_scalar_lines`) and `yaml/yaml.py:557-571` (`_detect_scalar_indent`). `_detect_scalar_indent` accepts the indentation of the next non-blank raw line as `content_indent` without requiring it to be deeper than the enclosing mapping/sequence level. For `top:\n  a: |\n  b: 2\n`, `content_indent` becomes 2, so the sibling `b: 2` (same indent as `a`) is consumed as scalar text. For `top:\n  - |\n  - y\n`, `content_indent` becomes 2, so the next sequence item is consumed as text; base returned `{'top': ['|', 'y']}`, head returns `{'top': ['- y\n']}` (regression). Root cases pass only because the next sibling is at indent 0 and `content_indent` is 0, triggering the early return.

Suggested fix: pass the parent collection indent (or required minimum indent = parent indent + 1) into `_collect_scalar_lines`/`_detect_scalar_indent`; a non-blank line at indent <= parent is not scalar content (for auto-detected block scalars). Apply the same rule for sequence items (`- |` at indent N requires content indent >= N + 2 or > N). Add nested mapping/sequence tests with PyYAML oracle for empty, blank-only, and comment-only block scalars followed by siblings. Line references: callers `yaml/yaml.py:367-375`, `444-460`; tests `yaml/test_yaml_correctness.py:411-419`.

### H2-R2. Nested sequence empty block scalar loses the following item (regression in range)
Same location; demonstrated by `load("top:\n  - |\n  - y\n")` returning `{'top': ['- y\n']}` while PyYAML returns `{'top': ['', 'y']}`. This is a supported-contract sibling-loss bug and a regression relative to base (`{'top': ['|', 'y']}`), introduced by the sequence-item block scalar branch (`yaml/yaml.py:453-457`).

Suggested fix: same parent-indent guard as H2-R; add an explicit regression test for nested sequence and nested sequence mapping.

## Medium severity

### H3-R. Multiline dump still fails round-trip for blank-only, whitespace-trailing, tab-leading, and compact-sequence-mapping strings (H3 incomplete)
`yaml/yaml.py:962-1001` (`_represent_str`), `yaml/yaml.py:899-915` (`_represent_dict_in_sequence`), and parser `yaml/yaml.py:539-570`.
- `dump("\n")` emits `|\n  \n`; PyYAML and zerodep both load `''`, not `"\n"`. Strings whose only content is newlines need double-quoted escapes or explicit keep/indent handling.
- `dump({"top": {"a": "x\ny\n  \n"}})` emits a trailing whitespace-only line inside the scalar; zerodep's loader clips it (`'x\ny\n'`) while PyYAML preserves `'x\ny\n  \n'`.
- `dump({"a": {"b": "\tfoo\nbar\n"}})` emits `a:\n  b: |\n    \tfoo\n    bar\n`; PyYAML reads correctly, but zerodep `load` uses `raw.lstrip()` in indent detection (`yaml/yaml.py:550,569`) and treats the tab as indentation, returning `{'a': {'b': 'foo\n'}}`.
- `dump([{"a": "  x\ny\n"}])` emits `- a: |2\n      x\n    y\n`; PyYAML parses correctly, but zerodep's `_detect_scalar_indent` computes parent from the full `- a: |2` line indent (0) instead of the mapping-key column (2), returning `'    x\n  y\n'` instead of `'  x\ny\n'`.
- `dump({"a": {"b": "\tfoo\nbar\n"}})` also violates H3's own stated goal that zerodep's loader round-trip; PyYAML acceptance alone is insufficient.

Suggested fix: for strings consisting only of newlines/whitespace or starting with tab/blank lines, emit double-quoted escaped YAML rather than a block scalar; fix `_collect_scalar_lines`/`_detect_scalar_indent` to preserve trailing whitespace-only lines under clip/keep and not treat tabs as indentation; compute explicit block-scalar parent indent from the mapping key column for compact sequence mappings (`- key: |N`). Add PyYAML + zerodep round-trip tests for these cases.

### M1-R. Frontmatter JSON/TOML test name overstates coverage; JSON/TOML `.strip()` body behavior remains undocumented (M1 partly unresolved)
`frontmatter/test_frontmatter_correctness.py:434-437` is named `test_json_and_toml_frontmatter_body_behavior_is_explicit` but asserts only JSON (`loads('{"a": 1}\nbody\n')` and spaces). No TOML assertion exists in the new tests, despite TOML `loads` also now stripping body whitespace (`frontmatter/frontmatter.py:429-437`). `REVIEW_NOTES.md` and `PROPOSED_RELEASE_NOTES.md` do not mention JSON/TOML body stripping or the changed JSON behavior; `REVIEW_NOTES.md` only discusses fenced-body whitespace. JSON `dumps` (`frontmatter/frontmatter.py:512-517`) does not strip content while YAML/TOML `dumps` does (line 533), so serialized JSON content whitespace round-trips inconsistently. Also `_split_fenced` still returns the whole input for empty adjacent fences (`---\n---\nbody\n` -> content `'---\n---\nbody\n'`, unlike `python-frontmatter` `'body'`), as noted in A/M1.

Suggested fix: add real TOML assertions (`loads("+++\ntitle = \"x\"\n+++\n  body  \n").content == "body"`), either document JSON/TOML body stripping explicitly in REVIEW_NOTES/release notes or scope `.strip()` only to YAML/TOML fenced bodies, and add a regression test for adjacent empty fences if that behavior is intended to change.

### M2-R. Proposed release notes list stale module versions
`remediation/PROPOSED_RELEASE_NOTES.md:11` says `yaml 0.4.1`, `markdown 0.4.3` (with 0.4.2/0.4.3), `frontmatter 0.3.2`. Current source/manifest versions after `80d5d5a` are `yaml 0.4.2`, `markdown 0.4.4`, `frontmatter 0.3.3` (`yaml/yaml.py:2`, `markdown/markdown.py:2`, `frontmatter/frontmatter.py:2`). The prior review flagged the earlier mismatch; the fix commit bumped versions again without updating the release note.

Suggested fix: update release notes to `yaml 0.4.2`, `markdown 0.4.4`, `frontmatter 0.3.3` (and state the bump chain accurately).

### M3-R. Verification/benchmark evidence still contains wrong counts, absent-artifact statements, and undisclosed fixture-dump confounding
- `remediation/REVIEW_NOTES.md:27` still says the four listed suites yield `156 passed` and skills `146 passed, 1 skipped`. Actual isolated runs on head `80d5d5a`: **174 passed** for the four suites and **94 passed, 1 skipped** for skills. At prior `5ddfffb`: 166 passed.
- `REVIEW_NOTES.md:26` says benchmark JSONs "are stored in `remediation/measurements/`"; `REVIEW_NOTES.md:37` says "raw JSONs ... are not duplicated in this docs directory because they are large transient artifacts." The files are absent at HEAD (removed in `9bb1c28`); only their SHA-256 entries remain in `SHA256SUMS`. The checksum file therefore cannot be verified from the working tree, only from git history at `d87851f` (where all six hashes match). State explicitly that raw JSONs are historical artifacts retrievable from `d87851f`, or retain them.
- `REVIEW_NOTES.md:37` gives aggregate counts (23/56 YAML, 2/10 Markdown, 0/12 frontmatter) which now recompute correctly, but still does not disclose that the large fixture dump ratios (`TestFixtureDumpDockerCompose::test_zerodep` ~51x, `test_pyyaml` ~40x; Kubernetes ~2-3x) are confounded: `_get_fixture_data` parses fixtures with zerodep's `load` (`yaml/test_yaml_benchmark.py:188-191`), and base dropped much of the Compose/K8s documents while head parses the repaired content. Exclude these fixture-dump operations from performance claims or rerun with a fixed PyYAML-produced input.
- Raw pytest-benchmark `commit_info` has `id: "unversioned"`, no commit hash or tree digest (only project labels `zerodep-remediation-baseline` / `zerodep-remediation-a`). Record tree hashes/commands if retained. Also raw "before" JSONs have later timestamp (19:18) than "after" (19:14), which is unexplained by the claimed baseline/post-fix ordering; state actual run order or rerun.

Suggested fix: update counts to measured values, reconcile lines 26/37 and state the git-history location of raw JSONs, add the fixture-input confound note or exclude those benchmark items, and record commit/tree hashes and run order.

### M4-R. Manifest has an unexplained unrelated `soup` timestamp change; new commit timestamps are not reflected
`manifest.json:545` changes `soup.last_updated` from `2026-10-13T10:51:13-05:00` to `2026-12-12T01:24:16-06:00` even though `soup/soup.py` and its hash are unchanged. This is explained by base manifest staleness relative to soup commit `632781b` (ancestor of base), but `REVIEW_NOTES.md:29` only says no production modules outside the three scoped modules changed; the unrelated manifest metadata diff should be explained or avoided. Also after `80d5d5a` (commit timestamp `2026-12-15T14:31:53-06:00`), manifest still records `yaml`/`markdown`/`frontmatter` `last_updated` as `13:07:02`/`13:13:23` because `manifest.json` was generated before the fix commit; `_manifest_consistency` excludes `last_updated` so `--check` passes, but a commit-time `make manifest` would update it. Markdown's timestamp now matches `b4dc03d`; yaml/frontmatter timestamps will change after the commit.

Suggested fix: note the soup metadata carry-over or restrict the manifest diff; regenerate manifest after final commits (or document that `last_updated` reflects pre-fix commit dates).

### M5-R. Added YAML oracle tests cover the root cases but not the nested/H3 residual cases (M5 partly unresolved)
`yaml/test_yaml_correctness.py:391-426` adds real PyYAML `safe_load` assertions for root/nested/target H3 values, but tests only root-level empty/comment block scalars (`411-419`) and only mapping-nested H3 values (`421-426`). It does not cover nested empty/comment block scalar siblings, nested sequence items, `dump("\n")`, tab-leading strings, trailing whitespace-only lines, or compact sequence-mapping explicit indentation; all of those currently fail or differ from PyYAML as shown above. The two older dump tests (`yaml/test_yaml_correctness.py:345-357`) remain self-referential (`load(text) == data` only, no PyYAML oracle), though the new tests supplement them. State accurately that the prior base-failing markdown tests are guard tests where applicable.

Suggested fix: add the residual cases above as PyYAML-oracle and zerodep-roundtrip tests, and add a PyYAML assertion to the older nested dump test.

## Low severity / notes

- `yaml/yaml.py:488-506` `_parse_chomping_indicator` is now unused dead code after `_block_header` was introduced; remove it or make `_block_header` use it.
- `yaml/yaml.py:587-593` `_apply_chomping(..., had_trailing_blank=False)` has a dead parameter (`had_trailing_blank` is never passed true), and the keep branch in `_parse_block_scalar_from_indicator` (`614-623`) loses blank-only content: `load("a: |+\n  \n  \n")` returns `{'a': '\n'}` vs PyYAML `{'a': '\n\n'}` because `_detect_scalar_indent` returns 0 for all-blank content. Fix along with H3-R.
- `yaml/yaml.py:557-566` explicit-indent parent calculation is wrong for compact sequence mappings (`- a: |2`); parent should be the mapping key column, not the full line indent. Also `_block_header` accepts header tokens that PyYAML rejects (e.g. `|#comment`, `|--`, `>|`); invalid headers now silently fall back to a plain scalar (`_parse_inline_value` at `369-374`, `_parse_sequence_item` at `453-457`) rather than raising, which is permissive subset behavior but should be documented or tightened.
- `_collect_scalar_lines` / `_detect_scalar_indent` use `raw.lstrip()` instead of `raw.lstrip(" ")` at `yaml/yaml.py:550` and `569`, causing tabs in block scalar content to be treated as indentation and lost (`\tfoo` cases).
- `frontmatter/frontmatter.py:488-533` JSON `dumps` does not apply the same `.strip()` as YAML/TOML; whitespace-only content with JSON handler emits trailing spaces (`'{\n  "a": 1\n}\n   '`). Decide and test one contract.
- `REVIEW_NOTES.md:28` external frozen CommonMark 17/18 and python-frontmatter 4/4 claims remain not reproducible from artifacts in this worktree; mark as unverified or add the corpus/fixture files.
- `DEFECT_REGISTER.md:7,8,9,11` evidence wording is inconsistent ("166 relevant plus skills", "252 passed, 1 skipped") relative to measured 174/94+1 and should be normalized with the verification counts.
- No third-party runtime imports were added; `yaml` and `markdown` remain stdlib-only and `frontmatter` still uses only optional sibling `yaml`; manifest `deps` match imports. No source regressions observed in Markdown ATX parsing (2,457-case fuzz matched mistune); existing `-`/ordered-list continuation differences are pre-existing and out of scope.

## Suggested order of fixes before approval

1. Fix H2-R/H2-R2 nested parent-indent handling for block scalars and add nested mapping/sequence PyYAML regression tests.
2. Fix H3-R blank-only/tab/trailing-whitespace/compact-sequence-mapping dump round-trips and add oracle + zerodep roundtrip tests.
3. Correct M2-R release-note versions, M3-R evidence counts/artifact/confound statements, and M4-R manifest note/timestamps.
4. Complete M1-R JSON/TOML tests and documentation; update M5-R tests for residual cases; remove dead chomping code.
