# MCP

Model Context Protocol client -- zero dependencies, stdlib only, Python 3.10+.

> **Replaces:** `mcp` (official SDK, client side)

## Overview

The MCP module implements the client side of the [Model Context Protocol](https://modelcontextprotocol.io/specification/2026-07-28) for remote servers. It speaks the modern stateless revision (`2026-07-28`) by default: the client calls `server/discover`, sends the protocol version, client identity and capabilities in every request's `_meta`, and mirrors the request in the `MCP-Protocol-Version`, `Mcp-Method` and `Mcp-Name` headers. Servers that predate the modern revision are handled through the `initialize` handshake (`2025-11-25` and earlier) and, when required, the deprecated HTTP+SSE transport (`2024-11-05`).

When the server supports the modern revision, there is no session, no `initialize`, no `GET` stream and no `DELETE`. Each request is independent, and a broken request-scoped SSE stream is re-issued once with a new request id.

| File | Description | Dependencies |
|------|-------------|--------------|
| `mcp.py` | MCP client: protocol types, modern discovery, Streamable HTTP transport, legacy handshake and HTTP+SSE fallback | `jsonrpc`, `httpclient`, `sse` |

The module is built from five layers:

1. **Protocol types** -- tolerant dataclass models that keep unknown fields
2. **Streamable HTTP transport** -- one `POST` per client message, JSON or request-scoped SSE replies
3. **Modern discovery** -- `server/discover`, per-request `_meta`, no sessions
4. **Legacy compatibility** -- `initialize` handshake and the 2024-11-05 HTTP+SSE fallback
5. **`MCPClient`** -- lifecycle, tool discovery and tool calls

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
| `Implementation` | Client or server name, version and related metadata |
| `ClientCapabilities` / `ServerCapabilities` | Capability objects |

All types provide `from_dict()` and `to_dict()`. Unknown fields are kept in an `extra` dictionary, so newer servers do not lose data when a reply passes through the client.

### Client

| Method | Description |
|--------|-------------|
| `initialize()` | Discover a modern server or run the `initialize` handshake; idempotent |
| `discover()` | Return the `server/discover` result, or raise when the server uses the handshake |
| `list_tools()` | Follow `nextCursor` until every tool is fetched |
| `list_tools_page(cursor=None)` | Fetch one page |
| `call_tool(name, arguments)` | Call a tool and return its result unchanged |
| `close()` | Release HTTP resources; send `DELETE` only for a legacy session |

`async with MCPClient(...)` is the recommended lifecycle. The client also exposes `is_modern`, `discover_result`, `protocol_version` and `tools_changed`. `tools_changed` is set when a `notifications/tools/list_changed` notification arrives. The client never refetches tools on its own; pass `on_tools_changed` to react.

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
| `MCPResponseTooLargeError` | A body or SSE stream exceeded the size cap |

### Transport controls

`MCPClient` passes these controls to `httpclient`:

- `headers` -- caller headers such as `Authorization`
- `timeout` -- total time for one MCP operation
- `io_timeout` -- time for each HTTP read/write
- `max_response_size` -- cap on JSON bodies and SSE streams
- `max_pagination_rounds` -- limit on `tools/list` pages
- `follow_redirects`, `max_redirects`, `verify`
- `resolve_to` -- pin the TCP peer to a validated IP address
- `proxy`, `auth`

## Transport Behavior

- Every client message is one `POST` to the MCP endpoint with `Accept: application/json, text/event-stream`.
- A request may be answered by one JSON object or by a request-scoped SSE stream. The final response terminates the stream.
- A modern request carries the protocol version, client identity and capabilities in `params._meta`, and repeats the version and method in the `MCP-Protocol-Version` and `Mcp-Method` headers. `tools/call`, `prompts/get` and `resources/read` also send `Mcp-Name`; non-ASCII values use the specification's Base64 sentinel.
- Modern requests have no session id. The client sends no `GET` stream, no `DELETE` and no `Last-Event-ID`; a broken request-scoped stream is re-issued once with a new request id instead of being resumed.
- If `server/discover` answers with `UnsupportedProtocolVersionError` (`-32022`), the client retries once with the newest mutually supported version, or surfaces the error when none exists. `MissingRequiredClientCapabilityError` (`-32021`) and `HeaderMismatchError` (`-32020`) surface instead of triggering legacy fallback.
- An empty or unrecognized `400` means the server predates the modern revision. The client falls back to the `initialize` handshake, offering `2025-11-25` first.
- On the handshake path, `MCP-Session-Id` from `initialize` is sent on every later request. A `404` for a request that carried the session id starts a new session and retries the request once.
- If `initialize` receives `400`, `404` or `405` with a body that is not a recognized modern JSON-RPC error, the transport issues a `GET`, expects an `endpoint` event, and switches to the deprecated HTTP+SSE transport.
- On the handshake path, the SSE reader ignores the priming event, honors `retry`, and stops when the response for the request id arrives. A stream that closes early is resumed once with `Last-Event-ID` via `GET`.
- `close()` sends `DELETE` only for a handshake-era session and treats `405 Method Not Allowed` as success.
- The modern revision defines no client-to-server HTTP notifications. A timeout closes the request stream; `notifications/cancelled` is sent only on handshake-era transports.

## Security

- Credentials in `Authorization`, `Cookie`, API-key and similar headers never appear in `repr`, logs or exception messages. URL userinfo is removed from display and converted to basic auth.
- Response bodies echoed in HTTP errors are scrubbed of known credential values.
- A legacy `endpoint` event that points to a different origin is refused, so the client does not send credentials there.
- Use `follow_redirects=False` when an address policy must inspect the next hop, and `resolve_to` to pin the validated address.
- Response bodies and SSE streams are bounded, and pagination is bounded.

## Current Scope

This release is a client only. It covers the modern stateless protocol (`2026-07-28`) and compatibility with handshake-era servers, including the deprecated HTTP+SSE transport. stdio transport, the server side, resources, prompts, OAuth flows, server-initiated request handling and multi-round-trip `input_required` results are not included. The intended first consumer is a gateway that expands an MCP server's tools into ordinary function tools.
