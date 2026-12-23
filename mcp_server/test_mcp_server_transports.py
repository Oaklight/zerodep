"""Real-socket and stdio transport tests for the native MCP server."""

from __future__ import annotations

import asyncio
import gc
import http.client
import json
import os
import select
import socket
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pytest

_HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(_HERE))

from test_mcp_server_correctness import RunningApp, read_sse  # noqa: E402

from mcp_server import (  # noqa: E402
    CLIENT_CAPABILITIES_META_KEY,
    HANDSHAKE_PROTOCOL_VERSIONS,
    HEADER_MISMATCH,
    INTERNAL_ERROR,
    INVALID_PARAMS,
    INVALID_REQUEST,
    LATEST_PROTOCOL_VERSION,
    LEGACY_PROTOCOL_VERSION,
    METHOD_NOT_FOUND,
    PARSE_ERROR,
    PROTOCOL_VERSION_META_KEY,
    SUBSCRIPTION_ID_META_KEY,
    UNSUPPORTED_PROTOCOL_VERSION,
    InMemorySubscriptionBus,
    LegacySSEServer,
    MCPServer,
    StdioServer,
    StreamableHTTPServer,
    _accept_quality,
    _accepts,
    get_request_context,
)

TOOL = {
    "name": "add",
    "inputSchema": {
        "type": "object",
        "properties": {
            "a": {"type": "integer", "x-mcp-header": "A"},
            "b": {"type": "integer"},
        },
        "required": ["a", "b"],
    },
}


def meta(version=LATEST_PROTOCOL_VERSION):
    return {PROTOCOL_VERSION_META_KEY: version, CLIENT_CAPABILITIES_META_KEY: {}}


def rpc(method, params=None, request_id=1):
    message = {"jsonrpc": "2.0", "id": request_id, "method": method}
    if params is not None:
        message["params"] = params
    return message


def make_server(**kwargs):
    async def list_tools(ctx, params):
        assert get_request_context() is ctx
        return {"tools": [TOOL]}

    async def call_tool(ctx, name, arguments):
        value = arguments["a"] + arguments["b"]
        return {
            "content": [{"type": "text", "text": str(value)}],
            "structuredContent": {"value": value, "principal": ctx.principal},
            "isError": False,
        }

    return MCPServer(
        "transport-test",
        version="1",
        list_tools=list_tools,
        call_tool=call_tool,
        get_tool_input_schema=lambda name: TOOL["inputSchema"],
        **kwargs,
    )


def modern_headers(method, params=None, **extra):
    headers = {
        "Accept": "application/json, text/event-stream",
        "MCP-Protocol-Version": LATEST_PROTOCOL_VERSION,
        "Mcp-Method": method,
    }
    if method == "tools/call" and params:
        headers["Mcp-Name"] = params["name"]
    headers.update(extra)
    return headers


def handshake_headers(session=None, version="2025-11-25", owner=None):
    headers = {
        "Accept": "application/json, text/event-stream",
        "MCP-Protocol-Version": version,
    }
    if session:
        headers["Mcp-Session-Id"] = session
    if owner:
        headers["X-Owner"] = owner
    return headers


def initialize(running, owner=None):
    status, headers, data = running.request(
        "POST",
        "/mcp",
        rpc("initialize", {"protocolVersion": "2025-11-25"}),
        handshake_headers(owner=owner),
    )
    assert status == 200, data
    session = headers.get("mcp-session-id") or headers.get("Mcp-Session-Id")
    assert session
    status, _, data = running.request(
        "POST",
        "/mcp",
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        handshake_headers(session, owner=owner),
    )
    assert status == 202, data
    return session


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "params,code",
    [
        ({}, INVALID_PARAMS),
        ({"_meta": {}}, INVALID_PARAMS),
        ({"_meta": meta("1900-01-01")}, UNSUPPORTED_PROTOCOL_VERSION),
    ],
)
async def test_modern_metadata_errors(params, code):
    server = make_server()
    response = await server.handle_message(
        rpc("tools/list", params), protocol_version=LATEST_PROTOCOL_VERSION
    )
    assert response["error"]["code"] == code
    await server.aclose()


@pytest.mark.asyncio
async def test_header_and_tool_parameter_validation():
    server = make_server()
    params = {"name": "add", "arguments": {"a": 2, "b": 4}, "_meta": meta()}
    headers = {
        "mcp-protocol-version": LATEST_PROTOCOL_VERSION,
        "mcp-method": "tools/list",
        "mcp-name": "add",
        "mcp-param-a": "2",
    }
    response = await server.handle_message(
        rpc("tools/call", params),
        protocol_version=LATEST_PROTOCOL_VERSION,
        headers=headers,
        validate_headers=True,
    )
    assert response["error"]["code"] == HEADER_MISMATCH
    headers["mcp-method"] = "tools/call"
    headers["mcp-param-a"] = "3"
    response = await server.handle_message(
        rpc("tools/call", params),
        protocol_version=LATEST_PROTOCOL_VERSION,
        headers=headers,
        validate_headers=True,
    )
    assert response["error"]["code"] == HEADER_MISMATCH
    headers["mcp-param-a"] = "2"
    response = await server.handle_message(
        rpc("tools/call", params),
        protocol_version=LATEST_PROTOCOL_VERSION,
        headers=headers,
        validate_headers=True,
    )
    assert response["result"]["structuredContent"]["value"] == 6
    await server.aclose()


@pytest.mark.asyncio
@pytest.mark.parametrize("version", HANDSHAKE_PROTOCOL_VERSIONS)
async def test_all_handshake_versions(version):
    server = make_server()
    response = await server.handle_message(
        rpc("initialize", {"protocolVersion": version}), protocol_version=version
    )
    assert response["result"]["protocolVersion"] == version
    response = await server.handle_message(rpc("ping", {}, 2), protocol_version=version)
    assert response["result"] == {}
    await server.aclose()


@pytest.mark.asyncio
async def test_initialize_fallback_and_jsonrpc_errors():
    server = make_server()
    response = await server.handle_message(
        rpc("initialize", {"protocolVersion": "1900-01-01"}),
        protocol_version=HANDSHAKE_PROTOCOL_VERSIONS[0],
    )
    assert response["result"]["protocolVersion"] == HANDSHAKE_PROTOCOL_VERSIONS[0]
    for message, code in (
        ([], INVALID_REQUEST),
        ({"jsonrpc": "1.0", "id": 1, "method": "ping"}, INVALID_REQUEST),
        ({"jsonrpc": "2.0", "id": True, "method": "ping"}, INVALID_REQUEST),
        (rpc("missing"), METHOD_NOT_FOUND),
        (rpc("tools/call", {"name": "add", "arguments": []}), INVALID_PARAMS),
    ):
        response = await server.handle_message(
            message, protocol_version=HANDSHAKE_PROTOCOL_VERSIONS[0]
        )
        assert response["error"]["code"] == code
    await server.aclose()


@pytest.mark.asyncio
async def test_arbitrary_mapping_and_dataclass_results():
    @dataclass
    class Result:
        content: list[dict[str, Any]]
        isError: bool = False

    async def custom(ctx, params):
        return Result([{"type": "text", "text": "ok"}])

    server = MCPServer("custom")
    server.register_handler("custom/method", custom)
    response = await server.handle_message(
        rpc("custom/method"), protocol_version=HANDSHAKE_PROTOCOL_VERSIONS[0]
    )
    assert response["result"] == {
        "content": [{"type": "text", "text": "ok"}],
        "isError": False,
    }
    await server.aclose()


def test_modern_http_sse_and_json_error_mapping():
    transport = StreamableHTTPServer(make_server())
    with RunningApp(transport) as running:
        method = "tools/list"
        params = {"_meta": meta()}
        status, headers, data = running.request(
            "POST", "/mcp", rpc(method, params), modern_headers(method, params)
        )
        assert status == 200
        assert headers["Content-Type"].startswith("text/event-stream")
        assert b'"tools"' in data
        status, headers, data = running.request(
            "POST", "/mcp", rpc(method, {}), modern_headers(method, {})
        )
        assert status == 400
        assert headers["Content-Type"].startswith("application/json")
        assert json.loads(data)["error"]["code"] == INVALID_PARAMS


def test_modern_http_malformed_messages_and_notification_ack():
    called = []

    async def notification(ctx, params):
        called.append(ctx.method)

    server = make_server()
    server.register_notification_handler("notifications/custom", notification)
    transport = StreamableHTTPServer(server, json_response=True)
    with RunningApp(transport) as running:
        method = "tools/list"
        params = {"_meta": meta()}
        connection = http.client.HTTPConnection("127.0.0.1", running.port, timeout=3)
        connection.request(
            "POST",
            "/mcp",
            body=b"{",
            headers=modern_headers(method, params)
            | {"Content-Type": "application/json"},
        )
        response = connection.getresponse()
        data = response.read()
        assert response.status == 400
        assert json.loads(data)["error"]["code"] == PARSE_ERROR
        connection.close()
        status, _, data = running.request(
            "POST",
            "/mcp",
            {
                "jsonrpc": "2.0",
                "method": "notifications/custom",
                "params": {"_meta": meta()},
            },
            modern_headers("notifications/custom"),
        )
        assert status == 202
        assert data == b""
        assert called == []
        status, _, _ = running.request(
            "GET", "/mcp", headers=modern_headers(method, params)
        )
        assert status == 405


