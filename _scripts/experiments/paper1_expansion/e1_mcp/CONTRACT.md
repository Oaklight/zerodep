# E1 contract: mcp (predeclared before running)

`mcp` has zero rows in the historical 301-pair population and zero rows in
the `test/e1-remaining-semantic-audit` worktree's 258-pair cohort (it
postdates both). This is a from-scratch E1 contract, not an extension of the
historical population, built on the same methodology
(`_scripts/experiments/e1_remaining/protocol.md`): predeclare the population,
fixture and comparator before running; never coerce types or mask
differences to force agreement; mark `not_replayable`/`unverified` honestly.

## Shared fixture

A single reference-SDK server (`server.py`, built entirely from the
`mcp` reference SDK 2.3.0's `MCPServer`/`run_streamable_http_async`, zero
zerodep code) exposes one tool, `echo(text: str) -> str`, over
Streamable HTTP at `/mcp`. Both the zerodep `MCPClient` and the reference
`mcp.ClientSession` + `streamable_http_client` connect to the *same* running
server process per pair, so the comparison is client-vs-client against one
independent implementation -- not zerodep-vs-zerodep.

zerodep's `MCPClient` defaults to a newer stateless `server/discover`
protocol the reference SDK does not implement. To keep the comparison fair,
the zerodep client is constructed with
`protocol_version=HANDSHAKE_PROTOCOL_VERSIONS[0]` so both clients negotiate
the same standard `initialize`/`notifications/initialized` handshake the
reference SDK speaks.

## Population (3 pairs)

| pair_id | operation | zerodep call | reference call |
|---|---|---|---|
| mcp/TestInitialize | `initialize` handshake | `MCPClient(url, protocol_version=HANDSHAKE_PROTOCOL_VERSIONS[0])` as context manager, reading `client.initialize_result` | `ClientSession.initialize()` |
| mcp/TestListTools | `tools/list` | `client.list_tools()` | `ClientSession.list_tools()` |
| mcp/TestCallTool | `tools/call` on `echo` | `client.call_tool("echo", {"text": "hello operation contract"})` | `ClientSession.call_tool("echo", {"text": "hello operation contract"})` |

## Comparator

`comparator_id = mcp-serialized-object-v1`: typed structural equality via
`snap.py:snap_generic` (the same hash-leaf structural fingerprint used by the
acp cohort in `e1_remaining/remaining_worker.py`), applied to each side's
public result converted to a plain JSON-compatible tree
(`to_dict()` on the zerodep side, `model_dump(mode="json")` on the reference
side).

### Predeclared exclusions (fields compared out of scope, not masked post-hoc)

- JSON-RPC `id` values: sequential/caller-chosen correlation IDs, not part of
  the result payload; neither client exposes them in the decoded result.
- `mcp-session-id` HTTP header: per-connection transport bookkeeping, not
  part of the MCP result object on either side.
- Any field both results agree is intentionally absent is not a discrepancy;
  a field present on one side and absent on the other is.

## Result categories

Identical to the existing E1 schema: `equivalent`, `discrepant`,
`unverified`, `not_replayable`. `not_replayable` is used only when the
reference SDK's API genuinely cannot be driven to produce a comparable
artifact for an operation (documented with a one-line reason), never as a
way to avoid an inconvenient result.

Source commit for the zerodep side: current working tree HEAD of
`/home/pding/projects/zerodep` at the time this contract was written.
Reference version: `mcp==2.3.0` (installed, see `pip show mcp`).
zerodep working-tree HEAD: `da1852a3a2da28b2e307b7856cab38cd1416285a` (uncommitted; produced on branch `feature/bench-pairing-alias`).
