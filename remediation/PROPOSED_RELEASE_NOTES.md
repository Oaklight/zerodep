## Proposed release notes

### Fixed
- `yaml`: serialize multiline strings with correct nested block-scalar indentation and safe double-quoted escaping for blank-only/tab/whitespace edge cases; preserve exact trailing-newline and indentation semantics; decode sequence-item block scalars and consume raw line spans without losing sibling mappings/items; align folded-scalar and chomping behavior (including all-blank keep) with PyYAML; preserve root and aligned-indicator block-scalar indentation/content; reject malformed block-scalar headers with `YAMLError`; retain sibling mappings after unsupported anchored constructs.
- `markdown`: parse indented ATX headings (up to three spaces), interrupt paragraphs with ATX headings, trim continuation indentation, and correctly distinguish closing hashes from literal or escaped heading content (including repeated hash runs).
- `frontmatter`: align fenced YAML body surrounding-whitespace stripping and serialization blank-line formatting with `python-frontmatter`; accept reference-compatible closing fences (trailing spaces/tabs, 3+ fence characters) and adjacent empty fences; strip surrounding body whitespace and outer serialized content whitespace consistently for the zerodep JSON/TOML extensions; preserve existing no-frontmatter behavior.

### Compatibility notes
- YAML anchors/aliases and merge keys remain unsupported as a documented subset boundary; Docker Compose merge-key semantics remain unresolved. Malformed block-scalar headers now raise `YAMLError` instead of being accepted as literal text.
- Markdown keeps mistune-compatible indented-code output; CommonMark example 69's trailing code newline remains an explicit external-oracle boundary.
- Frontmatter JSON/TOML outside-whitespace stripping is explicit zerodep behavior; JSON and TOML support are extensions beyond `python-frontmatter` (which does not detect `+++` out of the box).
- Module versions bumped from base (`yaml 0.4.0`, `markdown 0.4.1`, `frontmatter 0.3.1`) to final `yaml 0.4.6`, `markdown 0.4.5`, `frontmatter 0.3.6` through intermediate review-fix commits.
