# MCP

Model Context Protocol client -- zero dependencies, stdlib only, Python 3.10+.

> **Replaces:** `mcp` (official SDK, client side)

## Overview

The MCP module implements the client side of the [Model Context Protocol](https://modelcontextprotocol.io/specification/2026-07-28) for remote servers. It speaks the modern stateless revision (`2026-07-28`) by default: the client calls `server/discover`, sends the protocol version, client identity and capabilities in every request's `_meta`, and mirrors the request in the `MCP-Protocol-Version`, `Mcp-Method` and `Mcp-Name` headers. Servers that predate the modern revision are handled through the `initialize` handshake (`2025-11-25` and earlier) and, when required, the deprecated HTTP+SSE transport (`2024-11-05`).

When the server supports the modern revision, there is no session, no `initialize`, no `GET` stream and no `DELETE`. Each request is independent, and a broken request-scoped SSE stream is re-issued once with a new request id.

Release 0.2 adds multi round-trip requests (MRTR), `x-mcp-header` tool parameter headers, `subscriptions/listen` change streams, per-result server info, per-request log levels and explicit cache hints. Release 0.3 adds resources, resource templates, prompts and completion.

| File | Description | Dependencies |
|------|-------------|--------------|
| `mcp.py` | MCP client: protocol types, modern discovery, Streamable HTTP transport, legacy handshake and HTTP+SSE fallback | `jsonrpc`, `httpclient`, `sse` |

The module is built from five layers:

1. **Protocol types** -- tolerant dataclass models that keep unknown fields
2. **Streamable HTTP transport** -- one `POST` per client message, JSON or request-scoped SSE replies
3. **Modern discovery** -- `server/discover`, per-request `_meta`, no sessions
4. **Legacy compatibility** -- `initialize` handshake and the 2024-11-05 HTTP+SSE fallback
5. **`MCPClient`** -- lifecycle, tools, resources, prompts and completion

## How to Use in Your Project

Use the CLI to copy the module and its dependencies:

```bash
zerodep add mcp
```

Or copy the files directly:

```bash
cp mcp/mcp.py jsonrpc/jsonrpc.py httpclient/httpclient.py sse/sse.py your_project/
```

Then import the client:

```python
from mcp import MCPClient
```

## Quick Start

```python
import asyncio

from mcp import MCPClient


async def main() -> None:
    async with MCPClient(
        "https://example.com/mcp",
        headers={"Authorization": "Bearer ..."},
        timeout=30.0,
    ) as client:
        tools = await client.list_tools()
        for tool in tools:
            print(tool.name, tool.input_schema)

        result = await client.call_tool("get_weather", {"location": "Paris"})
        if result.is_error:
            print("tool failed:", result.text)
        else:
            print(result.text, result.structured_content)


asyncio.run(main())
```

`MCPClient` initializes on entry. A tool-level failure is returned with `CallToolResult.is_error` set; it is not raised. Protocol errors, HTTP errors and transport failures are raised as separate exception types.

### Transports

Streamable HTTP is the default. Two constructors cover the other transports:

```python
# Local server over stdin/stdout: one JSON-RPC object per line, logs on stderr.
async with MCPClient.from_stdio(
    "python", ["server.py"], env={"TOKEN": token}
) as client:
    tools = await client.list_tools()

# Legacy HTTP+SSE only: no Streamable HTTP request is attempted.
async with MCPClient.from_sse("https://example.com/sse") as client:
    tools = await client.list_tools()
```

stdio uses the `initialize` handshake directly, like the official SDK; it never sends `server/discover`. Closing the client closes the child's stdin, waits, then terminates and kills a server that ignores EOF. `MCPClient(url, transport="sse")` is equivalent to `from_sse`, and that mode offers `2024-11-05` by default. A broken legacy stream is reopened with `Last-Event-ID` up to `sse_reconnect_attempts` times (default 3), honoring a server `retry:` interval. `subscriptions/listen` is HTTP-only; on stdio it raises `MCPProtocolError`. `StdioTransport` is exported for callers that want the raw message layer.

### Multi Round-Trip Requests

A server may answer `tools/call` with `resultType: "input_required"`. Supply an input handler to collect the requested values; the client echoes `requestState` exactly and retries with a new JSON-RPC id:

```python
async def handle_input(required):
    print("server needs:", required.input_requests)
    return {
        "login": {"action": "accept", "content": {"name": "octocat"}},
    }


result = await client.call_tool(
    "deploy",
    {"service": "api"},
    input_handler=handle_input,
    max_input_rounds=3,
)
```

Without a handler, the client raises `MCPInputRequiredError` with the parsed result attached.

`max_input_rounds` counts retries after the first request: `N` retries allow `N + 1` requests, and the default is 10. `max_input_rounds=0` raises on the first interim result instead of retrying. An interim result that carries only `requestState` is a poll: the client sends no `inputResponses`, does not call the handler, and backs off 50, 100, 200, then 250 ms between retries.

### Tool Parameter Headers

After `list_tools()`, the client reads `x-mcp-header` annotations from each tool's `inputSchema`. During `tools/call` it mirrors the annotated string, integer and boolean arguments into `Mcp-Param-{Name}` headers. Missing arguments and explicit `null` values are omitted; so are arrays and objects, which have no header rendering. Scalars render as the official SDK renders them, and non-ASCII, control characters and edge whitespace use the Base64 sentinel. Handshake-era calls never carry these headers.

Tools with invalid annotations are excluded from `tools/list` with a warning. If the server rejects a call with `-32020`, the client refreshes `tools/list` and retries once.

### Change Subscriptions

```python
sub = await client.subscribe({"toolsListChanged": True})
async with sub:
    async for notification in sub:
        print(notification["method"])
```

`subscribe()` returns after the server acknowledges the filter. Iterate the subscription for notifications, or use it as an async context manager. A callback passed as `on_tools_changed` still fires.

### Resources

```python
resources = await client.list_resources()
templates = await client.list_resource_templates()
result = await client.read_resource("file:///project/README.md")
print(result.text)
```

`list_resources()` and `list_resource_templates()` follow `nextCursor`. `read_resource()` returns `ResourceContents` items with either `text` or `blob`; `result.text` raises when any item is binary. Blobs are validated as base64 when parsed. `resources/read` may return `input_required`; pass `input_handler=` as with `tools/call`.

### Prompts

```python
prompts = await client.list_prompts()
prompt = await client.get_prompt("code_review", {"code": source})
for message in prompt.messages:
    print(message.role, message.content.type)
```

`prompts/get` may also use MRTR. Prompt arguments must map strings to strings.

### Completion

```python
result = await client.complete_prompt("code_review", "language", "py")
print(result.completion.values)

result = await client.complete_resource_template(
    "file:///{path}", "path", "src"
)
```

`complete()` accepts an explicit `ref` and `argument`; the two helpers build the standard references. `context` carries already resolved arguments.

Resource, prompt and completion methods raise `MCPCapabilityError` when the server did not advertise the matching capability. `resources/read` and `prompts/get` use the same MRTR retry semantics as `tools/call`, including `max_input_rounds`.

## API Reference

### Types

| Type | Description |
|------|-------------|
| `MCPTool` | Tool name, title, description, input/output schema and annotations |
| `ContentBlock` | Tool result content block (text, image, audio, resource, link) |
| `CallToolResult` | Content blocks, structured content, `resultType` and the `isError` flag |
| `InitializeResult` | Negotiated version, server capabilities and server info |
| `DiscoverResult` | Modern `server/discover` result: supported versions, capabilities, server info, TTL and cache scope |
| `ListToolsResult` | One `tools/list` page with `next_cursor`, `ttlMs`, `cacheScope` and `resultType` |
| `Resource` | Resource URI, name, title, MIME type, size, icons, annotations and metadata |
| `ResourceTemplate` | RFC 6570 URI template, name, MIME type, icons and annotations |
| `ResourceContents` | One text or base64 `blob` content item with `is_text` / `is_blob` |
| `ListResourcesResult` | One `resources/list` page with cursor and cache hints |
| `ListResourceTemplatesResult` | One `resources/templates/list` page with cursor and cache hints |
| `ReadResourceResult` | `resources/read` contents with cursor-free cache hints and a `text` helper |
| `Prompt` | Prompt name, title, description and `PromptArgument` list |
| `PromptArgument` | Prompt argument name, description and `required` flag |
| `PromptMessage` | Prompt message role and `ContentBlock` |
| `ListPromptsResult` | One `prompts/list` page with cursor and cache hints |
| `GetPromptResult` | `prompts/get` description and messages |
| `Completion` | Completion values with `total` and `has_more` |
| `CompletionArgument` | Name and current value of the argument being completed |
| `CompletionContext` | Already resolved arguments for a completion request |
| `CompleteResult` | `completion/complete` result wrapper |
| `InputRequiredResult` | MRTR interim result with `input_requests`, opaque `request_state` and result metadata |
| `SubscriptionAcknowledgment` | The notification subset a server accepted for a subscription |
| `CacheHint` | `ttlMs` and `cacheScope` with a local freshness clock; `has_known_scope` flags unknown scopes |
| `Implementation` | Client or server name, version and related metadata |
| `ClientCapabilities` / `ServerCapabilities` | Capability objects |

All types provide `from_dict()` and `to_dict()`. Unknown fields are kept in an `extra` dictionary, so newer servers do not lose data when a reply passes through the client.

### Client

| Method | Description |
|--------|-------------|
| `MCPClient.from_stdio(command, args, ...)` | Class method: spawn a server and use the stdio transport |
| `MCPClient.from_sse(url, ...)` | Class method: use the legacy HTTP+SSE transport only |
| `initialize()` | Discover a modern server or run the `initialize` handshake; idempotent |
| `discover()` | Return the `server/discover` result, or raise when the server uses the handshake |
| `list_tools()` | Follow `nextCursor` until every tool is fetched |
| `list_tools_page(cursor=None)` | Fetch one page; tools with invalid header annotations are excluded |
| `call_tool(name, arguments, input_handler=..., max_input_rounds=...)` | Call a tool, retrying MRTR `input_required` results |
| `list_resources()` / `list_resources_page(cursor=None)` | List resources with cursor pagination |
| `list_resource_templates()` / `list_resource_templates_page(cursor=None)` | List resource templates with cursor pagination |
| `read_resource(uri, input_handler=..., max_input_rounds=...)` | Read text or binary contents, retrying MRTR results |
| `list_prompts()` / `list_prompts_page(cursor=None)` | List prompts with cursor pagination |
| `get_prompt(name, arguments, input_handler=..., max_input_rounds=...)` | Resolve a prompt, retrying MRTR results |
| `complete(ref, argument, context=None)` | Request completion suggestions for a prompt or template |
| `complete_prompt(name, argument, value, context=None)` | Completion helper for a prompt argument |
| `complete_resource_template(uri_template, argument, value, context=None)` | Completion helper for a template argument |
| `subscribe(notifications)` | Open a `subscriptions/listen` stream after acknowledgment |
| `close()` | Close subscriptions and release HTTP resources; send `DELETE` only for a legacy session |

`async with MCPClient(...)` is the recommended lifecycle. The client also exposes `is_modern`, `discover_result`, `server_capabilities`, `server_info`, `protocol_version`, `tools_changed`, `resources_changed` and `prompts_changed`. A list-change notification sets the matching flag and calls the configured callback. The client does not refetch a list just because a notification arrived; it does refresh `tools/list` after a `-32020` header rejection. A tools-list change clears cached tool schemas so a later call cannot reuse stale header annotations.

### Errors

| Error | Meaning |
|-------|---------|
| `MCPJSONRPCError` | The server returned a JSON-RPC error object |
| `MCPHTTPError` | The server returned an HTTP error status |
| `MCPSessionExpired` | HTTP 404 for a legacy request that carried a session id |
| `MCPTransportError` | Connection or stream failure |
| `MCPStreamError` | A modern request-scoped SSE stream closed before the response arrived |
| `MCPTimeoutError` | The total request timeout expired |
| `MCPProtocolError` | The peer sent an invalid or unsupported MCP message |
| `MCPUnsupportedVersionError` | The server reported a version the client cannot speak, with the versions it supports |
| `MCPCapabilityError` | The request needs a capability the server did not advertise |
| `MCPInputRequiredError` | The server needs MRTR input and no handler supplied it; `.result` holds the typed interim result |
| `MCPSubscriptionError` | A subscription stream was malformed, out of order or closed unexpectedly |
| `MCPResponseTooLargeError` | A body or SSE stream exceeded the size cap |

### Transport controls

`MCPClient` passes these controls to `httpclient`:

- `headers` -- caller headers such as `Authorization`
- `timeout` -- total time for one MCP operation
- `io_timeout` -- time for each HTTP read/write
- `max_response_size` -- cap on JSON bodies and SSE streams
- `max_pagination_rounds` -- limit on list pages
- `follow_redirects`, `max_redirects`, `verify`
- `resolve_to` -- pin the TCP peer to a validated IP address
- `proxy`, `auth`

## Transport Behavior

- Every client message is one `POST` to the MCP endpoint with `Accept: application/json, text/event-stream`.
- A request may be answered by one JSON object or by a request-scoped SSE stream. The final response terminates the stream.
- A modern request carries the protocol version, client identity and capabilities in `params._meta`, and repeats the version and method in the `MCP-Protocol-Version` and `Mcp-Method` headers. `tools/call`, `prompts/get` and `resources/read` also send `Mcp-Name`; non-ASCII values use the specification's Base64 sentinel.
- `tools/call` mirrors `x-mcp-header` arguments into `Mcp-Param-{Name}` headers on the modern transport only. Scalars render the way the SDK renders them; `null`, arrays and objects produce no header. Values are encoded with the Base64 sentinel when they are not plain ASCII.
- A tool definition with an invalid `x-mcp-header` annotation is excluded from `tools/list`; the other tools remain usable. A `-32020` response to `tools/call` triggers one `tools/list` refresh and one retry.
- A `tools/call` may return `resultType: "input_required"`. The client can retry through `input_handler`, echoing `requestState` exactly and sending `inputResponses`; each retry uses a new JSON-RPC id. `max_input_rounds` bounds retries after the first request (default 10); `0` raises on the first interim result. A `requestState`-only result is polled with 50 to 250 ms backoff and no handler call. Without a handler for input requests it raises `MCPInputRequiredError`.
- `subscriptions/listen` opens a long-lived SSE stream. The filter must match the server's advertised `tools`, `prompts` and `resources` capabilities, and URI subscriptions also need `resources.subscribe`. The client consumes `notifications/subscriptions/acknowledged` before returning, validates the subscription id on every message, and ends cleanly on the final response. Every terminal path closes the HTTP response. Closing the stream is the cancellation signal.
- `serverInfo` in any result's `_meta` updates `MCPClient.server_info`. A per-request or client-level `logLevel` is placed in modern `_meta`. Cacheable results expose a `cache_hint` with TTL clamped at zero.
- Modern requests have no session id. The client sends no `GET` stream, no `DELETE` and no `Last-Event-ID`; a broken request-scoped stream is re-issued once with a new request id instead of being resumed.
- If `server/discover` answers with `UnsupportedProtocolVersionError` (`-32022`), the client retries once with the newest mutually supported version, or surfaces the error when none exists. `MissingRequiredClientCapabilityError` (`-32021`) and `HeaderMismatchError` (`-32020`) surface instead of triggering legacy fallback; `tools/call` handles `-32020` with a schema refresh and one retry.
- An empty or unrecognized `400` means the server predates the modern revision. The client falls back to the `initialize` handshake, offering `2025-11-25` first.
- On the handshake path, `MCP-Session-Id` from `initialize` is sent on every later request. A `404` for a request that carried the session id starts a new session and retries the request once.
- If `initialize` receives `400`, `404` or `405` with a body that is not a recognized modern JSON-RPC error, the transport issues a `GET`, expects an `endpoint` event, and switches to the deprecated HTTP+SSE transport.
- On the handshake path, the SSE reader ignores the priming event, honors `retry`, and stops when the response for the request id arrives. A stream that closes early is resumed once with `Last-Event-ID` via `GET`.
- `close()` sends `DELETE` only for a handshake-era session and treats `405 Method Not Allowed` as success.
- The modern revision defines no client-to-server HTTP notifications. A timeout closes the request stream; `notifications/cancelled` is sent only on handshake-era transports.
- The stdio transport writes one JSON-RPC object per line to the child's stdin and reads the same framing from its stdout. stderr carries logs only and is never parsed. Messages are UTF-8 and a line longer than `max_message_size` is an error.
- `from_stdio()` inherits `HOME`, `LOGNAME`, `PATH`, `SHELL`, `TERM` and `USER` (the same set as the official SDK) and merges `env`; `cwd` sets the child's working directory. Concurrent requests are matched by id, notifications reach the message handler, and a response with an unknown id is ignored.
- stdio `close()` closes stdin, waits `termination_timeout` (2 s), then calls `terminate()` and finally `kill()`. Each request timeout also bounds a blocked write, so a server that stops reading stdin cannot wedge the client. A write timeout means the line is still queued, not discarded: the child may receive it once it resumes reading, so do not blindly retry a non-idempotent notification. POSIX starts the child in its own session and signals the whole process group; Windows calls `taskkill /T` so descendants die with the server. Pending requests fail with `MCPTransportError`, and a request after close raises the same error. `subscriptions/listen` is HTTP-only and raises `MCPProtocolError` on stdio.
- `from_sse()` and `transport="sse"` skip Streamable HTTP and open the legacy SSE `GET` stream first. A broken legacy stream is reopened with `Last-Event-ID` up to `sse_reconnect_attempts` times (default 3), using the server's `retry:` interval when present and `sse_reconnect_delay` otherwise. The budget resets after each successful reconnect, a malformed event is skipped instead of reconnecting, and a pending response is bounded by `io_timeout`. Legacy SSE has no session id, so `close()` sends no `DELETE`.
- Server-initiated requests are answered by the transport: `ping` gets an empty object result and any other method gets `-32601 method not found`. Notifications still reach the message handler.

## Security

- Credentials in `Authorization`, `Cookie`, API-key and similar headers never appear in `repr`, logs or exception messages. URL userinfo is removed from display and converted to basic auth.
- Response bodies echoed in HTTP errors are scrubbed of known credential values.
- A legacy `endpoint` event that points to a different origin is refused, so the client does not send credentials there.
- `x-mcp-header` names must be valid HTTP field-name tokens. Arguments are type-checked and Base64-encoded when they contain non-ASCII, control characters, edge whitespace or the sentinel pattern, so a tool argument cannot inject a header or fold a new line.
- Use `follow_redirects=False` when an address policy must inspect the next hop, and `resolve_to` to pin the validated address.
- Response bodies and SSE streams are bounded, pagination is bounded, and MRTR round trips are bounded.

## Current Scope

This release is a client only. It covers the modern stateless protocol (`2026-07-28`), compatibility with handshake-era servers, the Streamable HTTP, stdio and legacy HTTP+SSE transports, tools, MRTR, `x-mcp-header`, `subscriptions/listen`, resources, resource templates, prompts and completion.

The server side, OAuth flows and server-initiated requests outside MRTR are not included. The intended first consumer is a gateway that expands an MCP server's tools into ordinary function tools.
