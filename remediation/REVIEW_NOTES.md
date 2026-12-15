# E1–E3 remediation review notes (Workstream A)

Scope: `yaml`, `markdown`, and `frontmatter` only; frozen research snapshots and historical benchmark records are unchanged. Final source versions: `yaml 0.4.5`, `markdown 0.4.5`, `frontmatter 0.3.6` (base was `0.4.0`, `0.4.1`, `0.3.1`).

## Adjudication

### E1 YAML discrepancies (historical source `4e731c6`, PyYAML 6.0.3)

1. **GitHub Actions dump — supported-contract violation (fixed).** `dump` emitted a literal block scalar under a nested mapping with only two spaces of indentation regardless of nesting depth. PyYAML rejected the output; the dump's own parser accepted it. The dumper now indents block-scalar content to the actual value level. The minimal reproducer `{"a": {"b": "line1\nline2\n"}}` now round-trips and is accepted by PyYAML. Regression tests are in `yaml/test_yaml_correctness.py`.
2. **Docker Compose load — documented unsupported behavior plus a sibling-loss defect (partially fixed).** The fixture uses YAML anchors/aliases and merge keys (`&common-env`, `<<: *common-env`), explicitly outside the module's documented “common subset” (no anchors/aliases, tags, merge keys). The unresolved semantic difference is merge-key expansion into `app`/`worker` environments; this is **not** claimed fixed. The supported behavior was still defective: an anchored mapping followed by another top-level mapping caused the parser to discard subsequent sibling mappings (`services`, `volumes`, `networks`). The parser now skips a deeper unsupported line rather than terminating the current mapping, preserving siblings. Regression test verifies `services` is retained and records the unsupported anchor value. Full anchor/merge parity remains unresolved.
3. **Kubernetes multi-document load — supported-contract violation (fixed).** A sequence item beginning with `|`/`>` was parsed as the literal string `"|"` instead of a block scalar, and remaining documents/mapping entries after scalar content were skipped by line-count logic. Sequence block scalars now decode correctly; block-scalar consumption uses raw line positions, including blank and comment lines, and respects parent indentation so siblings are not consumed. The fixture yields three documents matching PyYAML's typed tree. Regression tests cover nested sequence mapping scalars, root sequence scalars, empty/comment-only nested scalars, and following mapping keys.

### E4.2 frontmatter body-newline discrepancies

Both cases preserve metadata and differ only in surrounding body whitespace. This was treated as a supported drop-in compatibility defect because the module declares itself a `python-frontmatter` replacement and its own tests only normalized content with `.strip()`. Confirmed against `python-frontmatter` 1.1.0: cases 3 and 4 previously returned `body\n` / `\nparagraph\n`; they now return `body` / `paragraph`. Regression tests are in `frontmatter/test_frontmatter_correctness.py`. No-frontmatter behavior is kept unchanged (existing contract), since the discrepancy cases are fenced frontmatter.

Serialization now uses the reference blank line between closing fence and body and strips the overall serialized string, matching `python-frontmatter`'s template. JSON/TOML are zerodep extensions not supported as frontmatter formats by the reference library; `loads` strips surrounding body whitespace for YAML, TOML, and JSON, and `dumps` strips outer content whitespace consistently for all three handlers (including JSON). Adjacent empty fences (`---\n---\nbody`) now match the reference. These extension behaviors are explicit in module docs and tests. Existing frontmatter tests and downstream `skills` tests pass.

### E4.2 Markdown heading discrepancies

Five of six CommonMark ATX heading discrepancies are supported-contract violations under the module's declared “drop-in replacement for mistune” and CommonMark-subset contract, and are fixed: indented ATX headings (0–3 spaces), trailing closing hashes, headings interrupting paragraphs, continuation indentation, and empty headings containing only hashes. An additional edge regression found after the first patch (unescaped hashes without whitespace and backslash-escaped hashes) was fixed and covered by tests in `markdown/test_markdown_correctness.py`.

Example 69 (`"    # foo\n"`) remains discrepant under the external CommonMark oracle only in the trailing newline inside `<pre><code>`: zerodep and `mistune.html` emit `<pre><code># foo</code></pre>`, while CommonMark expects `<pre><code># foo\n</code></pre>`. This is documented as a **comparator/reference boundary**, not silently normalized or changed, because the module's declared primary reference is `mistune.html` and its existing contract matches that output. It remains an unresolved external-conformance difference. The base-passing Markdown guard tests (`test_indented_code_block_preserves_mistune_compatibility` and the escaped/without-space hash guards) are guards, not base-failing regressions.

## Independent review resolution

Independent reviews A and A2 rejected earlier heads. Their findings were addressed as follows:

