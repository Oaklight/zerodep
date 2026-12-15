# Proposed release notes (do not publish automatically)

## Correctness fixes (audit workstream B)

- **aes**: reject malformed padded ciphertext lengths with a controlled validation error in pure-Python ECB/CBC decryption; empty ciphertext no longer passes through PKCS#7 unpad. Bump `aes` to 0.5.1.
- **protobuf**: reject truncated length-delimited, nested, packed, map, and unknown-field wire payloads; reject partial packed fixed-width elements, packed varint/enum overruns, invalid field number 0, and overlong unknown varints. Bump `protobuf` to 0.4.5.
- **jsonschema**: preserve boolean `$defs` targets through `$ref` and validate boolean `prefixItems` and `contains` subschemas. Bump `jsonschema` to 0.4.5.
- **httpclient**: apply bodyless-response rules in async buffered paths, reject premature EOF in async chunked/fixed bodies with `HttpConnectionError`, validate chunk framing, and ignore transfer framing on bodyless streaming responses. Bump `httpclient` to 0.8.1.

## Validation

- Added regression tests for every confirmed defect; focused pre-fix baseline produced 28 failed / 5 passed, post-fix produced 33 passed.
- Full high-risk correctness suite: 4199 passed, 2 skipped, 3 warnings on ts-build02 (Python 3.12.16).
- Protobuf parity probe against `protoc` 36.1 and google-protobuf 7.34.1: 31/32 cases same accept/reject; the single difference is the documented incompatible-wire-type compatibility behavior.
- `pre-commit run --all-files` passed (ruff, ruff format, ty, manifest check, dunder version check, complexipy).
- Compatibility differences left unchanged and documented in `audit/HIGH_RISK_CORRECTNESS_AUDIT.md` and `audit/DEFECT_REGISTER.md` (JSON numeric equality/multipleOf tolerance, PNG malformed handling, AES exception class on OpenSSL path, protobuf incompatible wire-type handling, unresolved `$ref` warning/drop).
- Performance smoke measurements are single-run noisy-host checks, not reliable evidence; see `audit/PERFORMANCE_MEASUREMENTS.md`.
- No historical E1-E3 evidence, frozen snapshots, or benchmark records modified. Review required before merge; no automatic merge or release performed.