def test_session_owner_initialized_expiry_and_delete():
    transport = StreamableHTTPServer(
        make_server(),
        json_response=True,
        session_idle_timeout=0.08,
        session_owner=lambda request: request.headers.get("x-owner"),
    )
    with RunningApp(transport) as running:
        status, headers, _ = running.request(
            "POST",
            "/mcp",
            rpc("initialize", {"protocolVersion": "2025-11-25"}),
            handshake_headers(owner="alice"),
        )
        session = headers.get("mcp-session-id") or headers.get("Mcp-Session-Id")
        status, _, _ = running.request(
            "POST",
            "/mcp",
            rpc("tools/list", {}, 2),
            handshake_headers(session, owner="alice"),
        )
        assert status == 400
        status, _, _ = running.request(
            "POST",
            "/mcp",
            rpc("tools/list", {}, 2),
            handshake_headers(session, owner="bob"),
        )
        assert status == 404
        status, _, _ = running.request(
            "POST",
            "/mcp",
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            handshake_headers(session, owner="alice"),
        )
        assert status == 202
        time.sleep(0.1)
        status, _, _ = running.request(
            "POST",
            "/mcp",
            rpc("tools/list", {}, 2),
            handshake_headers(session, owner="alice"),
        )
        assert status == 404
        session = initialize(running, owner="alice")
        status, _, _ = running.request(
            "DELETE", "/mcp", headers=handshake_headers(session, owner="alice")
        )
        assert status == 200
        status, _, _ = running.request(
            "DELETE", "/mcp", headers=handshake_headers(session, owner="alice")
        )
        assert status == 404


def test_streamable_preinitialize_notifications_are_not_dispatched():
    called = []

    async def notification(ctx, params):
        called.append(ctx.method)

    server = make_server()
    server.register_notification_handler("notifications/custom", notification)
    transport = StreamableHTTPServer(server, json_response=True)
    with RunningApp(transport) as running:
        status, headers, _ = running.request(
            "POST",
            "/mcp",
            rpc("initialize", {"protocolVersion": "2025-11-25"}),
            handshake_headers(),
        )
        session = headers.get("mcp-session-id") or headers.get("Mcp-Session-Id")
        status, _, _ = running.request(
            "POST",
            "/mcp",
            {"jsonrpc": "2.0", "method": "notifications/custom"},
            handshake_headers(session),
        )
        assert status == 202
        assert called == []


def test_session_limit_and_security_hooks():
    transport = StreamableHTTPServer(
        make_server(),
        json_response=True,
        max_sessions=1,
        validate_host=lambda request: request.headers.get("host", "").startswith(
            "127.0.0.1"
        ),
        validate_origin=lambda request: (
            request.headers.get("origin") == "https://allowed"
        ),
    )
    with RunningApp(transport) as running:
        initialize(running)
        status, _, data = running.request(
            "POST",
            "/mcp",
            rpc("initialize", {"protocolVersion": "2025-11-25"}, 9),
            handshake_headers(),
        )
        assert status == 200
        assert json.loads(data)["error"]["code"] == -32603
        status, _, _ = running.request(
            "POST",
            "/mcp",
            rpc("initialize", {"protocolVersion": "2025-11-25"}, 10),
            handshake_headers() | {"Origin": "https://denied"},
        )
        assert status == 403


def test_legacy_disconnect_cleans_session():
    transport = LegacySSEServer(make_server())
    with RunningApp(transport) as running:
        sock = socket.create_connection(("127.0.0.1", running.port), timeout=3)
        sock.sendall(
            b"GET /sse HTTP/1.1\r\nHost: 127.0.0.1\r\nAccept: text/event-stream\r\n\r\n"
        )
        data = b""
        while b"event: endpoint" not in data:
            data += sock.recv(4096)
        assert len(transport._sessions) == 1
        sock.shutdown(socket.SHUT_RDWR)
        sock.close()
        deadline = time.monotonic() + 3
        while transport._sessions and time.monotonic() < deadline:
            time.sleep(0.05)
        assert not transport._sessions


def test_real_stdio_subprocess_and_notify_session():
    driver = """
import asyncio, os, sys
sys.path.insert(0, sys.argv[1])
from mcp_server import MCPServer, StdioServer

def make_handler(server):
    async def call_tool(ctx, name, arguments):
        delivered = await server.notify_session(
            ctx.session_id,
            {"jsonrpc": "2.0", "method": "notifications/custom"},
            owner=ctx.principal,
        )
        assert delivered
        return {"content": [{"type": "text", "text": "done"}], "isError": False}
    return call_tool

async def main():
    loop = asyncio.get_running_loop()
    reader = asyncio.StreamReader()
    protocol = asyncio.StreamReaderProtocol(reader)
    await loop.connect_read_pipe(
        lambda: protocol, os.fdopen(os.dup(0), "rb", buffering=0)
    )
    write_transport, write_protocol = await loop.connect_write_pipe(
        asyncio.streams.FlowControlMixin, os.fdopen(os.dup(1), "wb", buffering=0)
    )
    writer = asyncio.StreamWriter(write_transport, write_protocol, None, loop)
    server = MCPServer("subprocess", version="1")
    server.call_tool = make_handler(server)
    await StdioServer(server).serve(reader, writer)
asyncio.run(main())
"""
    process = subprocess.Popen(
        [sys.executable, "-I", "-c", driver, str(_HERE)],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        bufsize=0,
    )
    assert process.stdin and process.stdout and process.stderr
    messages = initialized_messages() + [
        rpc("tools/call", {"name": "echo", "arguments": {}}, 2)
    ]
    for message in messages:
        process.stdin.write(json.dumps(message).encode() + b"\n")
    process.stdin.flush()
    responses = []
    errors = bytearray()
    output = bytearray()
    deadline = time.monotonic() + 10
    while time.monotonic() < deadline and len(responses) < 3:
        ready, _, _ = select.select([process.stdout, process.stderr], [], [], 0.1)
        for stream in ready:
            chunk = os.read(stream.fileno(), 65536)
            if stream is process.stderr:
                errors.extend(chunk)
            else:
                output.extend(chunk)
        while b"\n" in output:
            line, _, remainder = output.partition(b"\n")
            output = bytearray(remainder)
            responses.append(json.loads(line))
    assert [m["id"] for m in responses if "id" in m] == [1, 2], (
        responses,
        bytes(errors).decode(),
        process.poll(),
    )
    assert any(m.get("method") == "notifications/custom" for m in responses)
    process.stdin.close()
    assert process.wait(timeout=10) == 0, bytes(errors).decode()
    assert process.stdout.read() == b""


@pytest.mark.asyncio
async def test_modern_stdio_subscription_events_cancellation_and_reuse():
    bus = InMemorySubscriptionBus()
    server = make_server(subscription_bus=bus)
    reader = asyncio.StreamReader()
    writer = MemoryWriter()
    task = asyncio.create_task(StdioServer(server, modern=True).serve(reader, writer))
    discover = rpc("server/discover", {"_meta": meta()}, 1)
    reader.feed_data(json.dumps(discover).encode() + b"\n")
    await wait_until(lambda: any(m.get("id") == 1 for m in writer.messages()))
    listen_id = "listen-1"
    listen = rpc(
        "subscriptions/listen",
        {"notifications": {"toolsListChanged": True}, "_meta": meta()},
        listen_id,
    )
    reader.feed_data(json.dumps(listen).encode() + b"\n")
    await wait_until(
        lambda: any(
            m.get("method") == "notifications/subscriptions/acknowledged"
            for m in writer.messages()
        )
    )
    await bus.publish({"jsonrpc": "2.0", "method": "notifications/tools/list_changed"})
    await wait_until(
        lambda: any(
            m.get("method") == "notifications/tools/list_changed"
            for m in writer.messages()
        )
    )
    cancel = {
        "jsonrpc": "2.0",
        "method": "notifications/cancelled",
        "params": {"requestId": listen_id, "_meta": meta()},
    }
    reader.feed_data(json.dumps(cancel).encode() + b"\n")
    await wait_until(lambda: not server._subscriptions and not bus._listeners)
    listed = rpc("tools/list", {"_meta": meta()}, 2)
    reader.feed_data(json.dumps(listed).encode() + b"\n")
    await wait_until(lambda: any(m.get("id") == 2 for m in writer.messages()))
    reader.feed_eof()
    await asyncio.wait_for(task, 2)
    assert not any(m.get("id") == listen_id for m in writer.messages())
    assert any(m.get("id") == 2 and "result" in m for m in writer.messages())


@pytest.mark.asyncio
async def test_modern_stdio_subscription_graceful_close_drains_and_finishes():
    bus = InMemorySubscriptionBus()
    server = make_server(subscription_bus=bus, queue_size=1)
    reader = asyncio.StreamReader()
    writer = MemoryWriter()
    task = asyncio.create_task(StdioServer(server, modern=True).serve(reader, writer))
    listen_id = "listen-graceful"
    listen = rpc(
        "subscriptions/listen",
        {"notifications": {"toolsListChanged": True}, "_meta": meta()},
        listen_id,
    )
    reader.feed_data(json.dumps(listen).encode() + b"\n")
    await wait_until(
        lambda: any(
            m.get("method") == "notifications/subscriptions/acknowledged"
            for m in writer.messages()
        )
    )
    assert len(server._subscriptions) == 1
    event = {"jsonrpc": "2.0", "method": "notifications/tools/list_changed"}
    for listener in list(bus._listeners.values()):
        listener(event)
    await server.aclose()
    await wait_until(lambda: any(m.get("id") == listen_id for m in writer.messages()))
    reader.feed_eof()
    await asyncio.wait_for(task, 2)
    messages = writer.messages()
    assert any(m.get("method") == "notifications/tools/list_changed" for m in messages)
    final = next(m for m in messages if m.get("id") == listen_id)
    assert final["result"]["resultType"] == "complete"
    assert final["result"]["_meta"][SUBSCRIPTION_ID_META_KEY] == listen_id
    assert not server._subscriptions and not bus._listeners


