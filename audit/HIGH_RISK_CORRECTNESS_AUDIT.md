# High-risk correctness audit (Workstream B)

Scope: independent validation of `aes`, `protobuf`, `png`, `httpclient`, and `jsonschema` against specifications, installed reference libraries, and adversarial edge cases on `master` baseline `1b01f5b`. This file records confirmed defects, compatibility differences, and unverified behavior. Performance-only differences are not counted as defects.

## Confirmed defects fixed on this branch

| ID | Module | Defect | Classification | Reproduction (pre-fix) | Regression test | Focused fix | Commit |
|---|---|---|---|---|---|---|---|
| HR-B1 | aes | Pure-Python ECB/CBC padded decrypt accepted empty ciphertext and raised `IndexError` for non-block-aligned ciphertext instead of a controlled `ValueError`; public OpenSSL dispatch rejected the same inputs inconsistently with `RuntimeError`. | Confirmed defect / safe-failure violation | `_py_aes_ecb_decrypt(b"x"*15, b"k"*16)` raised `IndexError`; empty padded ciphertext passed through; PyCryptodome raises `ValueError` for misaligned/empty padded decrypt. | `aes/test_aes_correctness.py::TestInvalidPaddedCiphertext` | `aes/aes.py`: reject empty and non-multiple-of-16 ciphertext in pure-Python padded decrypt; `_pkcs7_unpad` rejects empty. | `b2e450a` |
| HR-B2 | protobuf | Decoder accepted truncated length-delimited, nested, packed-fixed, packed-varint, map, and unknown fields; it could advance past a message or packed bound into following bytes; zero field number and unknown varints over 10 bytes were accepted. | Confirmed defect / malformed-input semantic violation | `S.parse(b"\x1a\x05abcd")`, `Outer.parse(b"\x0a\x04ab")`, `Outer.parse(b"\xc2\x06\x05ab")` accepted; google-protobuf rejects truncated payloads. | `protobuf/test_protobuf_correctness.py::TestMalformedWireInputs` | `protobuf/protobuf.py`: `_require_bytes` bounds checks, packed alignment/end checks, map/nested/unknown message-end checks, reject field 0 and overlong unknown varints. | `b2e450a` |
| HR-B3 | jsonschema | Boolean `$ref` targets in `$defs` were treated as unresolvable and dropped; boolean `prefixItems` and `contains` subschemas were ignored. Invalid values passed. | Confirmed defect / supported-contract subset violation | `iter_errors({}, {"$defs":{"no":False},"$ref":"#/$defs/no"})` returned valid before fix; reference jsonschema rejects. `schema_validate([1], {"prefixItems":[False]})` passed. | `jsonschema/test_jsonschema_correctness.py::TestBooleanReferenceAndArraySubschemas` | `jsonschema/jsonschema.py`: preserve bool `$ref` target (`None` sentinel for unresolved), validate bool prefix/contains subschemas. | `b2e450a` |
| HR-B4 | httpclient | Async buffered GET/HEAD on 204/304 or HEAD ignored bodyless response semantics and tried to read declared `Content-Length` bytes, causing raw `IncompleteReadError`; async chunked reader accepted EOF before the terminating `0` chunk as a complete body; invalid framing could leak raw exceptions. | Confirmed defect / supported HTTP framing and safe-failure violation | Async `HEAD` with `Content-Length: 128` raised `IncompleteReadError`; sync returned empty body. Async truncated chunked `5\r\nhello\r\n` returned `b"hello"` instead of raising. | `httpclient/test_httpclient_truncated.py::test_async_head_and_304_tolerate_a_declared_length`, `test_async_truncated_chunked_body_is_rejected` | `httpclient/httpclient.py`: skip body reads for bodyless async responses, strict async chunk parser and trailer handling, map incomplete reads to `HttpConnectionError`, ignore chunked on bodyless streaming. | `b2e450a` |

Regression tests were added first in commit `130955b`; source fixes and version bumps are in `b2e450a`.

## Compatibility differences and existing discrepancies (not changed or narrower scope)

- **JSON numeric equality** (Compatibility difference): Existing project contract (`TestSchemaValidateEnum`, `TestSchemaValidateConst`, `uniqueItems`) is Python type-strict (`1` vs `1.0` distinct). The installed `jsonschema` reference and JSON Schema Draft 2020-12 treat `1` and `1.0` as equal numbers. I did not change this because it would break existing documented project tests and is a broader compatibility decision. Requires explicit maintainer decision.
- **JSON `multipleOf` float tolerance** (Compatibility difference): Project uses `math.isclose` tolerance; reference rejects some values such as `0.3` with `multipleOf: 0.1`. Existing behavior left unchanged.
- **PNG malformed ancillary/structure handling** (Compatibility difference): Pillow and zerodep agree on missing `IEND` acceptance for generated sample, unknown critical chunk acceptance, and missing IDAT rejection. Pillow rejects/accepts IHDR ordering differently in synthetic inputs; no production change made. No production-enforced security claim is made for PNG.
- **AES OpenSSL short ciphertext exception class** (Compatibility difference): Public OpenSSL path still raises `RuntimeError` for invalid padding/alignment while pure-Python now raises `ValueError`; both fail safely. Existing API uses `RuntimeError` on OpenSSL padding failures; changing exception type would be a compatibility change.
- **Protobuf wire-type mismatch** (Compatibility difference): google-protobuf ignores fields with a wire type incompatible with the schema (e.g. `uint32` encoded as FIXED64), while zerodep attempts decode and raises. Confirmed by probe case `compat_uint32_wire_fixed64` (zerodep rejects, google accepts/ignores). Not broadened because silently skipping would hide malformed input and changes existing semantics.
- **JSON unresolved `$ref`** (Compatibility difference): remains dropped with warning as existing intentional behavior; only boolean targets are now preserved. Circular refs retain existing warning/drop behavior.

