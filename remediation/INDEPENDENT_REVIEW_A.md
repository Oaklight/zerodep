# Independent review A — production correctness remediation

Review scope: base `1b01f5b`, commits `d4291aa`, `fb0026f`, `b4dc03d`, `d825ffb`, `d87851f`, in worktree `/home/pding/projects/zerodep-worktrees/production-correctness-remediation` (branch `fix/production-correctness-remediation`). No source files were edited and no git writes, push, or merge were performed.

**Verdict: REJECT.** The main E1/E4.2 cases are reproduced and several fixes work, but the changes introduce high-severity regressions in supported YAML behavior and leave a correctness bug in the new Markdown ATX closing-hash logic. The benchmark and verification notes in the reviewed range also contain inaccurate claims.

Note: while this review was in progress, the worktree advanced from `d87851f` to `5ddfffb` with follow-up commits (`233b022`, `0d05a3a`, `9bb1c28`, `5ddfffb`) outside the requested commit list. Findings below use the requested range `d87851f` for source and evidence line numbers; current-HEAD drift is called out where relevant.

## Verification performed (ts-build02, CPython 3.12.16, isolated archives)

- Base `1b01f5b` archive: `yaml/test_yaml_correctness.py yaml/test_yaml_safe_names.py markdown/test_markdown_correctness.py frontmatter/test_frontmatter_correctness.py` -> **149 passed**.
- Head `d87851f` archive: same four suites -> **165 passed**. `skills/test_skills_correctness.py` -> **94 passed, 1 skipped**. (Current HEAD `5ddfffb`: four suites **166 passed**, skills **94 passed, 1 skipped**.)
- New regression tests from the range applied to base `1b01f5b`: **13 failed, 3 passed**. Failures are the expected YAML/markdown/frontmatter regressions; the 3 passing-on-base tests are `markdown/test_markdown_correctness.py::test_indented_code_block_preserves_mistune_compatibility`, `::test_atx_closing_hash_without_preceding_space_is_content`, and `::test_atx_escaped_closing_hashes_are_content` (the last two are guards against regressions introduced by `fb0026f`, not base failures).
- Historical E1 YAML fixtures: on head, GitHub Actions dump is accepted by PyYAML and equals the input typed tree; Kubernetes `load_all` returns 3 documents equal to `PyYAML.safe_load_all`; Docker Compose `load` retains `services`, `volumes`, and `networks` (base returned only `version` and `x-common-env`). These three headline E1 claims are confirmed; full anchor/merge semantics remain unsupported as documented.
- Frontmatter whitespace changes match `python-frontmatter` 1.1.0 for the tested YAML cases (`body`, `paragraph`, indent-preserving internal spaces, serialization blank line and `.strip()`). JSON/TOML behavior is discussed below.
- Manifest `content_hash` values for `yaml`, `markdown`, and `frontmatter` at `d87851f` match the actual primary-file hashes computed by `zerodep._content_hash`; versions match source frontmatter and manifest (`yaml 0.4.1`, `markdown 0.4.3`, `frontmatter 0.3.2`).

## High severity

### H1. YAML root scalar dump is now invalid YAML (regression)
`yaml/yaml.py:951-974` (`_represent_str`) pads block-scalar content with `self._indent * level`. At root level (`level == 0`) the pad is zero spaces, so `dump("a\nb\n")` emits `|\na\nb\n`. Base emitted `|\n  a\n  b\n  \n`, which PyYAML accepted; head output raises `yaml.parser.ParserError` in PyYAML and zerodep's own `load` returns `""` instead of `"a\nb\n"`.

Suggested fix: ensure block scalar content is indented at least one level above the parent line, including root-level scalars; add an external-oracle test using PyYAML for root and nested multiline dumps.

### H2. YAML block scalar consumption drops following sibling mappings/items
`yaml/yaml.py:582-601` (`_parse_block_scalar_from_indicator`) computes `consumed_end` using `line_indent < (explicit_indent or self._detect_scalar_indent(lineno, explicit_indent))`. When a block scalar has no content (`content_indent == 0`), that condition is never true, so the loop consumes every remaining raw line and the scanner advances past all following siblings. Examples confirmed on head vs base and PyYAML:

- `a: |\nb: 2\n`: base `{'a': '', 'b': 2}`, head `{'a': ''}`, PyYAML `{'a': '', 'b': 2}`.
- `a: |\n  # c\nb: 2\n`: base `{'a': '', 'b': 2}`, head `{'a': ''}`; PyYAML keeps `# c` as scalar content and `b: 2`.
- Root sequence equivalent `- |\n- x\n` loses the next item for the same reason (new sequence branch at `yaml/yaml.py:451-453` reaches the same code path).

This is a regression in a supported subset case introduced by the fix for E1 Kubernetes block scalars. It is not covered by the added tests, which only use non-empty scalar content.

