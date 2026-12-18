# XML and table contracts (declared before first replay)

Scope: six XML and three tabulate pairs. Both exact release reference pins are installed locally and the inputs are deterministic. Replay the paired archived methods once without timing. Use original fixtures, keywords, and callables. Capture arguments before and after, both results, exceptions and console streams. Audit opens, network and process events during the call, excluding setup. Unexpected I/O requires review before calling a pair equivalent. No nondeterministic field is excluded.

* `json-tree-v1`: XML parse callers consume a mapping. Compare the full JSON-compatible tree preserving scalar types and list order, ignoring mapping key order. Require two dictionaries. Different keys, attributes, text, scalar types or child sequence fail.
* `utf8-text-v1`: an XML unparse or grid table consumer can store text verbatim. Require strings with identical UTF-8 bytes, including whitespace and line endings. Disagreement alone does not mean the XML is invalid or the table unreadable.

Both contracts require identical fixtures, successful returns, unchanged arguments and no console output. Verify the implementation code filename against the pinned Git blob and the reference code filename against the named distribution and RECORD digest. Record this as a new replay; Python minor version and optional dependencies can differ from the original job. The nine archived methods discard the benchmark return value and contain no output comparison.