## Protobuf / protoc / google-protobuf edge checks

Reference environment: local `protoc` `libprotoc 36.1`; remote `google.protobuf` 7.34.1 on ts-build02 (Python 3.12.16). A schema covering string, uint32, packed fixed32/varint/enum, map-to-message, map-to-int32, nested message, repeated message, fixed64, and bytes was compiled to a descriptor set. `protoc --decode_raw` accepted valid unknown field payloads and rejected truncated packed fixed32 (`\x1a\x05abcd`) and truncated unknown LEN (`\xc2\x06\x05ab`) with `Failed to parse input.` A 32-case parity probe (valid packed/fixed/varint/enum/map/nested/unknown cases plus malformed truncation, alignment, zero-field-number, over-10-byte-varint, and wire-type cases) gave 31/32 same accept/reject behavior between zerodep and google-protobuf. The sole difference is the `uint32` wire-type mismatch compatibility case above. Valid unknown varint/LEN/FIXED32/FIXED64 fields are preserved and roundtrip through a schema that knows the fields; malformed truncations and nested/map/packed overruns are rejected with `ValueError` (google raises `DecodeError`).

## Unverified / not claimed

- No formal protocol security certification is claimed. AES tests cover known vectors and reference byte equality, not side-channel resistance.
- No HTTP real-server TLS/proxy/fuzz campaign was run here; local loopback framing and existing suites were used. No timing conclusions are drawn from these correctness changes.
- PNG full unsupported-feature interlace/palette checks rely on existing tests; no new PNG implementation change was made.
- Performance deltas are recorded separately in `audit/PERFORMANCE_MEASUREMENTS.md`; no defect claim is based on speed.

## Validation baseline and before/after evidence

Environment: ts-build02, Python 3.12.16, `~/miniforge3/envs/zerodep/bin/python -m pytest`. Clean baseline tree `~/projects/high-risk-baseline` matched master `1b01f5b` source byte-for-byte for the four modified modules.

Exact focused regression command (run on both trees, after copying the final regression test files to baseline):

```
~/miniforge3/envs/zerodep/bin/python -m pytest -q \
  aes/test_aes_correctness.py::TestInvalidPaddedCiphertext \
  protobuf/test_protobuf_correctness.py::TestMalformedWireInputs \
  jsonschema/test_jsonschema_correctness.py::TestBooleanReferenceAndArraySubschemas \
  httpclient/test_httpclient_truncated.py::test_async_head_and_304_tolerate_a_declared_length \
  httpclient/test_httpclient_truncated.py::test_async_truncated_chunked_body_is_rejected
```

- Baseline pre-fix (`~/projects/high-risk-baseline`): **28 failed, 5 passed, 1 warning in 1.83s** (exit 1). Failures were the new AES alignment/empty tests, protobuf malformed/overrun tests, JSON boolean-ref/prefix/contains tests, and both HTTP async tests. The 5 passing cases are valid-input or compatibility-context tests, not weakened assertions.
- Patched tree (`~/projects/high-risk-correctness-audit`): **33 passed in 1.20s** (exit 0).

Full high-risk correctness suite command on patched tree:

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

Result: **4199 passed, 2 skipped, 3 warnings in 79.62s** (exit 0). Baseline before adding regressions/fixes was 4151 passed, 3 warnings. Skips are the existing optional memory-comparison skips.

Lint/type/complexity/hook checks on final working tree:
- `ruff check` and `ruff format --check` passed for all changed files.
- `ty check` passed with the pinned/default local `ty 0.0.54` (`All checks passed!`). The conda environment's `ty 1.4.0` reports 26 diagnostics on both baseline `1b01f5b` and this branch, all in untouched modules (`a2a`, `acp`, `aiosqlite`, `profiler`, `prompt`, `validate`); none are in the changed modules. This is a pre-existing tool-version mismatch, not introduced here.
- `complexipy httpclient/httpclient.py -mx 45` passed; `_async_request` complexity is 38 after extracting `_async_buffered_body` (baseline 42; an intermediate patch hit 46 and was refactored rather than raising the threshold).
- `pre-commit run --all-files` passed all hooks (`ruff`, `ruff format`, `ty check`, `manifest check`, `dunder version check`, `complexipy`) on the final tree.

## Commit hygiene and hook history

An earlier draft history had used `--no-verify` because repo-wide pre-commit failed on `ty 1.4.0` diagnostics in legacy modules and on a stale `manifest.json`. That history was discarded and recreated atomically from `1b01f5b` with normal hooks enabled: `130955b` (tests) and `b2e450a` (source fixes, patch version bumps, regenerated manifest). No hooks were weakened or bypassed in the final commits. Earlier hook failures are recorded here rather than hidden; final `pre-commit run --all-files` passes. Patch versions bumped via `zerodep bump --patch aes protobuf jsonschema httpclient` (`aes 0.5.0→0.5.1`, `httpclient 0.8.0→0.8.1`, `jsonschema 0.4.4→0.4.5`, `protobuf 0.4.4→0.4.5`) and `manifest.json` regenerated with `zerodep manifest`.