| Finding | Resolution | Evidence |
|---|---|---|
| H1 root multiline dump | Root block scalar padded at least one level; PyYAML + round-trip tests. | `0dba03e`, `yaml/test_yaml_correctness.py` |
| H2/H2-R/H2-R2/H2-R3 block scalar sibling loss | Parent-indent guard for inline and own-line scalars; enclosing collection/key column threaded through `_parse_node` and compact sequence mappings; nested mapping, nested sequence, sequence-mapping, own-line, 3-level, and extra-space-after-`-` cases; empty, blank-only, comment-only cases. A2's parent guard alone did not fix own-line forms; A3 finding H2-R3 is fixed in `f0957db`. | `0dba03e`, `bdea33e`, `460ca4e`, `cf98c74`, `f0957db` |
| H3/H3-R multiline dump edge cases | Double-quoted escaping for blank-only, leading-whitespace/tab, trailing whitespace, and internal blank lines; explicit indent and chomping; both-oracle tests including compact sequence mappings. | `0dba03e`, `bdea33e`, `460ca4e` |
| H4 Markdown closing hashes | Single maximal-trailing-unescaped-hash scan with backslash parity; repeated runs, escapes, and fuzz cases match mistune. | `80d5d5a` |
| M1/M1-R/M1-R3 frontmatter JSON/TOML/empty fences and reference import | Real reference `python-frontmatter` import (no local shadowing), YAML-only reference comparison, TOML extension assertions tested against own contract, closing-fence variants `--- ` / `----` / `---\t` / opening variants accepted, module contract corrected. A3 found the earlier reference test self-referential and TOML docstring inaccurate; both are corrected in `cf98c74`/`f0957db`. | `0dba03e`, `bdea33e`, `460ca4e`, `cf98c74`, `f0957db` |
| M2/M2-R release-note versions | Release notes list final versions (`yaml 0.4.5`, `markdown 0.4.5`, `frontmatter 0.3.6`) and the bump chain. | `remediation/PROPOSED_RELEASE_NOTES.md` |
| M3/M3-R evidence counts, artifacts, confound, run order | Counts below are measured; raw JSON locations/hashes and benchmark limits are stated below. | this file, `SHA256SUMS` |
| M4/M4-R manifest timestamps | Soup metadata carry-over explained; manifest regenerated after final source commits (the pre-commit formatter rewrote one line, then manifest was regenerated) so scoped modules carry current timestamps. | `manifest.json`, `manifest --check` |
| M5/M5-R/M5-R3 oracle coverage | PyYAML assertions added to older dump tests; residual nested/own-line/whitespace/folded cases covered; hard-coded nested assertions converted to reference comparisons. | `0dba03e`, `460ca4e`, `cf98c74` |
| Low: dead chomping code, all-blank keep, tabs, invalid headers, residual parity | Unused `_parse_chomping_indicator`/`_apply_chomping` removed; all-blank keep fixed; indentation detection uses spaces only; auto-indentation accounts for whitespace-only lines and tabs; shallow comment-only lines and tab-only blank lines match PyYAML; invalid block headers including `| 2` raise `YAMLError` and are tested; folded scalar blank/indented-line behavior aligned with PyYAML. `\r` and flow-style multiline dump limits remain pre-existing documented notes, not fixed here. | `0dba03e`, `bdea33e`, `460ca4e`, `f0957db` |

## Verification

- `ts-build02` (`~/miniforge3/envs/zerodep/bin/python`, CPython 3.12.16), run from the synced worktree at final source head:
  - Four suites: `yaml/test_yaml_correctness.py yaml/test_yaml_safe_names.py markdown/test_markdown_correctness.py frontmatter/test_frontmatter_correctness.py` → **192 passed** (40 + 7 + 86 + 59). `skills/test_skills_correctness.py` → **94 passed, 1 skipped**.
  - `zerodep.py manifest --check` → matches the source tree; `zerodep.py version-check --strict` → exit 0, all modules up-to-date.
  - Local CPython 3.10.20 run of the same four files → 191 passed, 1 skipped (the TOML-specific assertion is guarded because `tomllib` is absent on 3.10). This 3.10 claim was not reproduced on `ts-build02` (its environment is CPython 3.12.16); it is recorded as local evidence only, **未验证** on `ts-build02`.
  - External frozen CommonMark ATX corpus and python-frontmatter pilot files are outside this worktree, so the earlier 17/18 and 4/4 claims are **未验证** here. Reproducible targeted tests and PyYAML/mistune checks above are recorded in this worktree.
- No production modules outside `yaml/`, `markdown/`, `frontmatter/`, and generated `manifest.json` changed. `manifest.json` also carries an inherited `soup.last_updated` correction from base staleness (soup source and `content_hash` unchanged); `manifest --check` passes.
- Version bump chain: base `yaml 0.4.0/markdown 0.4.1/frontmatter 0.3.1`; `fb0026f` `0.4.1/0.4.2/0.3.2`; `b4dc03d` markdown `0.4.3`; `80d5d5a` `0.4.2/0.4.4/0.3.3`; `0dba03e` `0.4.3/0.4.5/0.3.4`; `bdea33e` `yaml 0.4.4/frontmatter 0.3.5` (markdown `0.4.5`); `f0957db` `yaml 0.4.5/frontmatter 0.3.6` (markdown `0.4.5`).