@pytest.mark.asyncio
async def test_modern_stdio_subscription_overflow_and_eof_cleanup():
    bus = InMemorySubscriptionBus()
    server = make_server(subscription_bus=bus, queue_size=1)
    reader = asyncio.StreamReader()
    writer = MemoryWriter()
    transport = StdioServer(server, modern=True, eof_grace=0, cleanup_timeout=0.05)
    task = asyncio.create_task(transport.serve(reader, writer))
    listen_id = "listen-overflow"
    listen = rpc(
        "subscriptions/listen",
        {"notifications": {"toolsListChanged": True}, "_meta": meta()},
        listen_id,
    )
    reader.feed_data(json.dumps(listen).encode() + b"\n")
    await wait_until(
        lambda: any(
            m.get("method") == "notifications/subscriptions/acknowledged"
            for m in writer.messages()
        )
    )
    event = {"jsonrpc": "2.0", "method": "notifications/tools/list_changed"}
    for listener in list(bus._listeners.values()):
        listener(event)
        listener(event)
    await wait_until(lambda: not server._subscriptions and not bus._listeners)
    listed = rpc("tools/list", {"_meta": meta()}, 2)
    reader.feed_data(json.dumps(listed).encode() + b"\n")
    await wait_until(lambda: any(m.get("id") == 2 for m in writer.messages()))
    cancelled = next(
        m
        for m in writer.messages()
        if m.get("method") == "notifications/cancelled"
        and m.get("params", {}).get("requestId") == listen_id
    )
    assert "overflow" in cancelled["params"]["reason"].lower()
    overflow_response = next(m for m in writer.messages() if m.get("id") == listen_id)
    assert overflow_response["error"]["code"] == INTERNAL_ERROR
    assert "result" not in overflow_response

    second_id = "listen-eof"
    second = rpc(
        "subscriptions/listen",
        {"notifications": {"toolsListChanged": True}, "_meta": meta()},
        second_id,
    )
    reader.feed_data(json.dumps(second).encode() + b"\n")
    await wait_until(lambda: len(server._subscriptions) == 1)
    reader.feed_eof()
    await asyncio.wait_for(task, 2)
    assert not server._subscriptions and not bus._listeners
    assert not any(m.get("id") == second_id for m in writer.messages())


@pytest.mark.asyncio
async def test_subscription_ack_filter_and_idempotent_shutdown():
    bus = InMemorySubscriptionBus()
    server = make_server(subscription_bus=bus, queue_size=2)
    transport = StreamableHTTPServer(server)
    with RunningApp(transport) as running:
        method = "subscriptions/listen"
        params = {"notifications": {"toolsListChanged": True}, "_meta": meta()}
        connection = http.client.HTTPConnection("127.0.0.1", running.port, timeout=3)
        connection.request(
            "POST",
            "/mcp",
            body=json.dumps(rpc(method, params, 41)).encode(),
            headers=modern_headers(method, params)
            | {"Content-Type": "application/json"},
        )
        response = connection.getresponse()
        assert response.status == 200
        event, payload = await asyncio.to_thread(read_sse, response)
        acknowledgment = json.loads(payload)
        assert acknowledgment["method"] == "notifications/subscriptions/acknowledged"
        assert acknowledgment["params"]["_meta"][SUBSCRIPTION_ID_META_KEY] == 41
        await bus.publish(
            {"jsonrpc": "2.0", "method": "notifications/tools/list_changed"}
        )
        event, payload = await asyncio.to_thread(read_sse, response)
        notification = json.loads(payload)
        assert notification["method"] == "notifications/tools/list_changed"
        assert notification["params"]["_meta"][SUBSCRIPTION_ID_META_KEY] == 41
        await transport.shutdown()
        await transport.shutdown()
        event, payload = await asyncio.to_thread(read_sse, response)
        assert json.loads(payload)["id"] == 41
        assert await asyncio.to_thread(response.read) == b""
        connection.close()


@pytest.mark.asyncio
async def test_stdio_rejects_calls_before_initialized_notification():
    from mcp_server import StdioServer

    server = make_server()
    reader = asyncio.StreamReader()

    class Writer:
        def __init__(self):
            self.data = b""

        def write(self, data):
            self.data += data

        async def drain(self):
            await asyncio.sleep(0)

        def close(self):
            pass

        async def wait_closed(self):
            pass

    writer = Writer()
    reader.feed_data(
        json.dumps(rpc("tools/list", {}, 1)).encode()
        + b"\n"
        + json.dumps(rpc("initialize", {"protocolVersion": "2025-11-25"}, 2)).encode()
        + b"\n"
        + json.dumps(rpc("tools/list", {}, 3)).encode()
        + b"\n"
        + b'{"jsonrpc":"2.0","method":"notifications/initialized"}\n'
        + json.dumps(rpc("tools/list", {}, 4)).encode()
        + b"\n"
    )
    reader.feed_eof()
    await StdioServer(server).serve(reader, writer)
    responses = [json.loads(line) for line in writer.data.splitlines()]
    assert responses[0]["error"]["code"] == INVALID_REQUEST
    assert responses[1]["id"] == 2
    assert responses[2]["error"]["code"] == INVALID_REQUEST
    assert responses[3]["id"] == 4
    assert "result" in responses[3]


@pytest.mark.asyncio
async def test_bounded_subscription_queue_closes_slow_stream():
    from mcp_server import MCPError, _offer

    bus = InMemorySubscriptionBus()
    server = make_server(subscription_bus=bus, queue_size=1, max_subscriptions=1)
    queue, honored = server._open_subscription(7, {"toolsListChanged": True})
    assert honored == {"toolsListChanged": True}
    assert queue.maxsize == 1
    with pytest.raises(MCPError, match="Subscription limit reached"):
        server._open_subscription(8, {})
    acknowledgment = queue.get_nowait()
    assert acknowledgment["method"] == "notifications/subscriptions/acknowledged"
    assert _offer(queue, {"sequence": 1})
    assert not _offer(queue, {"sequence": 2})
    assert queue._mcp_closed
    await server.aclose()
    await server.aclose()


@pytest.mark.asyncio
async def test_modern_stdio_discover_list_call():
    from mcp_server import StdioServer

    server = make_server()
    reader = asyncio.StreamReader()

    class Writer:
        def __init__(self):
            self.data = b""

        def write(self, data):
            self.data += data

        async def drain(self):
            await asyncio.sleep(0)

        def close(self):
            pass

        async def wait_closed(self):
            pass

    writer = Writer()
    messages = [
        rpc("server/discover", {"_meta": meta()}),
        rpc("tools/list", {"_meta": meta()}, 2),
        rpc(
            "tools/call",
            {"name": "add", "arguments": {"a": 8, "b": 9}, "_meta": meta()},
            3,
        ),
    ]
    for message in messages:
        reader.feed_data(json.dumps(message).encode() + b"\n")
    reader.feed_eof()
    await StdioServer(server, modern=True).serve(reader, writer)
    responses = [json.loads(line) for line in writer.data.splitlines()]
    assert responses[0]["result"]["supportedVersions"]
    assert responses[1]["result"]["tools"][0]["name"] == "add"
    assert responses[2]["result"]["structuredContent"]["value"] == 17
    assert all(item["result"]["resultType"] == "complete" for item in responses)


def test_modern_standing_get_disconnect_cleans_listeners():
    transport = StreamableHTTPServer(make_server(), json_response=True)
    with RunningApp(transport) as running:
        session = initialize(running)
        sock = socket.create_connection(("127.0.0.1", running.port), timeout=3)
        sock.sendall(
            b"GET /mcp HTTP/1.1\r\nHost: 127.0.0.1\r\n"
            b"Accept: text/event-stream\r\n"
            + (
                f"MCP-Protocol-Version: 2025-11-25\r\nMCP-Session-Id: {session}\r\n\r\n"
            ).encode()
        )
        data = b""
        while b"\r\n\r\n" not in data:
            data += sock.recv(4096)
        assert b"200" in data.split(b"\r\n", 1)[0]
        assert transport._http_sessions[session].listeners == 1
        sock.shutdown(socket.SHUT_RDWR)
        sock.close()
        deadline = time.monotonic() + 3
        while (
            transport._http_sessions[session].listeners and time.monotonic() < deadline
        ):
            time.sleep(0.05)
        assert transport._http_sessions[session].listeners == 0


@pytest.mark.asyncio
async def test_http_standing_get_notification_and_owner_check():
    transport = StreamableHTTPServer(
        make_server(),
        json_response=True,
        session_owner=lambda request: request.headers.get("x-owner"),
    )
    with RunningApp(transport) as running:
        session = initialize(running, owner="alice")
        sock = socket.create_connection(("127.0.0.1", running.port), timeout=3)
        sock.sendall(
            b"GET /mcp HTTP/1.1\r\nHost: 127.0.0.1\r\n"
            b"Accept: text/event-stream\r\nX-Owner: alice\r\n"
            + (
                f"MCP-Protocol-Version: 2025-11-25\r\nMCP-Session-Id: {session}\r\n\r\n"
            ).encode()
        )
        data = b""
        while b"\r\n\r\n" not in data:
            data += sock.recv(4096)
        assert not await transport.notify_session(
            session,
            {"jsonrpc": "2.0", "method": "notifications/tools/list_changed"},
            owner="bob",
        )
        assert await transport.notify_session(
            session,
            {"jsonrpc": "2.0", "method": "notifications/tools/list_changed"},
            owner="alice",
        )
        while b"notifications/tools/list_changed" not in data:
            data += sock.recv(4096)
        sock.shutdown(socket.SHUT_RDWR)
        sock.close()