Suggested fix: compute `content_indent` once before both loops; return/stop without consuming lines when `content_indent == 0` and no content lines exist (or when the next nonblank line is a sibling at lower/equal parent indent); never advance past a nonblank line whose indentation is not scalar content. Add regression tests for empty and comment-only block scalars followed by sibling keys/items.

### H3. YAML multiline dumper still produces invalid output for indented first lines and loses no-trailing-newline semantics
`yaml/yaml.py:968-974` emits `|` with a simple `pad + line` for every line. For a string whose first content line has extra leading spaces, YAML auto-detects a larger block indentation and rejects or misparses subsequent lines. Confirmed on head:

- `dump({"a": {"b": "  indented\nline\n"}})` -> `a:\n  b: |\n      indented\n    line\n    \n`; PyYAML raises `ParserError`, and zerodep `load` returns `{'a': {'b': 'ind\n'}}`.
- `dump({"a": {"b": "line1\nline2"}})` emits `|` and clip-chomps on read, so both PyYAML and zerodep return `line1\nline2\n` instead of the original value. Base had the same chomping issue, but the claimed fix still does not make this round-trip safe.
- Trailing blank lines (`line1\nline2\n\n`) are also clipped rather than preserved with `|+`.

Suggested fix: choose an explicit indentation indicator or quote/escape multiline strings with leading whitespace, and use `|-` / `|+` based on the actual trailing-newline count; test both PyYAML parse equality and zerodep round-trip for leading spaces, no trailing newline, and multiple trailing newlines.

### H4. Markdown ATX closing-hash logic mishandles multiple hash runs and escaped hashes
`markdown/markdown.py:592-608` (`_try_parse_atx_heading`). The second `re.sub` callback indexes `raw_content` with `mm.start()` from the transformed `content` string, so indices no longer correspond after the first substitution. Confirmed outputs on head:

- `# foo ### ##` -> `<h1>foo </h1>`; mistune -> `<h1>foo ###</h1>`.
- `# foo # ##` -> `<h1>foo </h1>`; mistune -> `<h1>foo #</h1>`.
- `# # #` -> `<h1></h1>`; mistune -> `<h1>#</h1>`.
- `# foo \\ ##` (escaped backslash before space) -> `<h1>foo \ </h1>` (trailing space); mistune -> `<h1>foo \</h1>`.

The single-closing-sequence and small escaped cases in the added tests pass, but the rule "a closing sequence of unescaped hashes is stripped only when separated by whitespace" is not implemented correctly for repeated runs or trailing whitespace. This is a new correctness bug in the changed logic, even though base was also wrong for some of these cases.

Suggested fix: implement CommonMark's closing sequence rule with a single scan of the heading content: strip trailing spaces/tabs, find the maximal trailing run of `#`, verify it is unescaped (with correct backslash-parity, not just one-character lookbehind) and that it is either the whole content or preceded by space/tab, then strip that run once and trailing whitespace. Add tests for `# foo ### ##`, `# # #`, `# foo # ##`, and even/odd backslash escapes.

## Medium severity

### M1. Frontmatter scope and compatibility: JSON/TOML body stripping is undocumented and untested
`frontmatter/frontmatter.py:435-445` applies `body.strip()` to TOML and JSON bodies, and `frontmatter/frontmatter.py:533` applies `.strip()` to the entire YAML/TOML serialization blueprint. The E4.2 defect register and release notes describe fenced-body whitespace changes, while JSON frontmatter is not fenced and no new tests cover JSON/TOML body edge cases. This changes existing JSON-handler behavior (`loads('{"a": 1}\nbody\n').content` changes from `'body\n'` to `'body'`), which is a backwards-compatibility change that should either be scoped to the stated contract or explicitly tested and documented. Also note pre-existing `_split_fenced` limitation for adjacent empty fences (`---\n---\nbody\n` returns the whole input as content rather than an empty document); touched `raw.strip()` branches at lines 424-425/434-435 are not reached for that form.

### M2. Release-notes version mismatch at reviewed commit `d87851f`
`remediation/PROPOSED_RELEASE_NOTES.md:11` says `markdown 0.4.2 (including follow-up heading fix)`, while `markdown/markdown.py:2`, `manifest.json:283` (at `d87851f`), and commit `b4dc03d` are `0.4.3`. Update the release note to `0.4.3` (already corrected in unrequested follow-up commit `233b022`, but wrong in the reviewed range).

### M3. Benchmark evidence claims at `d87851f` are inaccurate; fixture dump comparisons are confounded
`remediation/REVIEW_NOTES.md:26-27,37-41`:

