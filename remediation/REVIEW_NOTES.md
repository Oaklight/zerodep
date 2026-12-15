# E1–E3 remediation review notes (Workstream A)

Scope: `yaml`, `markdown`, and `frontmatter` only; frozen research snapshots and historical benchmark records are unchanged.

## Adjudication

### E1 YAML discrepancies (historical source `4e731c6`, PyYAML 6.0.3)

1. **GitHub Actions dump — supported-contract violation (fixed).** `dump` emitted a literal block scalar under a nested mapping with only two spaces of indentation regardless of nesting depth. PyYAML rejected the output; the dump's own parser accepted it. The dumper now indents block-scalar content to the value's actual level. The minimal reproducer is `{"a": {"b": "line1\nline2\n"}}`, which now round-trips and is accepted by PyYAML. Regression test is in `yaml/test_yaml_correctness.py`.
2. **Docker Compose load — documented unsupported behavior plus a sibling-loss defect (partially fixed).** The fixture uses YAML anchors/aliases and merge keys (`&common-env`, `<<: *common-env`), explicitly outside the module's documented “common subset” (no anchors/aliases, tags, merge keys). The unresolved semantic difference is the merge-key expansion into `app`/`worker` environments; this is **not** claimed fixed. The supported behavior was still defective: an anchored mapping followed by another top-level mapping caused the parser to discard subsequent sibling mappings (`services`, `volumes`, `networks`). The parser now skips a deeper unsupported line rather than terminating the current mapping, preserving the siblings. Regression test verifies `services` is retained and explicitly records the unsupported anchor value. Full anchor/merge parity remains out of scope and unresolved.
3. **Kubernetes multi-document load — supported-contract violation (fixed).** A sequence item beginning with `|`/`>` was parsed as the literal string `"|"` instead of a block scalar, and remaining documents/mapping entries after scalar content were skipped by line-count logic. Sequence block scalars now decode correctly; block-scalar consumption uses raw line positions, including blank/comment lines. The fixture now yields three documents matching PyYAML's typed tree. Regression tests cover nested sequence mapping scalars, root sequence scalars, and following mapping keys.

### E4.2 frontmatter body-newline discrepancies

Both cases preserve metadata and differ only in surrounding body whitespace. This was treated as a supported drop-in compatibility defect because the module declares itself a `python-frontmatter` replacement and its own tests only normalized content with `.strip()`. Confirmed against `python-frontmatter` 1.1.0: cases 3 and 4 previously returned `body\n` / `\nparagraph\n`; now return `body` / `paragraph`. Regression tests are in `frontmatter/test_frontmatter_correctness.py`. The no-frontmatter behavior is kept unchanged (existing contract), since the discrepancy cases are fenced frontmatter. Serialization also now uses the reference blank line between closing fence and body and strips the overall serialized string, matching `python-frontmatter`'s template; this fixes the action side of the same round-trip contract. Existing frontmatter tests and downstream `skills` tests pass.

### E4.2 Markdown heading discrepancies

Five of six CommonMark ATX heading discrepancies are supported-contract violations under the module's declared “drop-in replacement for mistune” and CommonMark-subset contract, and are fixed: indented ATX headings (0–3 spaces), trailing closing hashes, headings interrupting paragraphs, continuation indentation, and empty headings containing only hashes. An additional edge regression found after the first patch (unescaped hashes without whitespace and backslash-escaped hashes) was fixed and covered by tests in `markdown/test_markdown_correctness.py`. Signed as a separate commit.

Example 69 (`"    # foo\n"`) remains discrepant under the external CommonMark oracle only in the trailing newline inside `<pre><code>`: zerodep and `mistune.html` emit `<pre><code># foo</code></pre>`, while CommonMark expects `<pre><code># foo\n</code></pre>`. This is documented as a **comparator/reference boundary**, not silently normalized or changed, because the module's declared primary reference is `mistune.html` and its existing contract matches that output. It remains an unresolved external-conformance difference.

## Verification

- `ts-build02` (`~/miniforge3/envs/zerodep/bin/python`, CPython 3.12.16), command run on the synced worktree:
  - `yaml/test_yaml_benchmark.py` / `markdown/test_markdown_benchmark.py` / `frontmatter/test_frontmatter_benchmark.py` baseline and post-fix JSONs are stored in `remediation/measurements/` (baseline regenerated from parent commit `1b01f5b` in a fresh `git archive` tree; post-fix JSONs are from the repaired source tree).
  - Relevant correctness suites after fixes: `yaml/test_yaml_correctness.py yaml/test_yaml_safe_names.py markdown/test_markdown_correctness.py frontmatter/test_frontmatter_correctness.py` → 156 passed. `skills/test_skills_correctness.py` also passed in the combined run (146 passed, 1 skipped with frontmatter subset).
  - External frozen CommonMark ATX corpus: 17/18 pass; remaining example 69 difference is the documented trailing-newline comparator boundary above. External python-frontmatter pilot cases: 4/4 now match.
- No production modules outside `yaml/`, `markdown/`, `frontmatter/`, and generated `manifest.json` were changed. No push/merge/release.

## Review status

Independent human review is **未确认**: these local notes are the author check, not a second-reviewer approval. Proposed review focus: (1) whether anchor/merge support should remain explicitly unsupported, (2) whether Markdown example 69 should be aligned to CommonMark or documented as a mistune-specific contract, and (3) whether the frontmatter no-frontmatter whitespace behavior should be changed in a later compatibility decision.

## Targeted benchmark summary (after fixed tree vs parent `1b01f5b` archive)

Measurements are from one pytest-benchmark run per module in each tree on ts-build02. Regression threshold listed here is >5% mean change; absolute means and raw JSON are retained, not just ratios.

- **yaml**: 56 before items, 56 after items; changes >5%: [('test_load_zerodep[500KB]', 0.0, 0.0, 0.855), ('test_pyyaml', 0.0, 0.0, 2.976), ('test_dump_zerodep[1KB]', 0.0, 0.0, 1.07), ('test_load_pyyaml[50KB]', 0.0, 0.0, 0.944), ('test_load_pyyaml[100B]', 0.0, 0.0, 0.943), ('test_dump_zerodep[500B]', 0.0, 0.0, 1.061), ('test_dump_zerodep[500KB]', 0.0, 0.0, 1.285), ('test_zerodep', 0.0, 0.0, 2.713), ('test_dump_zerodep[100B]', 0.0, 0.0, 1.056), ('test_dump_pyyaml[50KB]', 0.0, 0.0, 1.067), ('test_dump_pyyaml[1KB]', 0.0, 0.0, 0.935), ('test_dump_zerodep[5KB]', 0.0, 0.0, 1.055), ('test_load_pyyaml[10KB]', 0.0, 0.0, 0.837), ('test_dump_zerodep[100KB]', 0.0, 0.0, 1.268), ('test_load_pyyaml[500B]', 0.0, 0.0, 0.947), ('test_load_zerodep[100B]', 0.0, 0.0, 0.919)].
- **markdown**: 10 before items, 10 after items; changes >5%: [('test_mistune', 0.0, 0.0, 0.93)].
- **frontmatter**: 12 before items, 12 after items; changes >5%: none.