@pytest.mark.asyncio
async def test_legacy_notification_api_owner_check_and_delivery():
    transport = LegacySSEServer(
        make_server(), session_owner=lambda request: request.headers.get("x-owner")
    )
    with RunningApp(transport) as running:
        connection = http.client.HTTPConnection("127.0.0.1", running.port, timeout=3)
        connection.request(
            "GET", "/sse", headers={"Accept": "text/event-stream", "X-Owner": "alice"}
        )
        response = connection.getresponse()
        event, endpoint = await asyncio.to_thread(read_sse, response)
        session = endpoint.split("session_id=", 1)[1]
        notification = {"jsonrpc": "2.0", "method": "notifications/tools/list_changed"}
        assert not await transport.notify_session(session, notification, owner="bob")
        assert await transport.notify_session(session, notification, owner="alice")
        event, payload = await asyncio.to_thread(read_sse, response)
        assert json.loads(payload)["method"] == "notifications/tools/list_changed"
        await transport.shutdown()
        assert await asyncio.to_thread(response.read) == b""
        connection.close()


def test_handshake_protocol_header_must_match_session():
    transport = StreamableHTTPServer(make_server(), json_response=True)
    with RunningApp(transport) as running:
        session = initialize(running)
        status, _, data = running.request(
            "POST",
            "/mcp",
            rpc("tools/list", {}, 2),
            handshake_headers(session, version="2025-06-18"),
        )
        assert status == 400
        assert json.loads(data)["error"]["code"] == HEADER_MISMATCH
        status, _, _ = running.request(
            "DELETE",
            "/mcp",
            headers=handshake_headers(session, version="2025-06-18"),
        )
        assert status == 400
        status, _, _ = running.request(
            "DELETE", "/mcp", headers=handshake_headers(session)
        )
        assert status == 200


def test_modern_http_rejects_conflicting_and_unknown_version_headers():
    transport = StreamableHTTPServer(make_server(), json_response=True)
    with RunningApp(transport) as running:
        method = "tools/list"
        params = {"_meta": meta()}
        headers = modern_headers(method, params)
        headers["MCP-Protocol-Version"] = "2025-11-25"
        status, _, data = running.request("POST", "/mcp", rpc(method, params), headers)
        assert status == 400
        assert json.loads(data)["error"]["code"] == HEADER_MISMATCH

        params = {"_meta": meta("1900-01-01")}
        headers = modern_headers(method, params)
        headers["MCP-Protocol-Version"] = "1900-01-01"
        status, _, data = running.request("POST", "/mcp", rpc(method, params), headers)
        assert status == 400
        assert json.loads(data)["error"]["code"] == UNSUPPORTED_PROTOCOL_VERSION


class MemoryWriter:
    def __init__(self):
        self.data = bytearray()
        self.closed = False
        self.drain_started = asyncio.Event()
        self.drain_release = asyncio.Event()
        self.block_drain = False

    def write(self, data):
        self.data.extend(data)

    async def drain(self):
        self.drain_started.set()
        if self.block_drain:
            await self.drain_release.wait()

    def close(self):
        self.closed = True

    async def wait_closed(self):
        return None

    def messages(self):
        return [json.loads(line) for line in bytes(self.data).splitlines()]


async def wait_until(predicate, timeout=2):
    deadline = asyncio.get_running_loop().time() + timeout
    while not predicate():
        if asyncio.get_running_loop().time() >= deadline:
            raise AssertionError("condition did not become true")
        await asyncio.sleep(0.01)


def initialized_messages():
    return [
        rpc("initialize", {"protocolVersion": "2025-11-25"}),
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
    ]


@pytest.mark.asyncio
async def test_stdio_concurrent_requests_and_scoped_cancellation():
    started = asyncio.Event()
    release = asyncio.Event()
    cancelled = asyncio.Event()

    async def call_tool(ctx, name, arguments):
        if arguments.get("slow"):
            started.set()
            try:
                await release.wait()
            except asyncio.CancelledError:
                cancelled.set()
                raise
        return {"content": [], "structuredContent": arguments}

    server = MCPServer("concurrent", call_tool=call_tool)
    reader = asyncio.StreamReader()
    writer = MemoryWriter()
    task = asyncio.create_task(StdioServer(server).serve(reader, writer))
    for message in initialized_messages():
        reader.feed_data(json.dumps(message).encode() + b"\n")
    await wait_until(lambda: len(writer.messages()) == 1)
    reader.feed_data(
        json.dumps(
            rpc("tools/call", {"name": "slow", "arguments": {"slow": True}}, 7)
        ).encode()
        + b"\n"
    )
    await asyncio.wait_for(started.wait(), 1)
    reader.feed_data(json.dumps(rpc("ping", {}, 8)).encode() + b"\n")
    await wait_until(lambda: any(m.get("id") == 8 for m in writer.messages()))
    reader.feed_data(
        b'{"jsonrpc":"2.0","method":"notifications/cancelled",'
        b'"params":{"requestId":7}}\n'
    )
    await asyncio.wait_for(cancelled.wait(), 1)
    reader.feed_data(json.dumps(rpc("ping", {}, 9)).encode() + b"\n")
    reader.feed_eof()
    await asyncio.wait_for(task, 2)
    messages = writer.messages()
    assert any(m.get("id") == 9 and "result" in m for m in messages)
    assert not any(m.get("id") == 7 for m in messages)
    assert server._sessions == {}


@pytest.mark.asyncio
async def test_stdio_empty_eof_closes_cleanly():
    server = make_server()
    reader = asyncio.StreamReader()
    reader.feed_eof()
    writer = MemoryWriter()
    await asyncio.wait_for(StdioServer(server).serve(reader, writer), timeout=1)
    assert writer.closed
    assert writer.messages() == []
    assert server._sessions == {}


@pytest.mark.asyncio
async def test_stdio_eof_cancels_blocked_handler_promptly():
    cancelled = asyncio.Event()

    async def call_tool(ctx, name, arguments):
        try:
            await asyncio.Event().wait()
        except asyncio.CancelledError:
            cancelled.set()
            raise

    server = MCPServer("eof", call_tool=call_tool)
    reader = asyncio.StreamReader()
    writer = MemoryWriter()
    for message in initialized_messages():
        reader.feed_data(json.dumps(message).encode() + b"\n")
    reader.feed_data(
        json.dumps(rpc("tools/call", {"name": "block", "arguments": {}}, 8)).encode()
        + b"\n"
    )
    reader.feed_eof()
    await asyncio.wait_for(
        StdioServer(server, eof_grace=0.05).serve(reader, writer), timeout=1
    )
    assert cancelled.is_set()
    assert server._sessions == {}


@pytest.mark.asyncio
async def test_modern_stdio_cancellation_is_connection_scoped():
    started = asyncio.Event()
    cancelled = asyncio.Event()

    async def call_tool(ctx, name, arguments):
        started.set()
        try:
            await asyncio.Event().wait()
        except asyncio.CancelledError:
            cancelled.set()
            raise

    server = MCPServer("modern-cancel", call_tool=call_tool)
    reader = asyncio.StreamReader()
    writer = MemoryWriter()
    task = asyncio.create_task(StdioServer(server, modern=True).serve(reader, writer))
    reader.feed_data(
        json.dumps(
            rpc(
                "tools/call",
                {"name": "slow", "arguments": {}, "_meta": meta()},
                12,
            )
        ).encode()
        + b"\n"
    )
    await asyncio.wait_for(started.wait(), 1)
    reader.feed_data(
        json.dumps(
            {
                "jsonrpc": "2.0",
                "method": "notifications/cancelled",
                "params": {"requestId": 12, "_meta": meta()},
            }
        ).encode()
        + b"\n"
    )
    await asyncio.wait_for(cancelled.wait(), 1)
    reader.feed_data(json.dumps(rpc("ping", {"_meta": meta()}, 13)).encode() + b"\n")
    await wait_until(lambda: any(m.get("id") == 13 for m in writer.messages()))
    reader.feed_eof()
    await asyncio.wait_for(task, 1)
    assert not any(m.get("id") == 12 for m in writer.messages())


@pytest.mark.asyncio
async def test_stdio_immediate_cancellation_cleans_pending_id_for_retry():
    server = make_server()
    reader = asyncio.StreamReader()
    writer = MemoryWriter()
    task = asyncio.create_task(StdioServer(server).serve(reader, writer))
    for message in initialized_messages():
        reader.feed_data(json.dumps(message).encode() + b"\n")
    await wait_until(lambda: len(writer.messages()) == 1)
    call = rpc("ping", {}, 7)
    cancel = {
        "jsonrpc": "2.0",
        "method": "notifications/cancelled",
        "params": {"requestId": 7},
    }
    reader.feed_data((json.dumps(call) + "\n" + json.dumps(cancel) + "\n").encode())
    reader.feed_data(json.dumps(call).encode() + b"\n")
    reader.feed_eof()

    await asyncio.wait_for(task, 2)

    responses = [m for m in writer.messages() if m.get("id") == 7]
    assert len(responses) == 1
    assert responses[0]["result"] == {}
    assert server._sessions == {}


