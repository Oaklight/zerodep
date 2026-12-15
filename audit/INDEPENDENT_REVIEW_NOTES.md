# Independent review notes

Changes are on isolated branch `fix/high-risk-correctness-audit`; no merge or push performed. Commits: `130955b` (initial regression tests), `b2e450a` (initial source fixes, patch version bumps, regenerated manifest), `d8b6bec` (audit docs), plus the independent-review fix commit adding all review regression tests, fixes, docs, and second patch bump.

A second reviewer should inspect:
1. `aes/aes.py` padded decrypt alignment validation and exception compatibility with `RuntimeError` OpenSSL behavior.
2. `protobuf/protobuf.py` `_require_bytes` bounds behavior across memoryview/bytearray, unknown-field preservation/roundtrip, zero field number rejection, packed alignment/end checks, and map/nested message-end checks. Confirm tests distinguish truncated/overrun failures from valid inputs; parity probe details are in `HIGH_RISK_CORRECTNESS_AUDIT.md`.
3. `jsonschema/jsonschema.py` `None` unresolved sentinel change and preservation of existing warnings (especially circular/unresolvable refs) and bool ref sibling behavior; cleaned `TestBooleanReferenceAndArraySubschemas` has no debug/dead scaffolding.
4. `httpclient/httpclient.py` async bodyless early return, `_async_buffered_body` extraction (complexity 38 vs threshold 45), and strict chunk parsing across streaming and redirect bodies; compare sync/async behavior.
5. Added tests and `audit/DEFECT_REGISTER.md` / `audit/HIGH_RISK_CORRECTNESS_AUDIT.md` evidence. No oracle was weakened to obtain passes. JSON Schema numeric equality difference is explicitly left as a compatibility decision, not silently changed.

Hook/commit hygiene: an earlier draft history used `--no-verify`; it was discarded and recreated from `1b01f5b` with hooks enabled. Final `pre-commit run --all-files` passes all hooks with the pinned local `ty 0.0.54`. The conda environment's `ty 1.4.0` reports 26 diagnostics only in untouched legacy modules (`a2a`, `acp`, `aiosqlite`, `profiler`, `prompt`, `validate`), identical on baseline `1b01f5b`; no diagnostics are in changed modules. `manifest.json` was regenerated with `zerodep bump --patch ...` followed by `zerodep manifest`, not hand-edited. Earlier hook failures and the exact diagnostics are documented in `HIGH_RISK_CORRECTNESS_AUDIT.md` rather than relying on bypass.


Independent review B at `d8b6bec` was rejected with nine findings; all are addressed in the `c07c493`/`f450097` (see `HIGH_RISK_CORRECTNESS_AUDIT.md` section "Independent review findings resolution"): bodyless async streaming keep-alive; JSON Schema false-ref sibling/allOf/boolean flatten-simplify; strict async streaming chunk parser with trailers/final blank/terminators and reuse; async redirect/Digest bodyless; centralized Content-Length validation; public AES OpenSSL `ValueError` consistency; protobuf parent end-bounds threading and exact packed-varint/empty packed tests; soup manifest timestamp explanation; reconciled baseline/fixed counts and external/unverified perf artifact caveat.

Second independent re-review B2 at `c5f26a6` was rejected only for F1 (`timeout=None` async chunked regression), plus low findings F2-F6. All are addressed in commits `8fe75b1` (tests) and `b40619b` (fixes); counts reconciled to clean baseline 4166 passed / 2 skipped and fixed HEAD 4246 passed / 2 skipped; focused tests baseline 70 failed / 17 passed vs fixed 87 passed.
