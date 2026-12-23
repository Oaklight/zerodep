"""Correctness tests for the native zerodep MCP server."""

from __future__ import annotations

import asyncio
import http.client
import json
import os
import sys
import threading

import pytest

sys.path.insert(0, os.path.dirname(__file__))

from mcp_server import (  # noqa: E402
    CLIENT_CAPABILITIES_META_KEY,
    HANDSHAKE_PROTOCOL_VERSIONS,
    LATEST_PROTOCOL_VERSION,
    LEGACY_PROTOCOL_VERSION,
    METHOD_NOT_FOUND,
    PROTOCOL_VERSION_META_KEY,
    LegacySSEServer,
    MCPServer,
    StdioServer,
    StreamableHTTPServer,
)


def modern_meta(version=LATEST_PROTOCOL_VERSION):
    return {
        PROTOCOL_VERSION_META_KEY: version,
        CLIENT_CAPABILITIES_META_KEY: {},
    }


def make_server():
    async def list_tools(ctx, params):
        return {
            "tools": [
                {
                    "name": "add",
                    "description": "Add integers",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "a": {"type": "integer"},
                            "b": {"type": "integer"},
                        },
                        "required": ["a", "b"],
                    },
                }
            ]
        }

    async def call_tool(ctx, name, arguments):
        assert name == "add"
        return {
            "content": [{"type": "text", "text": str(arguments["a"] + arguments["b"])}],
            "structuredContent": {"value": arguments["a"] + arguments["b"]},
            "isError": False,
        }

    return MCPServer(
        "test-server", version="1.2.3", list_tools=list_tools, call_tool=call_tool
    )


@pytest.mark.asyncio
async def test_modern_discover_list_and_call():
    server = make_server()
    for method, params in (
        ("server/discover", {"_meta": modern_meta()}),
        ("tools/list", {"_meta": modern_meta()}),
        (
            "tools/call",
            {"name": "add", "arguments": {"a": 2, "b": 4}, "_meta": modern_meta()},
        ),
    ):
        response = await server.handle_message(
            {"jsonrpc": "2.0", "id": 1, "method": method, "params": params},
            protocol_version=LATEST_PROTOCOL_VERSION,
        )
        assert response["result"]
        assert "error" not in response
    await server.aclose()


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "method",
    ["ping", "resources/subscribe", "resources/unsubscribe", "logging/setLevel"],
)
async def test_modern_removed_requests_fail_before_registered_dispatch(method):
    calls = []

    async def handler(ctx, params):
        calls.append(method)
        return {"ok": True}

    server = make_server()
    server.register_handler(method, handler)
    response = await server.handle_message(
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": method,
            "params": {"_meta": modern_meta()},
        },
        protocol_version=LATEST_PROTOCOL_VERSION,
    )
    assert response["error"]["code"] == METHOD_NOT_FOUND
    assert calls == []

    handshake = await server.handle_message(
        {"jsonrpc": "2.0", "id": 2, "method": method, "params": {}},
        protocol_version=LEGACY_PROTOCOL_VERSION,
    )
    if method == "ping":
        assert handshake["result"] == {}
        assert calls == []
    else:
        assert handshake["result"] == {"ok": True}
        assert calls == [method]
    await server.aclose()


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "method",
    [
        "notifications/initialized",
        "notifications/progress",
        "notifications/roots/list_changed",
    ],
)
async def test_modern_removed_notifications_drop_but_cancelled_dispatches(method):
    calls = []

    async def handler(ctx, params):
        calls.append(ctx.method)

    server = make_server()
    server.register_notification_handler(method, handler)
    server.register_notification_handler("notifications/cancelled", handler)
    response = await server.handle_message(
        {
            "jsonrpc": "2.0",
            "method": method,
            "params": {"_meta": modern_meta()},
        },
        protocol_version=LATEST_PROTOCOL_VERSION,
    )
    assert response is None
    assert calls == []

    cancelled = await server.handle_message(
        {
            "jsonrpc": "2.0",
            "method": "notifications/cancelled",
            "params": {"requestId": 1, "_meta": modern_meta()},
        },
        protocol_version=LATEST_PROTOCOL_VERSION,
    )
    assert cancelled is None
    assert calls == ["notifications/cancelled"]
    await server.aclose()