@pytest.mark.asyncio
async def test_stdio_rejects_duplicate_id_without_cancelling_original():
    release = asyncio.Event()

    async def call_tool(ctx, name, arguments):
        await release.wait()
        return {"content": []}

    server = MCPServer("duplicates", call_tool=call_tool)
    reader = asyncio.StreamReader()
    writer = MemoryWriter()
    task = asyncio.create_task(StdioServer(server).serve(reader, writer))
    for message in initialized_messages():
        reader.feed_data(json.dumps(message).encode() + b"\n")
    await wait_until(lambda: len(writer.messages()) == 1)
    call = rpc("tools/call", {"name": "slow", "arguments": {}}, 7)
    reader.feed_data((json.dumps(call) + "\n").encode() * 2)
    await wait_until(
        lambda: any(
            m.get("id") == 7 and m.get("error", {}).get("code") == INVALID_REQUEST
            for m in writer.messages()
        )
    )
    release.set()
    reader.feed_eof()
    await asyncio.wait_for(task, 2)
    assert any(m.get("id") == 7 and "result" in m for m in writer.messages())


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "frame",
    [
        b"{not-json}\n",
        b'{"jsonrpc":"2.0","id":1,"method":"ping","params":NaN}\n',
        b'{"jsonrpc":"2.0","method":7}\n',
    ],
)
async def test_stdio_malformed_frames_are_controlled(frame):
    server = make_server()
    reader = asyncio.StreamReader()
    writer = MemoryWriter()
    reader.feed_data(frame)
    reader.feed_eof()
    await StdioServer(server).serve(reader, writer)
    messages = writer.messages()
    assert len(messages) == 1
    assert messages[0]["error"]["code"] in (PARSE_ERROR, INVALID_REQUEST)


@pytest.mark.asyncio
async def test_stdio_over_limit_frame_does_not_drop_next_valid_frame():
    server = make_server()
    reader = asyncio.StreamReader()
    writer = MemoryWriter()
    reader.feed_data(b"x" * 513 + b"\n")
    for message in initialized_messages():
        reader.feed_data(json.dumps(message).encode() + b"\n")
    reader.feed_eof()
    await StdioServer(server, max_message_size=512).serve(reader, writer)
    messages = writer.messages()
    assert messages[0]["error"]["code"] == PARSE_ERROR
    assert any(m.get("id") == 1 and "result" in m for m in messages)


@pytest.mark.asyncio
async def test_stdio_nan_result_becomes_controlled_internal_error():
    async def call_tool(ctx, name, arguments):
        return {"structuredContent": {"value": float("nan")}}

    server = MCPServer("nan", call_tool=call_tool)
    reader = asyncio.StreamReader()
    writer = MemoryWriter()
    messages = initialized_messages() + [
        rpc("tools/call", {"name": "nan", "arguments": {}}, 8)
    ]
    for message in messages:
        reader.feed_data(json.dumps(message).encode() + b"\n")
    reader.feed_eof()
    await StdioServer(server).serve(reader, writer)
    response = next(m for m in writer.messages() if m.get("id") == 8)
    assert response["error"]["code"] == INTERNAL_ERROR


@pytest.mark.asyncio
async def test_id_bearing_initialized_does_not_advance_stdio_state():
    server = make_server()
    reader = asyncio.StreamReader()
    writer = MemoryWriter()
    messages = [
        rpc("initialize", {"protocolVersion": "2025-11-25"}),
        rpc("notifications/initialized", request_id=2),
        rpc("ping", {}, 3),
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        rpc("ping", {}, 4),
    ]
    for message in messages:
        reader.feed_data(json.dumps(message).encode() + b"\n")
    reader.feed_eof()
    await StdioServer(server).serve(reader, writer)
    by_id = {m.get("id"): m for m in writer.messages()}
    assert by_id[3]["error"]["code"] == INVALID_REQUEST
    assert "result" in by_id[4]


@pytest.mark.asyncio
async def test_core_notify_session_requires_owner():
    server = make_server()
    session_id = server.create_session("2025-11-25", owner="alice")
    notification = {"jsonrpc": "2.0", "method": "notifications/custom"}
    assert not await server.notify_session(session_id, notification, owner="bob")
    assert await server.notify_session(session_id, notification, owner="alice")
    await server.aclose()


@pytest.mark.asyncio
async def test_graceful_subscription_close_drains_full_queue_before_eof():
    from mcp_server import _close_queue

    server = make_server(queue_size=1)
    queue, _ = server._open_subscription(7, {})
    acknowledgment = queue.get_nowait()
    assert acknowledgment["method"] == "notifications/subscriptions/acknowledged"
    buffered = {"jsonrpc": "2.0", "method": "notifications/buffered"}
    assert queue.put_nowait(buffered) is None

    _close_queue(queue)

    assert await asyncio.wait_for(queue.get(), 0.2) == buffered
    assert await asyncio.wait_for(queue.get(), 0.2) is None
    await server.aclose()


@pytest.mark.asyncio
async def test_graceful_subscription_close_emits_buffered_event_and_final_result():
    server = make_server(queue_size=1)
    transport = StreamableHTTPServer(server)
    with RunningApp(transport) as running:
        method = "subscriptions/listen"
        params = {"notifications": {}, "_meta": meta()}
        connection = http.client.HTTPConnection("127.0.0.1", running.port, timeout=3)
        connection.request(
            "POST",
            "/mcp",
            body=json.dumps(rpc(method, params, 41)).encode(),
            headers=modern_headers(method, params)
            | {"Content-Type": "application/json"},
        )
        response = connection.getresponse()
        assert response.status == 200
        _, payload = await asyncio.to_thread(read_sse, response)
        assert (
            json.loads(payload)["method"] == "notifications/subscriptions/acknowledged"
        )
        queue = next(iter(server._subscriptions))
        buffered = {
            "jsonrpc": "2.0",
            "method": "notifications/tools/list_changed",
            "params": {"_meta": {SUBSCRIPTION_ID_META_KEY: 41}},
        }
        queue.put_nowait(buffered)

        await server.aclose()

        _, payload = await asyncio.to_thread(read_sse, response)
        assert json.loads(payload) == buffered
        _, payload = await asyncio.to_thread(read_sse, response)
        assert json.loads(payload)["id"] == 41
        assert "result" in json.loads(payload)
        assert await asyncio.to_thread(response.read) == b""
        connection.close()


@pytest.mark.asyncio
async def test_subscription_overflow_discards_backlog_without_final_result():
    bus = InMemorySubscriptionBus()
    server = make_server(subscription_bus=bus, queue_size=1)
    transport = StreamableHTTPServer(server)
    with RunningApp(transport) as running:
        method = "subscriptions/listen"
        params = {
            "notifications": {"toolsListChanged": True},
            "_meta": meta(),
        }
        connection = http.client.HTTPConnection("127.0.0.1", running.port, timeout=3)
        connection.request(
            "POST",
            "/mcp",
            body=json.dumps(rpc(method, params, 41)).encode(),
            headers=modern_headers(method, params)
            | {"Content-Type": "application/json"},
        )
        response = connection.getresponse()
        assert response.status == 200
        _, payload = await asyncio.to_thread(read_sse, response)
        assert (
            json.loads(payload)["method"] == "notifications/subscriptions/acknowledged"
        )
        queue = next(iter(server._subscriptions))
        queue.put_nowait(
            {"jsonrpc": "2.0", "method": "notifications/tools/list_changed"}
        )

        await bus.publish(
            {"jsonrpc": "2.0", "method": "notifications/tools/list_changed"}
        )

        assert queue._mcp_closed
        assert await asyncio.to_thread(response.read) == b""
        connection.close()


@pytest.mark.asyncio
async def test_core_notify_session_stdio_overflow_returns_false_and_terminates():
    server = make_server()
    reader = asyncio.StreamReader()
    writer = MemoryWriter()
    writer.block_drain = True
    transport = StdioServer(server, max_pending_writes=1)
    task = asyncio.create_task(transport.serve(reader, writer, principal="alice"))
    for message in initialized_messages():
        reader.feed_data(json.dumps(message).encode() + b"\n")
    await asyncio.wait_for(writer.drain_started.wait(), 1)
    session_id = next(iter(server._sessions))
    notification = {"jsonrpc": "2.0", "method": "notifications/custom"}

    assert not await server.notify_session(session_id, notification, owner="bob")
    assert await server.notify_session(session_id, notification, owner="alice")
    assert not await server.notify_session(session_id, notification, owner="alice")
    assert session_id not in server._sessions

    writer.drain_release.set()
    with pytest.raises(asyncio.CancelledError):
        await asyncio.wait_for(task, 2)
    assert writer.closed


@pytest.mark.asyncio
async def test_real_pipe_writer_wait_closed_failure_is_retrieved():
    loop = asyncio.get_running_loop()
    contexts = []
    previous_handler = loop.get_exception_handler()
    loop.set_exception_handler(lambda _loop, context: contexts.append(context))
    read_fd, write_fd = os.pipe()
    try:
        write_transport, write_protocol = await loop.connect_write_pipe(
            asyncio.streams.FlowControlMixin,
            os.fdopen(write_fd, "wb", buffering=0),
        )
        writer = asyncio.StreamWriter(write_transport, write_protocol, None, loop)
        with pytest.raises(NotImplementedError):
            await writer.wait_closed()
        reader = asyncio.StreamReader()
        reader.feed_eof()

        await asyncio.wait_for(
            StdioServer(make_server(), cleanup_timeout=0.05).serve(reader, writer),
            1,
        )
        await asyncio.sleep(0)
        gc.collect()
        await asyncio.sleep(0)

        assert not [
            context
            for context in contexts
            if context.get("message") == "Task exception was never retrieved"
        ]
    finally:
        loop.set_exception_handler(previous_handler)
        os.close(read_fd)


@pytest.mark.asyncio
async def test_subscription_queue_overflow_preserves_ack_and_closes_promptly():
    from mcp_server import _offer

    server = make_server(queue_size=1)
    queue, _ = server._open_subscription(7, {})
    assert queue.get_nowait()["method"] == "notifications/subscriptions/acknowledged"
    assert _offer(queue, {"sequence": 1})
    assert not _offer(queue, {"sequence": 2})
    assert await asyncio.wait_for(queue.get(), 0.2) is None
    await server.aclose()


