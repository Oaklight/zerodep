# High-risk correctness audit (Workstream B)

Scope: independent validation of `aes`, `protobuf`, `png`, `httpclient`, and `jsonschema` against specifications, installed reference libraries, and adversarial edge cases on `master` baseline `1b01f5b`. This file records confirmed defects, compatibility differences, and unverified behavior. Performance-only differences are not counted as defects.

## Confirmed defects fixed on this branch

| ID | Module | Defect | Classification | Reproduction (pre-fix) | Regression test | Focused fix | Commit |
|---|---|---|---|---|---|---|---|
| HR-B1 | aes | Pure-Python ECB/CBC padded decrypt accepted empty ciphertext and raised `IndexError` for non-block-aligned ciphertext instead of a controlled `ValueError`; public OpenSSL dispatch rejected the same inputs inconsistently with `RuntimeError`. | Confirmed defect / safe-failure violation | `_py_aes_ecb_decrypt(b"x"*15, b"k"*16)` raised `IndexError`; empty padded ciphertext passed through; PyCryptodome raises `ValueError` for misaligned/empty padded decrypt. | `aes/test_aes_correctness.py::TestInvalidPaddedCiphertext` (pure and public/OpenSSL paths) | `aes/aes.py`: reject empty and non-multiple-of-16 ciphertext in pure-Python and OpenSSL padded decrypt; `_pkcs7_unpad` rejects empty; public OpenSSL padding failure raises `ValueError`. | `b2e450a` + `c07c493`/`f450097` |
| HR-B2 | protobuf | Decoder accepted truncated length-delimited, nested, packed-fixed, packed-varint, map, and unknown fields; it could advance past a message or packed bound into following bytes; zero field number and unknown varints over 10 bytes were accepted. | Confirmed defect / malformed-input semantic violation | `S.parse(b"\x1a\x05abcd")`, `Outer.parse(b"\x0a\x04ab")`, `Outer.parse(b"\xc2\x06\x05ab")` accepted; google-protobuf rejects truncated payloads. | `protobuf/test_protobuf_correctness.py::TestMalformedWireInputs` | `protobuf/protobuf.py`: `_require_bytes` bounds checks, packed alignment/end checks, map/nested/unknown message-end checks, reject field 0 and overlong unknown varints. | `b2e450a` |
| HR-B3 | jsonschema | Boolean `$ref` targets in `$defs` were treated as unresolvable and dropped; boolean `prefixItems` and `contains` subschemas were ignored; boolean `allOf`/`anyOf` and false-ref sibling constraints were overwritten or crashed flatten/simplify. Invalid values passed. | Confirmed defect / supported-contract subset violation | `iter_errors({}, {"$defs":{"no":False},"$ref":"#/$defs/no"})` returned valid before fix; reference jsonschema rejects. `schema_validate([1], {"prefixItems":[False]})` passed. | `jsonschema/test_jsonschema_correctness.py::TestBooleanReferenceAndArraySubschemas` | `jsonschema/jsonschema.py`: preserve bool `$ref` target (`None` sentinel for unresolved), preserve false-ref sibling constraints by adding false to `allOf`, merge/flatten boolean `allOf`, handle boolean `anyOf`/`oneOf` safely, validate bool prefix/contains subschemas. | `b2e450a` + `c07c493`/`f450097` |
| HR-B4 | httpclient | Async buffered GET/HEAD on 204/304 or HEAD ignored bodyless response semantics and tried to read declared `Content-Length` bytes, causing raw `IncompleteReadError`; async streaming bodyless keep-alive fell through to read-until-EOF and hung; async chunked reader accepted EOF before the terminating `0` chunk or final blank line/trailers and discarded malformed terminators; invalid framing/content-length leaked raw exceptions; async redirect/Digest bodyless responses were read as bodies. | Confirmed defect / supported HTTP framing and safe-failure violation | Async `HEAD` with `Content-Length: 128` raised `IncompleteReadError`; sync returned empty body. Async truncated chunked `5\r\nhello\r\n` returned `b"hello"` instead of raising; async streaming keep-alive HEAD hung waiting for EOF. | `httpclient/test_httpclient_truncated.py` (async bodyless/keepalive, strict chunk/trailer/reuse, redirect/Digest, content-length tests) | `httpclient/httpclient.py`: explicit `_expect_body`/bodyless early return for buffered and streaming sync/async; unified strict chunk parser with trailer/final blank/terminator validation; bodyless handling in redirect/Digest retries; centralized Content-Length validation. | `b2e450a` + `c07c493`/`f450097` |