@pytest.mark.asyncio
async def test_handshake_subscription_listen_remains_method_not_found():
    server = make_server()
    response = await server.handle_message(
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "subscriptions/listen",
            "params": {"notifications": {}},
        },
        protocol_version=LEGACY_PROTOCOL_VERSION,
    )
    assert response["error"]["code"] == METHOD_NOT_FOUND
    await server.aclose()


@pytest.mark.asyncio
async def test_resources_read_cache_defaults_explicit_values_and_handshake():
    async def read_resource(ctx, params):
        return {"contents": [], "ttlMs": 12, "cacheScope": "public"}

    server = make_server()
    server.register_handler("resources/read", read_resource)
    modern = await server.handle_message(
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "resources/read",
            "params": {"uri": "test:resource", "_meta": modern_meta()},
        },
        protocol_version=LATEST_PROTOCOL_VERSION,
    )
    assert modern["result"]["ttlMs"] == 12
    assert modern["result"]["cacheScope"] == "public"

    async def defaults(ctx, params):
        return {"contents": []}

    server.register_handler("resources/read", defaults)
    modern = await server.handle_message(
        {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "resources/read",
            "params": {"uri": "test:resource", "_meta": modern_meta()},
        },
        protocol_version=LATEST_PROTOCOL_VERSION,
    )
    assert modern["result"]["ttlMs"] == 0
    assert modern["result"]["cacheScope"] == "private"

    handshake = await server.handle_message(
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "resources/read",
            "params": {"uri": "test:resource"},
        },
        protocol_version=LEGACY_PROTOCOL_VERSION,
    )
    assert "ttlMs" not in handshake["result"]
    assert "cacheScope" not in handshake["result"]
    await server.aclose()


@pytest.mark.asyncio
async def test_modern_requires_matching_metadata():
    server = make_server()
    response = await server.handle_message(
        {"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}},
        protocol_version=LATEST_PROTOCOL_VERSION,
    )
    assert response["error"]["code"] == -32602
    await server.aclose()


@pytest.mark.asyncio
@pytest.mark.parametrize("version", HANDSHAKE_PROTOCOL_VERSIONS)
async def test_handshake_initialize_and_tools(version):
    server = make_server()
    initialized = await server.handle_message(
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": version,
                "capabilities": {},
                "clientInfo": {"name": "test", "version": "1"},
            },
        },
        protocol_version=version,
    )
    assert initialized["result"]["protocolVersion"] == version
    assert initialized["result"]["serverInfo"] == {
        "name": "test-server",
        "version": "1.2.3",
    }
    assert (
        await server.handle_message(
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            protocol_version=version,
        )
        is None
    )
    listed = await server.handle_message(
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
        protocol_version=version,
    )
    assert listed["result"]["tools"][0]["name"] == "add"
    await server.aclose()


@pytest.mark.asyncio
async def test_stdio_initialize_list_and_call():
    server = make_server()
    transport = StdioServer(server)
    reader = asyncio.StreamReader()
    writer = _MemoryWriter()
    messages = [
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2025-11-25",
                "capabilities": {},
                "clientInfo": {"name": "stdio", "version": "1"},
            },
        },
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {"name": "add", "arguments": {"a": 5, "b": 6}},
        },
    ]
    for message in messages:
        reader.feed_data(json.dumps(message).encode() + b"\n")
    reader.feed_eof()
    await transport.serve(reader, writer)
    responses = [json.loads(line) for line in writer.data.splitlines()]
    assert [item["id"] for item in responses] == [1, 2, 3]
    assert responses[-1]["result"]["structuredContent"] == {"value": 11}


class _MemoryWriter:
    def __init__(self):
        self.data = b""
        self.closed = False

    def write(self, data):
        self.data += data

    async def drain(self):
        return None

    def close(self):
        self.closed = True

    async def wait_closed(self):
        return None