def test_subscription_accepts_sse_only_and_honors_q_zero():
    bus = InMemorySubscriptionBus()
    transport = StreamableHTTPServer(make_server(subscription_bus=bus))
    with RunningApp(transport) as running:
        method = "subscriptions/listen"
        params = {"notifications": {"toolsListChanged": True}, "_meta": meta()}
        connection = http.client.HTTPConnection("127.0.0.1", running.port, timeout=3)
        connection.request(
            "POST",
            "/mcp",
            body=json.dumps(rpc(method, params, 41)).encode(),
            headers=modern_headers(method, params)
            | {
                "Content-Type": "application/json",
                "Accept": "text/event-stream",
            },
        )
        response = connection.getresponse()
        assert response.status == 200
        event, payload = read_sse(response)
        assert (
            json.loads(payload)["method"] == "notifications/subscriptions/acknowledged"
        )
        connection.close()
        status, _, _ = running.request(
            "POST",
            "/mcp",
            rpc("tools/list", {"_meta": meta()}),
            modern_headers("tools/list")
            | {"Accept": "application/json;q=0, text/event-stream;q=0"},
        )
        assert status == 406
        status, _, _ = running.request(
            "POST",
            "/mcp",
            rpc("tools/list", {"_meta": meta()}),
            modern_headers("tools/list") | {"Accept": "not-a-media-range"},
        )
        assert status == 406


@pytest.mark.parametrize("reverse", [False, True])
def test_repeated_accept_lines_are_combined_in_wire_order(reverse):
    transport = StreamableHTTPServer(make_server())
    accepts = ["application/json", "text/event-stream"]
    if reverse:
        accepts.reverse()
    with RunningApp(transport) as running:
        body = json.dumps(rpc("tools/list", {"_meta": meta()})).encode()
        headers = modern_headers("tools/list")
        headers.pop("Accept")
        lines = [
            "POST /mcp HTTP/1.1",
            "Host: 127.0.0.1",
            *(f"Accept: {value}" for value in accepts),
            *(f"{name}: {value}" for name, value in headers.items()),
            "Content-Type: application/json",
            f"Content-Length: {len(body)}",
            "Connection: close",
            "",
            "",
        ]
        request = "\r\n".join(lines).encode() + body
        with socket.create_connection(("127.0.0.1", running.port), timeout=3) as sock:
            sock.sendall(request)
            response = b""
            while chunk := sock.recv(4096):
                response += chunk
        assert response.startswith(b"HTTP/1.1 200"), response[:500]


@pytest.mark.parametrize(
    "value",
    ["0", "0.", "0.0", "0.125", "0.999", "1", "1.", "1.0", "1.000"],
)
def test_accept_qvalue_accepts_rfc_boundaries(value):
    quality = _accept_quality(
        {"accept": f"application/json;q={value}"}, "application/json"
    )
    assert quality == float(value)


@pytest.mark.parametrize(
    "value",
    [".5", "00.5", "+0.5", "1e-1", "0.1234", "1.0000", "-0", "2"],
)
def test_accept_qvalue_rejects_non_rfc_syntax(value):
    assert (
        _accept_quality({"accept": f"application/json;q={value}"}, "application/json")
        == 0
    )


def test_non_finite_accept_quality_is_rejected():
    for value in ("NaN", "inf", "-inf"):
        assert not _accepts(
            {"accept": f"application/json;q={value}, text/event-stream;q=1"},
            "application/json",
        )


def test_subscription_requires_request_id():
    transport = StreamableHTTPServer(
        make_server(subscription_bus=InMemorySubscriptionBus())
    )

    class Request:
        headers = {
            key.lower(): value
            for key, value in (
                modern_headers("subscriptions/listen")
                | {"Content-Type": "application/json", "Accept": "text/event-stream"}
            ).items()
        }
        raw_headers = tuple(headers.items())
        state = type("State", (), {"principal": None})()

    message = {
        "jsonrpc": "2.0",
        "method": "subscriptions/listen",
        "params": {"notifications": {}, "_meta": meta()},
    }
    response = asyncio.run(transport._handle_modern(Request(), message))
    assert response.status_code == 400
    assert json.loads(response.body)["error"]["code"] == INVALID_REQUEST


def test_duplicate_mcp_headers_are_rejected_before_dispatch():
    transport = StreamableHTTPServer(make_server(), json_response=True)
    with RunningApp(transport) as running:
        sock = socket.create_connection(("127.0.0.1", running.port), timeout=3)
        body = json.dumps(rpc("tools/list", {"_meta": meta()})).encode()
        sock.sendall(
            b"POST /mcp HTTP/1.1\r\nHost: 127.0.0.1\r\n"
            b"Content-Type: application/json\r\n"
            b"Accept: application/json, text/event-stream\r\n"
            + f"Content-Length: {len(body)}\r\n".encode()
            + f"MCP-Protocol-Version: {LATEST_PROTOCOL_VERSION}\r\n".encode()
            + f"MCP-Protocol-Version: {LATEST_PROTOCOL_VERSION}\r\n".encode()
            + b"Mcp-Method: tools/list\r\n\r\n"
            + body
        )
        data = b""
        while b"\r\n\r\n" not in data:
            data += sock.recv(4096)
        head, body = data.split(b"\r\n\r\n", 1)
        length = next(
            int(line.split(b":", 1)[1])
            for line in head.split(b"\r\n")
            if line.lower().startswith(b"content-length:")
        )
        while len(body) < length:
            body += sock.recv(4096)
        sock.close()
        assert head.startswith(b"HTTP/1.1 400")
        assert b"header appears more than once" in body


def test_modern_notifications_validate_meta_but_never_execute():
    called = []

    async def notification(ctx, params):
        called.append(ctx.method)

    server = make_server()
    server.register_notification_handler("notifications/custom", notification)
    transport = StreamableHTTPServer(server, json_response=True)
    with RunningApp(transport) as running:
        valid = {
            "jsonrpc": "2.0",
            "method": "notifications/custom",
            "params": {"_meta": meta()},
        }
        status, _, _ = running.request(
            "POST", "/mcp", valid, modern_headers("notifications/custom")
        )
        assert status == 202
        mismatched = json.loads(json.dumps(valid))
        mismatched["params"]["_meta"] = meta("1900-01-01")
        status, _, data = running.request(
            "POST",
            "/mcp",
            mismatched,
            modern_headers("notifications/custom")
            | {"MCP-Protocol-Version": "1900-01-01"},
        )
        assert status == 400
        assert called == []


def test_capabilities_match_handlers_and_subscription_ack_subset():
    server = MCPServer("capabilities")
    assert server.capabilities == {}

    async def handler(ctx, params):
        return {}

    server.register_handler("tools/call", handler)
    server.register_handler("prompts/list", handler)
    server.register_handler("resources/list", handler)
    server.register_handler("logging/setLevel", handler)
    server.register_handler("completion/complete", handler)
    assert server.capabilities == {
        "tools": {"listChanged": False},
        "prompts": {"listChanged": False},
        "resources": {"listChanged": False, "subscribe": False},
        "logging": {},
        "completions": {},
    }
    bus = InMemorySubscriptionBus()
    server.subscription_bus = bus
    modern = server._capabilities(modern=True)
    assert modern["tools"] if "tools" in modern else True
    assert modern["prompts"]["listChanged"] is True
    assert modern["resources"] == {"listChanged": True, "subscribe": True}
    queue, honored = server._open_subscription(
        1,
        {
            "toolsListChanged": True,
            "promptsListChanged": True,
            "resourcesListChanged": True,
            "resourceSubscriptions": ["file:///a"],
        },
    )
    assert honored == {
        "promptsListChanged": True,
        "resourcesListChanged": True,
        "resourceSubscriptions": ["file:///a"],
    }
    assert queue.get_nowait()["params"]["notifications"] == honored
    import asyncio

    asyncio.run(server.aclose())


@pytest.mark.asyncio
async def test_subscription_initial_header_disconnect_cleans_state():
    bus = InMemorySubscriptionBus()
    server = make_server(subscription_bus=bus)
    transport = StreamableHTTPServer(server)

    class Request:
        method = "POST"
        body = json.dumps(
            rpc(
                "subscriptions/listen",
                {"notifications": {}, "_meta": meta()},
                55,
            )
        ).encode()
        headers = {
            key.lower(): value
            for key, value in (
                modern_headers("subscriptions/listen")
                | {
                    "content-type": "application/json",
                    "accept": "text/event-stream",
                }
            ).items()
        }
        raw_headers = tuple(headers.items())
        state = type("State", (), {"principal": None})()

    response = await transport._handle_modern(Request(), json.loads(Request.body))
    assert len(bus._listeners) == 1

    class InitialDisconnectWriter:
        def write(self, data):
            return None

        async def drain(self):
            raise BrokenPipeError("client disconnected during initial headers")

    with pytest.raises(BrokenPipeError):
        await response._write(InitialDisconnectWriter())
    assert not bus._listeners
    assert not transport._subscription_queues
    assert not transport._subscription_cleanups
    await transport.shutdown()