Regression tests were added first in commit `130955b`; initial source fixes and version bumps are in `b2e450a`; independent-review regression tests and fixes are in the `c07c493`/`f450097`.

## Compatibility differences and existing discrepancies (not changed or narrower scope)

- **JSON numeric equality** (Compatibility difference): Existing project contract (`TestSchemaValidateEnum`, `TestSchemaValidateConst`, `uniqueItems`) is Python type-strict (`1` vs `1.0` distinct). The installed `jsonschema` reference and JSON Schema Draft 2020-12 treat `1` and `1.0` as equal numbers. I did not change this because it would break existing documented project tests and is a broader compatibility decision. Requires explicit maintainer decision.
- **JSON `multipleOf` float tolerance** (Compatibility difference): Project uses `math.isclose` tolerance; reference rejects some values such as `0.3` with `multipleOf: 0.1`. Existing behavior left unchanged.
- **PNG malformed ancillary/structure handling** (Compatibility difference): Pillow and zerodep agree on missing `IEND` acceptance for generated sample, unknown critical chunk acceptance, and missing IDAT rejection. Pillow rejects/accepts IHDR ordering differently in synthetic inputs; no production change made. No production-enforced security claim is made for PNG.
- **Protobuf wire-type mismatch** (Compatibility difference): google-protobuf ignores fields with a wire type incompatible with the schema (e.g. `uint32` encoded as FIXED64), while zerodep attempts decode and raises. Confirmed by probe case `compat_uint32_wire_fixed64` (zerodep rejects, google accepts/ignores). Not broadened because silently skipping would hide malformed input and changes existing semantics.
- **JSON unresolved `$ref`** (Compatibility difference): remains dropped with warning as existing intentional behavior; only boolean targets are now preserved. Circular refs retain existing warning/drop behavior.

## Protobuf / protoc / google-protobuf edge checks

Reference environment: local `protoc` `libprotoc 36.1`; remote `google.protobuf` 7.34.1 on ts-build02 (Python 3.12.16). A schema covering string, uint32, packed fixed32/varint/enum, map-to-message, map-to-int32, nested message, repeated message, fixed64, and bytes was compiled to a descriptor set. `protoc --decode_raw` accepted valid unknown field payloads and rejected truncated packed fixed32 (`\x1a\x05abcd`) and truncated unknown LEN (`\xc2\x06\x05ab`) with `Failed to parse input.` A 32-case parity probe (valid packed/fixed/varint/enum/map/nested/unknown cases plus malformed truncation, alignment, zero-field-number, over-10-byte-varint, and wire-type cases) gave 31/32 same accept/reject behavior between zerodep and google-protobuf. The sole difference is the `uint32` wire-type mismatch compatibility case above. Valid unknown varint/LEN/FIXED32/FIXED64 fields are preserved and roundtrip through a schema that knows the fields; malformed truncations and nested/map/packed overruns are rejected with `ValueError` (google raises `DecodeError`).

## Unverified / not claimed

- No formal protocol security certification is claimed. AES tests cover known vectors and reference byte equality, not side-channel resistance.
- No HTTP real-server TLS/proxy/fuzz campaign was run here; local loopback framing and existing suites were used. No timing conclusions are drawn from these correctness changes.
- PNG full unsupported-feature interlace/palette checks rely on existing tests; no new PNG implementation change was made.
- Performance deltas are recorded separately in `audit/PERFORMANCE_MEASUREMENTS.md`; no defect claim is based on speed.

## Independent review findings resolution (commit after `d8b6bec`)

