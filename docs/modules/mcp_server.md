# MCP Server

Model Context Protocol server -- zero dependencies, stdlib only, Python 3.10+.

> **Replaces:** `mcp` (official SDK, server side)

## Overview

The `mcp_server` module implements the server side of the [Model Context Protocol](https://modelcontextprotocol.io/specification/2026-07-28). `MCPServer` is a transport-neutral dispatcher: it handles envelope validation, version negotiation, tools, ping and subscriptions, and you attach it to one of the bundled transports.

| File | Description | Dependencies |
|------|-------------|--------------|
| `mcp_server.py` | MCP server: protocol dispatcher, stdio, Streamable HTTP and legacy HTTP+SSE transports | `httpserver`, `jsonrpc`, `sse` |

- **Modern protocol (`2026-07-28`)** -- stateless discovery, tools and subscriptions.
- **Handshake compatibility** -- `2025-11-25` through `2024-11-05` `initialize` flows.
- **Transports** -- `StdioServer`, `StreamableHTTPServer`, and the deprecated `LegacySSEServer`.

Authentication, authorization, host policy and tool implementations stay outside the module. HTTP hosts can attach a principal to `request.state` and bind sessions with `session_owner`.

## How to Use in Your Project

Use the CLI to copy the module and its dependencies:

```bash
zerodep add mcp_server
```

Or copy the files directly:

```bash
cp mcp_server/mcp_server.py httpserver/httpserver.py jsonrpc/jsonrpc.py sse/sse.py your_project/
```

## Quick Start

```python
import asyncio

from mcp_server import MCPServer, StdioServer

TOOL = {
    "name": "add",
    "inputSchema": {
        "type": "object",
        "properties": {"a": {"type": "integer"}, "b": {"type": "integer"}},
        "required": ["a", "b"],
    },
}


async def list_tools(ctx, params):
    return {"tools": [TOOL]}


async def call_tool(ctx, name, arguments):
    return {
        "content": [{"type": "text", "text": str(arguments["a"] + arguments["b"])}],
        "isError": False,
    }


server = MCPServer(
    "example",
    version="1.0.0",
    list_tools=list_tools,
    call_tool=call_tool,
)


async def main() -> None:
    reader, writer = ...  # from a pipe or subprocess
    await StdioServer(server).serve(reader, writer)


asyncio.run(main())
```

Tools are async callables. The first argument is a `RequestContext`; `get_request_context()` returns the same context from inside nested calls. Return tool failures in the result instead of raising.

Handlers can also be registered individually:

```python
server.register_handler("tools/list", list_tools_handler)
server.register_handler("tools/call", call_tool_handler)
server.register_notification_handler("notifications/initialized", on_initialized)
```

## Transports

### stdio

```python
await StdioServer(server).serve(reader, writer)
```

`StdioServer` speaks newline-delimited JSON over an `asyncio.StreamReader`/`StreamWriter` pair.

### Streamable HTTP

```python
from httpserver import App
from mcp_server import StreamableHTTPServer

app = App()
StreamableHTTPServer(server, path="/mcp").register(app)
```

`register()` adds the `GET`, `POST` and `DELETE` routes plus startup/shutdown hooks. Pass `json_response=True` to return one JSON body instead of a request-scoped SSE stream for ordinary calls. `session_owner` maps a request to a logical owner so handshake sessions are bound to it; `validate_host` and `validate_origin` reject disallowed requests.

### Legacy HTTP+SSE (deprecated)

```python
from mcp_server import LegacySSEServer

LegacySSEServer(server).register(app)
```

This provides the `2024-11-05` HTTP+SSE transport. Prefer Streamable HTTP for new deployments.

## Subscriptions

Pass a bus with `subscribe` and `publish` methods as `subscription_bus`. `InMemorySubscriptionBus` is provided for single-process servers:

```python
from mcp_server import InMemorySubscriptionBus

bus = InMemorySubscriptionBus()
server = MCPServer("example", subscription_bus=bus)
await bus.publish({"method": "notifications/tools/list_changed"})
```

Publishers never wait for slow streams; a full subscriber queue is closed and that stream ends.

## Errors

`MCPError` carries a JSON-RPC error `code`, `message` and optional `data`. The module exposes the standard codes (`PARSE_ERROR`, `INVALID_REQUEST`, `METHOD_NOT_FOUND`, `INVALID_PARAMS`, `INTERNAL_ERROR`) plus the MCP-specific `HEADER_MISMATCH`, `MISSING_REQUIRED_CLIENT_CAPABILITY` and `UNSUPPORTED_PROTOCOL_VERSION`.