class RunningApp:
    """Run an App on a real socket without main-thread signal handlers."""

    def __init__(self, transport):
        from httpserver import App

        self.app = App()
        transport.register(self.app)
        self.thread = None
        self.loop = None
        self.server = None
        self.port = None
        self.error = None
        self.stopped = None

    def __enter__(self):
        ready = threading.Event()

        def target():
            async def main():
                try:
                    self.loop = asyncio.get_running_loop()
                    self.stopped = asyncio.Event()
                    await self.app._run_startup_hooks()
                    self.server = await asyncio.start_server(
                        self.app._handle_connection, "127.0.0.1", 0
                    )
                    self.app._server = self.server
                    self.app.host, self.app.port = self.server.sockets[0].getsockname()
                    self.port = self.app.port
                    ready.set()
                    async with self.server:
                        await self.stopped.wait()
                except asyncio.CancelledError:
                    pass
                except Exception as exc:
                    self.error = exc
                    ready.set()
                finally:
                    await self.app._run_shutdown_hooks()

            asyncio.run(main())

        self.thread = threading.Thread(target=target, daemon=True)
        self.thread.start()
        ready.wait(timeout=3)
        if self.error is not None:
            raise self.error
        assert self.port is not None
        return self

    def __exit__(self, *args):
        if self.loop is not None and self.stopped is not None:
            self.loop.call_soon_threadsafe(self.stopped.set)
        self.thread.join(timeout=3)
        if self.error is not None:
            raise self.error

    def request(self, method, path, body=None, headers=None):
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=3)
        payload = None if body is None else json.dumps(body).encode()
        request_headers = dict(headers or {})
        if payload is not None:
            request_headers["Content-Type"] = "application/json"
        connection.request(method, path, body=payload, headers=request_headers)
        response = connection.getresponse()
        data = response.read()
        result = response.status, dict(response.getheaders()), data
        connection.close()
        return result


def modern_headers(method=None, name=None):
    headers = {
        "Accept": "application/json, text/event-stream",
        "MCP-Protocol-Version": LATEST_PROTOCOL_VERSION,
    }
    if method is not None:
        headers["Mcp-Method"] = method
    if name is not None:
        headers["Mcp-Name"] = name
    return headers


def test_modern_http_discover_list_and_call():
    transport = StreamableHTTPServer(make_server(), json_response=True)
    with RunningApp(transport) as running:
        for method, params in (
            ("server/discover", {"_meta": modern_meta()}),
            ("tools/list", {"_meta": modern_meta()}),
            (
                "tools/call",
                {"name": "add", "arguments": {"a": 7, "b": 8}, "_meta": modern_meta()},
            ),
        ):
            status, headers, data = running.request(
                "POST",
                "/mcp",
                {"jsonrpc": "2.0", "id": 1, "method": method, "params": params},
                modern_headers(
                    method=method,
                    name="add" if method == "tools/call" else None,
                ),
            )
            assert status == 200, data
            assert json.loads(data)["result"]


def test_modern_http_rejects_bad_accept_and_notification():
    transport = StreamableHTTPServer(make_server(), json_response=True)
    with RunningApp(transport) as running:
        status, _, _ = running.request(
            "POST",
            "/mcp",
            {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "tools/list",
                "params": {"_meta": modern_meta()},
            },
            {
                "Accept": "text/plain",
                "MCP-Protocol-Version": LATEST_PROTOCOL_VERSION,
                "Mcp-Method": "tools/list",
            },
        )
        assert status == 406
        status, _, data = running.request(
            "POST",
            "/mcp",
            {
                "jsonrpc": "2.0",
                "method": "notifications/initialized",
                "params": {"_meta": modern_meta()},
            },
            modern_headers("notifications/initialized"),
        )
        assert status == 202
        assert data == b""


def handshake_headers(version="2025-11-25", session=None):
    headers = {
        "Accept": "application/json, text/event-stream",
        "MCP-Protocol-Version": version,
    }
    if session:
        headers["Mcp-Session-Id"] = session
    return headers