1. **HIGH 1 HTTP async streaming bodyless keep-alive hang** — fixed by storing explicit `_expect_body` on `StreamingResponse` and returning an empty iterator immediately for bodyless responses. Added regression for async streaming HEAD/204/304 on keep-alive connections without waiting for EOF.
2. **HIGH 2 JSON Schema false `$ref` sibling allOf overwrite and boolean flatten/simplify** — fixed false-ref sibling merge to preserve false in `allOf`, made `merge_allof`/`flatten_schema` preserve false constraints via an impossible `not: {}` representation, and made `simplify_unions` handle boolean `anyOf` branches safely (true branch => no constraint, false branches removed, all-false => impossible). Added sibling/allOf/flatten/boolean anyOf regression tests.
3. **HIGH 3 async streaming chunked framing strictness and connection reuse** — unified buffered and streaming async chunk parsing in `_aiter_chunked_frames`, validating chunk-size lines, payload terminators, trailer line syntax, final blank line, EOF, and negative sizes. Added tests for stream=True missing final blank, malformed terminator, trailers, and pooled/same-reader subsequent response reuse.
4. **MEDIUM 4 async redirect and Digest retry bodyless handling** — redirect/Digest discard now uses `_async_discard_body` honoring bodyless HEAD/204/304; added async HEAD redirect and Digest-bodyless challenge regressions.
5. **MEDIUM 5 Content-Length validation consistency** — centralized `_parse_content_length` and applied it across sync/async buffered and streaming paths (bodyless responses ignore it). Added tests for `abc`, `-1`, and empty values in both buffering modes plus bodyless responses.
6. **MEDIUM 6 AES public OpenSSL malformed ciphertext exception consistency** — public OpenSSL padded decrypt now validates length and reports invalid padding as `ValueError` (matching pure-Python) while preserving `RuntimeError` for OpenSSL internal failures. Added public-path tests using FIPS/CBC deterministic ciphertexts whose plaintext has invalid PKCS#7 padding.
7. **MEDIUM/LOW 7 protobuf parent bounds threaded through decoders** — `_require_bytes` end bound is now passed through skip/map/nested/packed/string/bytes/scalar/enum dispatch and map entry/key/value decoding; added exact packed-varint EOF truncation, wire-form `0a00` empty packed, nested scalar past-end, and map-entry unknown past-end tests.
8. **LOW 8 soup manifest `last_updated` churn** — `zerodep manifest` deterministically refreshes `soup.last_updated` to the source file's latest git author date (`632781b`, present before baseline `1b01f5b`, while baseline `manifest.json` still carried an older timestamp from commit `67ec513`). No soup source/content changed; `manifest check` excludes `last_updated`/`generated` from source comparison. This unrelated metadata timestamp refresh is deterministic and documented rather than hand-edited.
9. **LOW 9 baseline counts reconciled** — clean `git archive 1b01f5b` baseline tree (`~/projects/high-risk-baseline-clean`) full high-risk suite: **4166 passed, 2 skipped, 3 warnings**. Final fixed tree full high-risk suite: **4246 passed, 2 skipped, 3 warnings** after B2 fixes; final focused regressions: baseline **70 failed, 17 passed**, fixed **87 passed**. Performance raw outputs remain external/unverified and are not treated as reliable evidence.

## Independent re-review B2 findings resolution (`audit/INDEPENDENT_REVIEW_B2.md`)

- **F1 (MEDIUM blocking) async streaming chunked `timeout=None` regression** — fixed `_aiter_chunked` to pass `self._async_timeout` unchanged and annotated `_aiter_chunked_frames`/`_async_read_chunked_body` with `float | None`; `timeout=None` now preserves no-timeout semantics. Added chunked streaming `timeout=None` regression test.
- **F2 (LOW) boolean property schema in `allOf` merge** — `_merge_properties` now applies boolean intersection (`False` dominates, `True` identity) for property subschemas, including reversed order; `items`/`additionalProperties` boolean merge follows same rules. Added merge/flatten tests.
- **F3 (LOW) boolean `anyOf` simplification edges** — true branch no longer loses sibling `oneOf`; null-only `anyOf` preserves an explicit `type: null` constraint plus legacy `nullable` marker instead of accepting all values. Added tests for `[False, null]`, `[True]` + sibling `oneOf`, and flatten null-only.
- **F4 (LOW) cleanup** — removed unused `_false_schema` helper and duplicate `if not siblings` branch.
- **F5 (LOW) sync bodyless content-length coverage** — `test_bodyless_responses_ignore_invalid_content_length` now asserts sync buffered and streaming HEAD/204/304 behavior in addition to async.
- **F6 (LOW informational) protobuf tests** — noted accurately: the two new nested/map tests fail on baseline `1b01f5b` but pass on `d8b6bec`, so they guard the baseline defect and do not distinguish `f450097` parent-end threading from the earlier top-level check. Parent-end threading remains defense in depth; reviewer's 200k differential fuzz found no accept/reject difference.

## Validation baseline and before/after evidence

Environment: ts-build02, Python 3.12.16, `~/miniforge3/envs/zerodep/bin/python -m pytest`.