@pytest.mark.asyncio
async def test_legacy_http_dispatches_notifications_and_cancels_owned_request():
    started = asyncio.Event()
    cancelled = asyncio.Event()
    release = asyncio.Event()
    notified = []

    async def call_tool(ctx, name, arguments):
        started.set()
        try:
            await release.wait()
        except asyncio.CancelledError:
            cancelled.set()
            raise
        return {"content": []}

    async def notification(ctx, params):
        notified.append(ctx.method)

    server = MCPServer("legacy-cancel", call_tool=call_tool)
    server.register_notification_handler("notifications/custom", notification)
    transport = LegacySSEServer(server)
    with RunningApp(transport) as running:
        connection = http.client.HTTPConnection("127.0.0.1", running.port, timeout=3)
        connection.request("GET", "/sse", headers={"Accept": "text/event-stream"})
        response = connection.getresponse()
        _, endpoint = await asyncio.to_thread(read_sse, response)

        async def post(message):
            return await asyncio.to_thread(
                running.request,
                "POST",
                endpoint,
                message,
                {"Content-Type": "application/json"},
            )

        status, _, _ = await post(
            rpc("initialize", {"protocolVersion": LEGACY_PROTOCOL_VERSION})
        )
        assert status == 202
        await asyncio.to_thread(read_sse, response)
        await post({"jsonrpc": "2.0", "method": "notifications/initialized"})
        await post({"jsonrpc": "2.0", "method": "notifications/custom"})
        await wait_until(lambda: notified == ["notifications/custom"])
        slow_post = asyncio.create_task(
            post(rpc("tools/call", {"name": "slow", "arguments": {}}, 9))
        )
        await asyncio.wait_for(started.wait(), 1)
        await post(
            {
                "jsonrpc": "2.0",
                "method": "notifications/cancelled",
                "params": {"requestId": 9},
            }
        )
        await asyncio.wait_for(cancelled.wait(), 1)
        await asyncio.wait_for(slow_post, 1)
        release.set()
        connection.close()


@pytest.mark.asyncio
async def test_legacy_idless_preinitialize_message_gets_no_error_response():
    transport = LegacySSEServer(make_server())
    with RunningApp(transport) as running:
        connection = http.client.HTTPConnection("127.0.0.1", running.port, timeout=3)
        connection.request("GET", "/sse", headers={"Accept": "text/event-stream"})
        response = connection.getresponse()
        _, endpoint = await asyncio.to_thread(read_sse, response)
        status, _, _ = await asyncio.to_thread(
            running.request,
            "POST",
            endpoint,
            {"jsonrpc": "2.0", "method": "notifications/custom"},
            {"Content-Type": "application/json"},
        )
        assert status == 202
        session = next(iter(transport._sessions.values()))
        assert session.queue.empty()
        connection.close()


def test_active_standing_get_is_not_idle_expired():
    transport = StreamableHTTPServer(
        make_server(), json_response=True, session_idle_timeout=0.01
    )
    with RunningApp(transport) as running:
        session_id = initialize(running)
        session = transport._http_sessions[session_id]
        session.listeners = 1
        session.last_used -= 1
        transport._expire_sessions()
        assert session_id in transport._http_sessions
        session.listeners = 0
        transport._expire_sessions()
        assert session_id not in transport._http_sessions


@pytest.mark.asyncio
async def test_modern_stdio_rejects_unknown_version_before_handler():
    called = []

    async def call_tool(ctx, name, arguments):
        called.append(ctx.protocol_version)
        return {"content": []}

    server = MCPServer("versions", call_tool=call_tool)
    reader = asyncio.StreamReader()
    writer = MemoryWriter()
    message = rpc(
        "tools/call",
        {
            "name": "x",
            "arguments": {},
            "_meta": meta("not-a-supported-version"),
        },
        1,
    )
    reader.feed_data(json.dumps(message).encode() + b"\n")
    reader.feed_eof()
    await StdioServer(server, modern=True).serve(reader, writer)
    response = writer.messages()[0]
    assert response["error"]["code"] == UNSUPPORTED_PROTOCOL_VERSION
    assert called == []


@pytest.mark.asyncio
async def test_modern_stdio_cancellation_requires_modern_meta():
    started = asyncio.Event()
    release = asyncio.Event()
    cancelled = asyncio.Event()

    async def call_tool(ctx, name, arguments):
        started.set()
        try:
            await release.wait()
        except asyncio.CancelledError:
            cancelled.set()
            raise
        return {"content": []}

    server = MCPServer("cancel-meta", call_tool=call_tool)
    reader = asyncio.StreamReader()
    writer = MemoryWriter()
    task = asyncio.create_task(StdioServer(server, modern=True).serve(reader, writer))
    reader.feed_data(
        json.dumps(
            rpc("tools/call", {"name": "x", "arguments": {}, "_meta": meta()}, 7)
        ).encode()
        + b"\n"
    )
    await asyncio.wait_for(started.wait(), 1)
    reader.feed_data(
        b'{"jsonrpc":"2.0","method":"notifications/cancelled",'
        b'"params":{"requestId":7}}\n'
    )
    await asyncio.sleep(0.05)
    assert not cancelled.is_set()
    release.set()
    reader.feed_eof()
    await asyncio.wait_for(task, 1)


@pytest.mark.asyncio
async def test_stdio_concurrency_limit_is_bounded_and_recovers():
    started = 0
    all_started = asyncio.Event()
    release = asyncio.Event()

    async def call_tool(ctx, name, arguments):
        nonlocal started
        started += 1
        if started == 2:
            all_started.set()
        await release.wait()
        return {"content": []}

    server = MCPServer("bounded", call_tool=call_tool)
    reader = asyncio.StreamReader()
    writer = MemoryWriter()
    task = asyncio.create_task(
        StdioServer(server, max_concurrent=2, eof_grace=0).serve(reader, writer)
    )
    for message in initialized_messages():
        reader.feed_data(json.dumps(message).encode() + b"\n")
    await wait_until(lambda: len(writer.messages()) == 1)
    for request_id in (2, 3, 4):
        reader.feed_data(
            json.dumps(
                rpc("tools/call", {"name": "x", "arguments": {}}, request_id)
            ).encode()
            + b"\n"
        )
    await asyncio.wait_for(all_started.wait(), 1)
    await wait_until(
        lambda: any(m.get("id") == 4 and "error" in m for m in writer.messages())
    )
    session = next(iter(server._sessions.values()))
    assert len(session.in_flight) == 2
    assert started == 2
    release.set()
    reader.feed_eof()
    await asyncio.wait_for(task, 1)


@pytest.mark.asyncio
async def test_cancellation_still_works_at_stdio_concurrency_limit():
    started = asyncio.Event()
    cancelled = asyncio.Event()

    async def call_tool(ctx, name, arguments):
        started.set()
        try:
            await asyncio.Event().wait()
        except asyncio.CancelledError:
            cancelled.set()
            raise

    server = MCPServer("limit-cancel", call_tool=call_tool)
    reader = asyncio.StreamReader()
    writer = MemoryWriter()
    task = asyncio.create_task(
        StdioServer(server, max_concurrent=1, eof_grace=0).serve(reader, writer)
    )
    for message in initialized_messages():
        reader.feed_data(json.dumps(message).encode() + b"\n")
    await wait_until(lambda: len(writer.messages()) == 1)
    reader.feed_data(
        json.dumps(rpc("tools/call", {"name": "x", "arguments": {}}, 7)).encode()
        + b"\n"
    )
    await asyncio.wait_for(started.wait(), 1)
    reader.feed_data(
        b'{"jsonrpc":"2.0","method":"notifications/cancelled",'
        b'"params":{"requestId":7}}\n'
    )
    await asyncio.wait_for(cancelled.wait(), 1)
    reader.feed_eof()
    await asyncio.wait_for(task, 1)


@pytest.mark.asyncio
async def test_stdio_writer_failure_still_terminates_session_and_closes_writer():
    server = make_server()
    reader = asyncio.StreamReader()

    class BrokenWriter(MemoryWriter):
        async def drain(self):
            raise BrokenPipeError("closed")

    writer = BrokenWriter()
    for message in initialized_messages():
        reader.feed_data(json.dumps(message).encode() + b"\n")
    reader.feed_eof()
    with pytest.raises(asyncio.CancelledError):
        await StdioServer(server).serve(reader, writer)
    assert writer.closed
    assert server._sessions == {}


@pytest.mark.asyncio
async def test_idle_expiration_preserves_active_http_request():
    server = make_server()
    transport = StreamableHTTPServer(server, session_idle_timeout=0.01)
    session = transport._new_session("2025-11-25", None)
    entered = asyncio.Event()
    release = asyncio.Event()

    async def handler():
        entered.set()
        await release.wait()
        return {"result": {}}

    entry = __import__("mcp_server")._InFlight()
    session.in_flight[(int, 1)] = entry
    entry.task = asyncio.create_task(handler())
    session.last_used -= 1
    await entered.wait()
    transport._expire_sessions()
    assert session.id in transport._http_sessions
    assert not entry.task.cancelled()
    release.set()
    await entry.task
    session.in_flight.clear()


@pytest.mark.asyncio
async def test_notification_overflow_retires_session_and_closed_queue_stays_closed():
    server = make_server(queue_size=1)
    transport = StreamableHTTPServer(server)
    session = transport._new_session("2025-11-25", None)
    notification = {"jsonrpc": "2.0", "method": "notifications/custom"}
    assert await transport.notify_session(session.id, notification)
    assert not await transport.notify_session(session.id, notification)
    assert session.id not in transport._http_sessions
    assert await asyncio.wait_for(session.queue.get(), 0.1) is None
    assert await asyncio.wait_for(session.queue.get(), 0.1) is None
    assert await asyncio.wait_for(session.queue.get(), 0.1) is None


@pytest.mark.asyncio
async def test_call_only_and_read_only_capabilities_match_dispatch():
    async def call(ctx, name, arguments):
        return {"content": []}

    async def handler(ctx, params):
        return {}

    call_only = MCPServer("call-only", call_tool=call)
    assert call_only.capabilities == {"tools": {"listChanged": False}}
    read_only = MCPServer("read-only")
    read_only.register_handler("resources/read", handler)
    read_only.register_handler("resources/subscribe", handler)
    assert read_only.capabilities == {
        "resources": {"listChanged": False, "subscribe": True}
    }
    await call_only.aclose()
    await read_only.aclose()


def test_conflicting_duplicate_accept_range_is_rejected():
    assert not _accepts(
        {"accept": "application/json;q=0, application/json;q=1"},
        "application/json",
    )