def test_streamable_http_handshake_session_flow():
    transport = StreamableHTTPServer(make_server(), json_response=True)
    with RunningApp(transport) as running:
        status, headers, data = running.request(
            "POST",
            "/mcp",
            {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {
                    "protocolVersion": "2025-11-25",
                    "capabilities": {},
                    "clientInfo": {"name": "http", "version": "1"},
                },
            },
            handshake_headers(),
        )
        assert status == 200, data
        session = headers.get("mcp-session-id") or headers.get("Mcp-Session-Id")
        assert session
        status, _, data = running.request(
            "POST",
            "/mcp",
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            handshake_headers(session=session),
        )
        assert status == 202, data
        status, _, data = running.request(
            "POST",
            "/mcp",
            {
                "jsonrpc": "2.0",
                "id": 2,
                "method": "tools/call",
                "params": {"name": "add", "arguments": {"a": 10, "b": 2}},
            },
            handshake_headers(session=session),
        )
        assert status == 200, data
        assert json.loads(data)["result"]["structuredContent"] == {"value": 12}
        status, _, _ = running.request(
            "DELETE", "/mcp", headers=handshake_headers(session=session)
        )
        assert status == 200
        status, _, _ = running.request(
            "POST",
            "/mcp",
            {"jsonrpc": "2.0", "id": 3, "method": "tools/list", "params": {}},
            handshake_headers(session=session),
        )
        assert status == 404


def read_sse(response):
    """Read one complete SSE event using HTTPResponse's chunk decoder."""
    data = bytearray()
    while b"\n\n" not in data and b"\r\n\r\n" not in data:
        chunk = response.read1(1)
        if not chunk:
            raise EOFError("SSE stream ended before an event")
        data.extend(chunk)
    raw = bytes(data).replace(b"\r\n", b"\n")
    event = "message"
    payload = []
    for line in raw.decode().split("\n"):
        if line.startswith("event:"):
            event = line.split(":", 1)[1].strip()
        elif line.startswith("data:"):
            payload.append(line.split(":", 1)[1].lstrip())
    return event, "\n".join(payload)


def test_legacy_sse_initialize_list_call_and_async_shutdown():
    async def scenario():
        transport = LegacySSEServer(make_server())
        with RunningApp(transport) as running:
            connection = http.client.HTTPConnection(
                "127.0.0.1", running.port, timeout=3
            )
            connection.request("GET", "/sse", headers={"Accept": "text/event-stream"})
            response = connection.getresponse()
            assert response.status == 200
            event, endpoint = await asyncio.to_thread(read_sse, response)
            assert event == "endpoint"
            assert endpoint.startswith("/sse/messages/?session_id=")

            async def post(message):
                return await asyncio.to_thread(
                    running.request,
                    "POST",
                    endpoint,
                    message,
                    {"Accept": "application/json"},
                )

            status, _, data = await post(
                {
                    "jsonrpc": "2.0",
                    "id": 1,
                    "method": "initialize",
                    "params": {
                        "protocolVersion": LEGACY_PROTOCOL_VERSION,
                        "capabilities": {},
                        "clientInfo": {"name": "sse", "version": "1"},
                    },
                }
            )
            assert status == 202, data
            event, payload = await asyncio.to_thread(read_sse, response)
            assert (
                json.loads(payload)["result"]["protocolVersion"]
                == LEGACY_PROTOCOL_VERSION
            )
            status, _, _ = await post(
                {"jsonrpc": "2.0", "method": "notifications/initialized"}
            )
            assert status == 202
            status, _, _ = await post(
                {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}
            )
            assert status == 202
            event, payload = await asyncio.to_thread(read_sse, response)
            assert json.loads(payload)["result"]["tools"][0]["name"] == "add"
            status, _, _ = await post(
                {
                    "jsonrpc": "2.0",
                    "id": 3,
                    "method": "tools/call",
                    "params": {"name": "add", "arguments": {"a": 3, "b": 9}},
                }
            )
            assert status == 202
            event, payload = await asyncio.to_thread(read_sse, response)
            assert json.loads(payload)["result"]["structuredContent"] == {"value": 12}
            await transport.shutdown()
            await transport.shutdown()
            assert await asyncio.to_thread(response.read) == b""
            connection.close()

    asyncio.run(scenario())
