# Independent re-review B2 — Workstream B

Scope: branch `fix/high-risk-correctness-audit` at `c5f26a6` (base `1b01f5b`, prior reviewed HEAD `d8b6bec`), read-only review of the nine prior findings and commits `c07c493`, `f450097`, `c5f26a6`. No source edits, commit, push, or merge performed. All pytest runs were on `ts-build02` in isolated `git archive` copies under `/tmp`; no local pytest was run.

## Verdict

**REJECT** — one confirmed MEDIUM public-API compatibility regression introduced by the review fixes. All nine prior findings are verified fixed and the regression suites are meaningful.

## Findings

### F1 (MEDIUM, blocking) — async streaming chunked `timeout=None` now times out immediately
- File: `httpclient/httpclient.py:1240`
- Code: `_aiter_chunked` passes `self._async_timeout or 0.0` to `_aiter_chunked_frames`.
- Prior behavior (`d8b6bec`, and baseline) passed `self._async_timeout` straight to `asyncio.wait_for`, where `None` means no timeout. Other async streaming paths still pass `self._async_timeout` directly (`_aiter_fixed_length` line 1212, `_aiter_until_eof` line 1230).
- Reproduction on `ts-build02` (`/tmp/zerodep-review-b2-base` vs `/tmp/zerodep-review-b2-head`): chunked response served over loopback; `async_get(url, stream=True, timeout=None)` then `await response.aread()`:
  - baseline `d8b6bec`: `b'hello'`
  - HEAD `c5f26a6`: `HttpTimeoutError: Streaming read timed out ...`
  - `async_get(..., timeout=1.0)` works on both.
- Suggested fix: annotate `_aiter_chunked_frames(..., timeout: float | None)` and `_async_read_chunked_body(..., timeout: float | None)`, pass `self._async_timeout` unchanged, and add a regression test for chunked streaming with `timeout=None`.

### F2 (LOW residual, pre-existing) — boolean property schema lost in `allOf` merge
- File: `jsonschema/jsonschema.py:524-534` (`_deep_merge_two`)
- `flatten_schema({"allOf":[{"properties":{"a":False}},{"properties":{"a":{"type":"string"}}}]})` returns `{"properties":{"a":{"type":"string"}}}` and accepts `{"a":"x"}`; `iter_errors({"a":"x"}, original_schema)` rejects via `allOf[0].properties.a`. Same class of error also affects `merge_allof`.
- Pre-existing at baseline and `d8b6bec`, but adjacent to the boolean `allOf` fixes. Suggest handling boolean property schemas when merging (`False` dominates, `True` is identity), or appending an `allOf` false constraint, plus regression tests.

### F3 (LOW) — boolean `anyOf` simplification edge cases
- File: `jsonschema/jsonschema.py:662-685` (`_simplify_node`)
- `flatten_schema({"anyOf":[False,{"type":"null"}]})` returns `{"nullable":True}`; `iter_errors(1, result)` is `[]` (accepts every value). Also `{"anyOf":[True],"oneOf":[{"type":"string"}]}` simplifies to `{}` and loses the sibling `oneOf`, because `base` excludes both `anyOf` and `oneOf`. Pre-existing null-only/union simplification limitation exposed by the new boolean branches. Suggest preserving the remaining `oneOf` sibling and not emitting `nullable` without a type.

### F4 (LOW) — dead code / duplication
- `jsonschema/jsonschema.py:586-588`: `_false_schema()` is unused.
- `jsonschema/jsonschema.py:365-366` and `372-373`: duplicate `if not siblings: return base`.
- Cleanup only.

### F5 (LOW) — test coverage gap for sync bodyless invalid `Content-Length`
- File: `httpclient/test_httpclient_truncated.py:655-679`
- `test_bodyless_responses_ignore_invalid_content_length` exercises only `AsyncClient`/`async_get`. A direct probe showed sync `HEAD` and `GET 304` with `Content-Length: abc` also return `b""`; add sync assertions so the parity fix is locked. Sync `GET` 200 invalid `Content-Length` is locked by the other parametrized test.

### F6 (LOW, informational) — new protobuf tests pass on `d8b6bec`
- `protobuf/test_protobuf_correctness.py:1266`, `:1282`: all four new tests from `c07c493` pass on `d8b6bec` (4 passed), and the two nested/map tests fail on baseline `1b01f5b` (2 failed, 2 passed). Thus they guard the baseline defect but do not distinguish the `f450097` parent-end threading from the `d8b6bec` top-level end check. A targeted differential probe and 200k random + structured fuzz runs found no prior-vs-HEAD accept/reject difference. Tests are not weakened; parent-end threading is defense in depth.

## Verification performed (ts-build02, Python 3.12.16)

- Isolated head copy `/tmp/zerodep-review-b2-head` (from `git archive HEAD`).
- Focused suite (`TestInvalidPaddedCiphertext`, `TestMalformedWireInputs`, `TestBooleanReferenceAndArraySubschemas`, `httpclient/test_httpclient_truncated.py`):
  - HEAD: **80 passed**.
  - Baseline `1b01f5b` + final tests: **64 failed, 16 passed**.
  - Prior HEAD `d8b6bec` + final tests: **33 failed, 47 passed** (9 AES public-path failures, 8 jsonschema failures, 16 HTTP failures) — new tests exercise the review fixes.
- Full high-risk suite on HEAD: **4239 passed, 2 skipped, 3 warnings** (matches audit's `4237 + 2 final trailer tests`).
- Baseline full high-risk run (without the 7-test truncated file): **4159 passed, 2 skipped**; `4159 + 7 = 4166`, consistent with audit counts.
- Prior findings 1-7 spot-checked by tests; finding 8 (`soup.last_updated` `2026-12-12T01:24:16-06:00` from `632781b`, unchanged `content_hash`) and finding 9 (counts above) verified.
- Hooks on working tree: `pre-commit run --all-files` passed all six hooks (`ruff`, `ruff format`, `ty 0.0.54`, `manifest check`, `dunder version check`, `complexipy` with max complexity 45; `_aiter_chunked_frames` 35, `_async_request` 38, `_sync_request` 45). Worktree remained clean after checks.
- `ruff check` and `ruff format --check` on all changed Python files passed; `ty check` passed; `complexipy` all four modules passed; `manifest --check` and `version-check --dunder` passed.
- No source/API signature break other than F1; `_expect_body` has `getattr(..., True)` fallback for manually constructed `StreamingResponse` objects.