## Review status

Independent reviews A, A2, and A3 rejected earlier heads. The findings of A3 are addressed in `cf98c74` and `f0957db` after the A2 resolution table above had overstated some items; the A3-specific resolutions are listed below. **No independent approval has been recorded (`未确认`)** for the A3 fix head. Author verification is `已验证` for the commands and test suites listed here. Proposed review focus remains: (1) whether anchor/merge support should stay explicitly unsupported, (2) whether Markdown example 69 should be aligned to CommonMark or kept as a mistune-specific boundary, and (3) whether frontmatter no-frontmatter whitespace behavior should change in a later compatibility decision.

### A3-specific resolution

| A3 finding | Resolution | Evidence |
|---|---|---|
| H2-R3 own-line nested block scalars and compact sequence-mapping spacing | Thread enclosing parent/key column through `_parse_node`/`_parse_block_scalar`; use actual key column after `- `; reject `| 2` header whitespace; add PyYAML-oracle tests for own-line empty/comment/explicit-indent 2- and 3-level mappings, sequence items, and extra-space compact sequence mappings. | `cf98c74`, `f0957db`, `yaml/test_yaml_correctness.py` |
| H3-R2 frontmatter closing-fence regression | `_starts_with_fence` and `_is_closing_fence` accept 3+ fence characters with optional trailing spaces/tabs and optional opening trailing whitespace; tests compare trailing-space, `----`, tab, and opening-space cases against real `python-frontmatter`. | `cf98c74`, `f0957db`, `frontmatter/test_frontmatter_correctness.py` |
| M1-R3 self-referential reference test | Test temporarily removes local `frontmatter`/`frontmatter/../yaml` path entries and top-level module names to import installed `python-frontmatter` + PyYAML; verifies reference module path; compares YAML cases only; TOML adjacent-fence tested as zerodep extension contract. | `cf98c74` |
| M2-R3 TOML docstring claim | Module docstring now states fenced YAML matches python-frontmatter; JSON and TOML are zerodep extensions, and python-frontmatter does not detect `+++` out of the box. | `f0957db` |
| M3-R3 overstated A2 resolution table | Table and defect register updated with A3-specific findings and honest residual status; prior claim that all nested cases were resolved was corrected. | `remediation/REVIEW_NOTES.md`, `remediation/DEFECT_REGISTER.md` |
| Low residual tab/comment/header/fence items | Tab-only whitespace lines, shallow comment lines, and `| 2` now match PyYAML or raise `YAMLError`; nested tests use oracle comparisons; `\r` and flow-style multiline dump limits noted as pre-existing. | `cf98c74`, `f0957db` |

## Targeted benchmark summary

Historical benchmark artifacts are not regenerated at final head. Six raw pytest-benchmark JSON files were produced during the earlier repair pass and are absent at HEAD (removed in `9bb1c28`); they exist at commit `d87851f:remediation/measurements/*` and all six SHA-256 digests match `remediation/measurements/SHA256SUMS` (verified from git). `remediation/measurements/benchmark-summary.json` was checked to match every raw fullname, mean, and round count exactly.

- Raw JSON `commit_info` has `id: "unversioned"` (no commit or tree hash). Raw timestamps: post-fix JSONs at `2026-12-15T19:14:42Z`–`19:14:56Z` (project `zerodep-remediation-a`), baseline JSONs at `19:18:00Z`–`19:18:14Z` (project `zerodep-remediation-baseline`). Thus post-fix runs completed first and the baseline was regenerated afterward from a freshly exported parent `1b01f5b` archive. Commit chronology places the post-fix run at the `b4dc03d`-era repaired tree, not at final HEAD; these measurements cover that repaired tree and the baseline only.
- Recorded tree hashes: base `1b01f5b` = `3eb6a3640921eb2991042523f41fcce04be5dd34`; `b4dc03d` = `25c093ae38a580ab359174626484e877b68bc589`. These are the claimed baseline and repaired source tree digests, not values embedded in the raw JSON.
- Aggregate >5% mean changes: YAML 23/56 items, Markdown 2/10, frontmatter 0/12. Excluding the four confounded fixture-dump items, YAML has 19/56 >5% items. These are single-run measurements, not a statistical claim.
- Fixture-dump numbers are confounded and excluded from performance conclusions: `_get_fixture_data` pre-parses fixtures with zerodep's `load`, and base vs repaired trees produce different objects for Docker Compose (parsed `repr` length 49 vs 2932) and Kubernetes (1384 vs 4109 for `load`; parsed fixture dump input differs). The large ratios (`TestFixtureDumpDockerCompose` ~52x zerodep and ~41x PyYAML; `TestFixtureDumpK8sDeployment` ~2.7–3.0x) compare different inputs, not parser/dumper speed. Scale-curve data is generated independently of parser repairs, but remains a single noisy run.
- No before/after performance claim is made for the later A2/A3 fixes (`0dba03e`, `bdea33e`, `cf98c74`, `f0957db`), which were not re-benchmarked.