- Line 39 lists 16 YAML change tuples, each with malformed/zero before/after fields and omitted full names. Computing from the raw JSON stored in the same commit gives **23/56** YAML items with >5% mean change, not 16. Raw and existing summary values are consistent as full-name entries once mapped correctly.
- Line 40 lists only `test_mistune` for Markdown; raw data has **2/10** changes >5%: `TestRenderGFMMedium::test_zerodep` is about +6.2% and `TestRenderGFMLarge::test_mistune` about -7%.
- The largest YAML fixture dump ratios (Docker Compose ~41x PyYAML and ~52x zerodep; Kubernetes ~3x) are not a clean implementation regression/improvement measurement. `_get_fixture_data` pre-parses fixtures using zerodep's `load`; base `1b01f5b` drops much of the Compose/K8s document while head parses the repaired content (Compose parsed repr length 49 vs 2932; K8s 1384 vs 4109). The before and after dump benchmarks therefore operate on different inputs. Exclude these operations from performance conclusions or rerun both sides with a fixed input object produced by PyYAML.
- Raw pytest-benchmark JSON has `commit_info.id: "unversioned"` and no commit hash; only project labels `zerodep-remediation-baseline`/`zerodep-remediation-a` identify the trees. Record the archive commit hashes/tree digests with the evidence if these are retained.
- Lines 26-27 claim "baseline and post-fix JSONs are stored... baseline regenerated from parent commit `1b01f5b` in a fresh `git archive` tree" — at `d87851f` the files exist (then are deleted in later `9bb1c28`), but no hash of the baseline tree is recorded in the JSON. More importantly, line 27 claims `156 passed` for the four listed suites and `skills` `146 passed, 1 skipped`; actual runs on the same tree/command yielded **165 passed** and **94 passed, 1 skipped**. Update the counts and commands when the docs are finalized.
- At current HEAD `5ddfffb`, `remediation/measurements/SHA256SUMS` lists six raw JSON files that are absent from the tree (they exist only in git history after `9bb1c28` removed them). If the checksum file is retained, state that the files are historical artifacts only available in git history, or retain the files alongside the checksums.

### M4. Manifest contains an unrelated `soup` timestamp change
At `d87851f`, `manifest.json:545` changes `soup.last_updated` from `2026-10-13T10:51:13-05:00` to `2026-12-12T01:24:16-06:00` although `soup/soup.py` and its `content_hash` are unchanged in this branch. This is unrelated to Workstream A and contradicts the verification note's claim that no production module outside the three scoped modules changed (only metadata did, but the diff should be explained or avoided). Also `markdown.last_updated` remains `2026-12-15T13:07:02-06:00` after the `b4dc03d` edit/version bump at 13:13; confirm the manifest regeneration rule and regenerate after final version edits.

### M5. Added YAML dump tests are self-referential and miss the H1/H2/H3 cases
`yaml/test_yaml_correctness.py:345-357`: `test_dump_multiline_scalar_expands_indentation` asserts only `load(text) == data` with zerodep's own loader. The historical GitHub Actions defect was specifically that zerodep's parser accepted output PyYAML rejected; using the same parser as the oracle would not catch that class of defect. `test_dump_multiline_scalar_is_indented_under_mapping` checks a magic 12-space substring and does not parse the output. Add PyYAML `safe_load` assertions (or cross-check against PyYAML when available) and cover root scalar, empty block scalar, comment-only scalar, leading-space multiline, and no-trailing-newline strings. Note also the new b4dc03d tests (`markdown/test_markdown_correctness.py:528-535`) pass on base and are guard tests rather than base-failing regressions; that is acceptable but should be stated accurately.

## Low severity / notes

- `yaml/yaml.py:591-592`: `_detect_scalar_indent` is called inside the raw-line consumption loop for every line; with explicit_indent unset this rescans raw lines repeatedly, making long block scalars O(n^2). Compute `content_indent` once before the loop.
- `yaml/yaml.py:451-453`: treating any sequence item beginning with `|` or `>` as a block scalar also accepts malformed headers such as `- |foo`; ensure the header is a valid block-scalar indicator (optional chomping/indent, comments/whitespace) before taking this branch.
- `markdown/markdown.py:872`: `line.lstrip() if para_lines else line.lstrip()` is an always-lstrip expression with a redundant condition. Behavior matches mistune for the checked 2/3/4-space continuation cases, but simplify for clarity.
- `frontmatter/frontmatter.py:22-31`: module docstring example still presents content with a trailing newline (`'# Hello\n\nThis is the content.\n'`), while fenced-body parsing now strips surrounding whitespace. Update the example/doc contract.
- No third-party runtime imports were added; `yaml` and `markdown` remain stdlib-only, `frontmatter` still uses only the optional sibling `yaml` module; manifest `deps` are unchanged and match imports.
- No oracle weakening was found in existing tests: test files are additive in this range. External claims (frozen CommonMark 17/18, external python-frontmatter pilot 4/4) are not reproducible from repository artifacts in this worktree and remain unverified by this review.

## Suggested order of fixes before approval

1. Fix H2/YAML block-scalar sibling consumption and add failing-base regression tests.
2. Fix H1/H3/YAML dumper indentation/chomping and validate outputs with PyYAML.
3. Fix H4/Markdown closing-hash parsing and add multi-run/escape tests.
4. Correct frontmatter JSON/TOML scope decision and tests (M1), release note version (M2), manifest note (M4), and benchmark/verification evidence (M3).