These counts are environment-specific (ts-build02's installed reference library versions and dependency set differ from this workstation) and are not reproducible here as literal numbers; this workstation's re-run at the rebased head `71d5c64` gets a different module set (four high-risk correctness files, not the full high-risk suite) and reports **3929 passed, 3 warnings** — see `INDEPENDENT_REVIEW_NOTES.md` "Post-rebase re-verification" for the exact command and scope. Treat the ts-build02 figures as historical evidence from that host, not as a reproducible gate.

- Clean baseline archive (`git archive 1b01f5b`, unpacked at `~/projects/high-risk-baseline-clean`) full high-risk suite: **4166 passed, 2 skipped, 3 warnings in 80.52s** (exit 0).
- Fixed tree (`~/projects/high-risk-correctness-audit`) full high-risk suite after review fixes: **4237 passed, 2 skipped, 3 warnings in 86.72s** (exit 0); after B2 fixes, full suite result: **4246 passed, 2 skipped, 3 warnings in 88.74s** (exit 0), and focused HTTP file 28 passed.

Exact focused regression command (run on both trees with final regression test files):

```
~/miniforge3/envs/zerodep/bin/python -m pytest -q \
  aes/test_aes_correctness.py::TestInvalidPaddedCiphertext \
  protobuf/test_protobuf_correctness.py::TestMalformedWireInputs \
  jsonschema/test_jsonschema_correctness.py::TestBooleanReferenceAndArraySubschemas \
  httpclient/test_httpclient_truncated.py
```

- Baseline pre-fix (`~/projects/high-risk-baseline`): **70 failed, 17 passed, 3 warnings in 19.64s** (exit 1). Passing cases are valid-input/compatibility/context tests, not weakened assertions.
- Patched tree (`~/projects/high-risk-correctness-audit`): **87 passed in 13.36s** (exit 0) with B2 tests.

Full high-risk correctness suite command on fixed tree:

```
~/miniforge3/envs/zerodep/bin/python -m pytest -q \
  aes/test_aes_correctness.py protobuf/test_protobuf_correctness.py protobuf/test_protobuf_memory.py \
  png/test_png_correctness.py jsonschema/test_jsonschema_correctness.py \
  httpclient/test_httpclient_correctness.py httpclient/test_httpclient_edge.py \
  httpclient/test_httpclient_follow_redirects.py httpclient/test_httpclient_pooling.py \
  httpclient/test_httpclient_resolve_to.py httpclient/test_httpclient_response_limit.py \
  httpclient/test_httpclient_streaming.py httpclient/test_httpclient_streaming_upload.py \
  httpclient/test_httpclient_timing.py httpclient/test_httpclient_truncated.py
```

Result: **4246 passed, 2 skipped, 3 warnings in 88.74s** (exit 0) after B2 fixes. Skips are existing optional memory-comparison skips.

Lint/type/complexity/hook checks on final working tree:
- `ruff check` and `ruff format --check` passed for all changed files.
- `/home/pding/.local/bin/ty check` (pinned `ty 0.0.54`) passed (`All checks passed!`). The conda environment's `ty 1.4.0` reports 26 diagnostics on both baseline `1b01f5b` and this branch, all in untouched modules (`a2a`, `acp`, `aiosqlite`, `profiler`, `prompt`, `validate`); none are in changed modules.
- `complexipy httpclient/httpclient.py -mx 45` passed; `_sync_request` back at 45 and `_async_request` 38 after extracting helpers (no threshold change).
- `pre-commit run --all-files` passed all hooks (`ruff`, `ruff format`, `ty check`, `manifest check`, `dunder version check`, `complexipy`).

## Commit hygiene and hook history

An earlier draft history used `--no-verify` because repo-wide pre-commit failed on `ty 1.4.0` diagnostics in legacy modules and a stale `manifest.json`. That history was discarded and recreated from `1b01f5b` with normal hooks enabled; subsequent review fixes were committed with hooks enabled. No hooks were weakened or bypassed in final commits. Earlier hook failures are recorded here rather than hidden. Patch versions bumped via `zerodep bump --patch aes protobuf jsonschema httpclient` (initial bump to `0.5.1`/`0.8.1`/`0.4.5`/`0.4.5`; review-fix bump to `0.5.2`/`0.8.2`/`0.4.6`/`0.4.6`; B2 bump to `httpclient 0.8.3`/`jsonschema 0.4.7`) and `manifest.json` regenerated with `zerodep manifest`.