@pytest.mark.asyncio
async def test_modern_http_disconnect_cancels_running_handler():
    started = asyncio.Event()
    cancelled = asyncio.Event()

    async def call_tool(ctx, name, arguments):
        started.set()
        try:
            await asyncio.Event().wait()
        except asyncio.CancelledError:
            cancelled.set()
            raise

    server = MCPServer("http-disconnect", call_tool=call_tool)
    transport = StreamableHTTPServer(server, json_response=True)
    with RunningApp(transport) as running:
        method = "tools/call"
        params = {"name": "x", "arguments": {}, "_meta": meta()}
        body = json.dumps(rpc(method, params, 91)).encode()
        headers = modern_headers(method, params)
        request = (
            b"POST /mcp HTTP/1.1\r\nHost: 127.0.0.1\r\n"
            b"Content-Type: application/json\r\n"
            + f"Content-Length: {len(body)}\r\n".encode()
            + b"".join(f"{key}: {value}\r\n".encode() for key, value in headers.items())
            + b"\r\n"
            + body
        )

        def open_and_close():
            sock = socket.create_connection(("127.0.0.1", running.port), timeout=3)
            sock.sendall(request)
            sock.shutdown(socket.SHUT_RDWR)
            sock.close()

        connector = asyncio.create_task(asyncio.to_thread(open_and_close))
        await asyncio.wait_for(started.wait(), 2)
        await asyncio.wait_for(connector, 2)
        await asyncio.wait_for(cancelled.wait(), 2)


@pytest.mark.asyncio
async def test_stdio_finite_work_can_finish_within_configured_eof_grace():
    release = asyncio.Event()

    async def call_tool(ctx, name, arguments):
        await release.wait()
        return {"content": [{"type": "text", "text": "done"}]}

    server = MCPServer("grace", call_tool=call_tool)
    reader = asyncio.StreamReader()
    writer = MemoryWriter()
    for message in initialized_messages():
        reader.feed_data(json.dumps(message).encode() + b"\n")
    reader.feed_data(
        json.dumps(rpc("tools/call", {"name": "x", "arguments": {}}, 8)).encode()
        + b"\n"
    )
    reader.feed_eof()
    task = asyncio.create_task(StdioServer(server, eof_grace=1).serve(reader, writer))
    await asyncio.sleep(0.05)
    release.set()
    await asyncio.wait_for(task, 2)
    assert any(m.get("id") == 8 and "result" in m for m in writer.messages())


@pytest.mark.asyncio
async def test_stdio_slow_output_has_bounded_tasks_and_queue():
    server = make_server()
    reader = asyncio.StreamReader()

    class BlockedWriter(MemoryWriter):
        def __init__(self):
            super().__init__()
            self.started = asyncio.Event()

        async def drain(self):
            self.started.set()
            await asyncio.Event().wait()

    writer = BlockedWriter()
    transport = StdioServer(
        server,
        max_concurrent=2,
        max_pending_writes=4,
        cleanup_timeout=0.01,
        eof_grace=0,
    )
    connection_task = asyncio.create_task(transport.serve(reader, writer))
    for message in initialized_messages():
        reader.feed_data(json.dumps(message).encode() + b"\n")
    await asyncio.wait_for(writer.started.wait(), 1)
    for request_id in range(2, 502):
        reader.feed_data(json.dumps(rpc("ping", {}, request_id)).encode() + b"\n")
        await asyncio.sleep(0)
        connection = transport._last_connection
        assert connection is not None
        assert len(connection.tasks) <= 8
        assert connection.output_queue.qsize() <= 4
        if connection.writer_failed:
            break
    with pytest.raises(asyncio.CancelledError):
        await asyncio.wait_for(connection_task, 2)
    assert writer.closed
    assert server._sessions == {}


@pytest.mark.asyncio
async def test_stdio_cancellation_resistant_handler_does_not_block_cleanup():
    suppress_started = asyncio.Event()

    async def call_tool(ctx, name, arguments):
        try:
            await asyncio.Event().wait()
        except asyncio.CancelledError:
            suppress_started.set()
            await asyncio.Event().wait()

    server = MCPServer("resistant", call_tool=call_tool)
    reader = asyncio.StreamReader()
    writer = MemoryWriter()
    for message in initialized_messages():
        reader.feed_data(json.dumps(message).encode() + b"\n")
    reader.feed_data(
        json.dumps(rpc("tools/call", {"name": "x", "arguments": {}}, 8)).encode()
        + b"\n"
    )
    reader.feed_eof()
    await asyncio.wait_for(
        StdioServer(server, eof_grace=0, cleanup_timeout=0.02).serve(reader, writer),
        timeout=1,
    )
    assert suppress_started.is_set()
    assert writer.closed
    assert server._sessions == {}


@pytest.mark.asyncio
async def test_stdio_eof_flushes_all_queued_responses_before_closing():
    server = make_server()
    reader = asyncio.StreamReader()

    class GatedWriter(MemoryWriter):
        def __init__(self):
            super().__init__()
            self.first_drain = asyncio.Event()
            self.release = asyncio.Event()
            self.calls = 0

        async def drain(self):
            self.calls += 1
            if self.calls == 1:
                self.first_drain.set()
                await self.release.wait()

    writer = GatedWriter()
    transport = StdioServer(server, max_pending_writes=16, cleanup_timeout=0.1)
    task = asyncio.create_task(transport.serve(reader, writer))
    for message in initialized_messages():
        reader.feed_data(json.dumps(message).encode() + b"\n")
    await asyncio.wait_for(writer.first_drain.wait(), 1)
    for request_id in range(2, 12):
        reader.feed_data(json.dumps(rpc("ping", {}, request_id)).encode() + b"\n")
    reader.feed_eof()
    await asyncio.sleep(0.05)
    writer.release.set()
    await asyncio.wait_for(task, 2)
    ids = {message.get("id") for message in writer.messages()}
    assert set(range(1, 12)) <= ids
    assert writer.closed


@pytest.mark.asyncio
async def test_stdio_flush_deadline_reports_failure_instead_of_silent_loss():
    server = make_server()
    reader = asyncio.StreamReader()

    class SlowWriter(MemoryWriter):
        async def drain(self):
            await asyncio.sleep(0.02)

    writer = SlowWriter()
    reader.feed_data(
        json.dumps(rpc("initialize", {"protocolVersion": "2025-11-25"}, 1)).encode()
        + b"\n"
    )
    await_config = StdioServer(server, cleanup_timeout=0.05, eof_grace=1)
    task = asyncio.create_task(await_config.serve(reader, writer))
    await wait_until(lambda: len(writer.messages()) == 1)
    reader.feed_data(b'{"jsonrpc":"2.0","method":"notifications/initialized"}\n')
    for request_id in range(2, 102):
        reader.feed_data(json.dumps(rpc("ping", {}, request_id)).encode() + b"\n")
    await wait_until(
        lambda: (
            len(writer.messages()) >= 2
            or await_config._last_connection.output_queue.qsize() > 0
        )
    )
    reader.feed_eof()
    with pytest.raises(ConnectionError, match="flush did not complete"):
        await asyncio.wait_for(task, timeout=2)
    connection = await_config._last_connection
    assert connection is not None
    assert connection.writer_failed
    assert writer.closed
    assert server._sessions == {}


@pytest.mark.asyncio
async def test_stdio_detached_handler_is_not_cancelled_twice():
    first_cancel = asyncio.Event()
    release = asyncio.Event()
    second_cancel = asyncio.Event()
    finished = asyncio.Event()
    cancellations = 0

    async def call_tool(ctx, name, arguments):
        nonlocal cancellations
        try:
            await asyncio.Event().wait()
        except asyncio.CancelledError:
            cancellations += 1
            if cancellations == 1:
                first_cancel.set()
                await release.wait()
                finished.set()
                return {"content": []}
            second_cancel.set()
            raise

    server = MCPServer("detach-once", call_tool=call_tool)
    reader = asyncio.StreamReader()
    writer = MemoryWriter()
    for message in initialized_messages():
        reader.feed_data(json.dumps(message).encode() + b"\n")
    reader.feed_data(
        json.dumps(rpc("tools/call", {"name": "x", "arguments": {}}, 8)).encode()
        + b"\n"
    )
    reader.feed_eof()
    transport = StdioServer(server, eof_grace=0, cleanup_timeout=0.02)
    serve_task = asyncio.create_task(transport.serve(reader, writer))
    await asyncio.wait_for(first_cancel.wait(), 1)
    await asyncio.sleep(0.08)
    release.set()
    await asyncio.wait_for(serve_task, 1)
    await asyncio.wait_for(finished.wait(), 1)
    assert cancellations == 1
    assert not second_cancel.is_set()


@pytest.mark.asyncio
async def test_stdio_zero_flush_budget_never_returns_success_with_loss():
    server = make_server()
    reader = asyncio.StreamReader()

    class BlockedWriter(MemoryWriter):
        async def drain(self):
            await asyncio.Event().wait()

    writer = BlockedWriter()
    for message in initialized_messages():
        reader.feed_data(json.dumps(message).encode() + b"\n")
    for request_id in range(2, 302):
        reader.feed_data(json.dumps(rpc("ping", {}, request_id)).encode() + b"\n")
    reader.feed_eof()
    transport = StdioServer(server, cleanup_timeout=0, eof_grace=0)
    with pytest.raises((ConnectionError, asyncio.CancelledError)):
        await asyncio.wait_for(transport.serve(reader, writer), timeout=1)
    connection = transport._last_connection
    assert connection is not None
    assert connection.writer_failed or not connection.output_queue.empty()
    assert writer.closed
    assert server._sessions == {}
