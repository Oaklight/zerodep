# E1 mcp contract: results (2026-12-18)

Executed per `CONTRACT.md` via `run_pair.py`, both clients against one
reference-SDK server process, zero fabricated pairs, zero pairs skipped.

| pair_id | result |
|---|---|
| mcp/TestInitialize | equivalent |
| mcp/TestListTools | equivalent |
| mcp/TestCallTool | discrepant |

Full structural fingerprints and raw failure detail: `results/semantic_pair_audit.csv`.

## Root cause of the one discrepancy (verified against the raw wire, not just
the decoded objects)

`mcp/TestCallTool`: the reference SDK's `CallToolResult.model_dump()` always
emits `resultType: "complete"` even when nothing on the wire set it (a
client-side Python default, not a value the server sent). Verified directly:
a raw `curl` round-trip against the same server
(`{"jsonrpc":"2.0","id":2,"result":{"content":[...],"isError":false,
"structuredContent":{"result":"x"}}}`) shows no `resultType` key on the wire
at all. zerodep's `CallToolResult.from_dict()` leaves `result_type=None` when
the wire omits it, and `to_dict()` correctly omits a field that was never
set, so zerodep's output is the more literal reflection of the wire.

This is the same discrepancy *shape* the `test/e1-remaining-semantic-audit`
cohort already found for `acp`: "reference includes model-default fields
zerodep omits." Per `protocol.md` methodology, this is reported as-is, not
excluded or coerced after the fact — `CONTRACT.md`'s predeclared exclusions
did not name `resultType`, so it is not masked.
