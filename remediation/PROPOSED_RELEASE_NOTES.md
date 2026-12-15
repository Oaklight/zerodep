## Proposed release notes

### Fixed
- `yaml`: serialize multiline strings with correct nested block-scalar indentation so output is readable by external YAML parsers; decode sequence-item block scalars and consume their raw line spans correctly; retain sibling mappings after unsupported anchored constructs.
- `markdown`: parse indented ATX headings (up to three spaces), interrupt paragraphs with ATX headings, trim continuation indentation, and correctly distinguish closing hashes from literal or escaped heading content.
- `frontmatter`: align fenced-body whitespace and serialization blank-line formatting with `python-frontmatter` while preserving existing no-frontmatter behavior.

### Compatibility notes
- YAML anchors/aliases and merge keys remain unsupported and are documented as a subset boundary; Docker Compose merge-key semantics remain unresolved.
- Markdown keeps mistune-compatible indented-code output; CommonMark example 69's trailing code newline remains an explicit external-oracle boundary.
- Module versions bumped: `yaml` 0.4.1, `markdown` 0.4.3 (first fix 0.4.2; follow-up heading fix 0.4.3), `frontmatter` 0.3.2.
