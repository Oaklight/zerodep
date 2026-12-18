# Proposed release notes (do not publish automatically)

## Correctness fixes (audit workstream B)

- **aes**: reject malformed padded ciphertext lengths with a controlled validation error in pure-Python ECB/CBC decryption; empty ciphertext no longer passes through PKCS#7 unpad. Bump `aes` to 0.5.2.
- **protobuf**: reject truncated length-delimited, nested, packed, map, and unknown-field wire payloads; reject partial packed fixed-width elements, packed varint/enum overruns, invalid field number 0, and overlong unknown varints. Bump `protobuf` to 0.4.6.
- **jsonschema**: preserve boolean `$defs` targets through `$ref` and validate boolean `prefixItems` and `contains` subschemas. Bump `jsonschema` to 0.4.7.
- **httpclient**: apply bodyless-response rules in async buffered paths, reject premature EOF in async chunked/fixed bodies with `HttpConnectionError`, validate chunk framing, and ignore transfer framing on bodyless streaming responses. Bump `httpclient` to 0.8.3.
- **png**: no source fix in this PR; compatibility differences against Pillow found during the audit are documented only, in `audit/HIGH_RISK_CORRECTNESS_AUDIT.md` and `audit/DEFECT_REGISTER.md`. No version bump.

## Validation

- Added regression tests for every confirmed defect, including independent-review findings; focused pre-fix baseline produced 70 failed / 17 passed, post-fix produced 87 passed.
- Clean baseline full high-risk suite: 4166 passed, 2 skipped, 3 warnings; fixed full high-risk suite: 4246 passed, 2 skipped, 3 warnings on ts-build02 (Python 3.12.16).
- Protobuf parity probe against `protoc` 36.1 and google-protobuf 7.34.1: 31/32 cases same accept/reject; the single difference is the documented incompatible-wire-type compatibility behavior.
- `pre-commit run --all-files` passed (ruff, ruff format, ty, manifest check, dunder version check, complexipy).
- Compatibility differences left unchanged and documented in `audit/HIGH_RISK_CORRECTNESS_AUDIT.md` and `audit/DEFECT_REGISTER.md` (JSON numeric equality/multipleOf tolerance, PNG malformed handling, AES OpenSSL padded-decrypt validation now consistent `ValueError`, protobuf incompatible wire-type handling, unresolved `$ref` warning/drop).
- Performance smoke measurements are single-run noisy-host checks with external/unverified raw artifacts, not reliable evidence; see `audit/PERFORMANCE_MEASUREMENTS.md`.
- No historical E1-E3 evidence, frozen snapshots, or benchmark records modified. Review required before merge; no automatic merge or release performed.
