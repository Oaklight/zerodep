"""Correctness tests: zerodep mcp.

The transport tests run against an in-process HTTP server.  The server can
answer with plain JSON or with SSE, and it implements the legacy HTTP+SSE
fallback so the client's backwards-compatibility path is exercised end to
end.
"""

from __future__ import annotations

import asyncio
import json
import os
import queue
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

import pytest

sys.path.insert(0, os.path.dirname(__file__))

from mcp import (
    DEFAULT_MAX_PAGINATION_ROUNDS,
    LATEST_PROTOCOL_VERSION,
    LEGACY_PROTOCOL_VERSION,
    SUPPORTED_PROTOCOL_VERSIONS,
    CallToolResult,
    ClientCapabilities,
    ContentBlock,
    Implementation,
    InitializeResult,
    ListToolsResult,
    MCPCapabilityError,
    MCPClient,
    MCPHTTPError,
    MCPJSONRPCError,
    MCPProtocolError,
    MCPResponseTooLargeError,
    MCPTimeoutError,
    MCPTool,
    MCPTransportError,
    MCPUnsupportedVersionError,
    ServerCapabilities,
    StreamableHTTPTransport,
    redact_headers,
    redact_url,
)

# ── Fixtures and helpers ──


def run(coro):
    """Run an async test body on a fresh event loop."""
    return asyncio.run(coro)


TOOLS = [
    {
        "name": "echo",
        "title": "Echo",
        "description": "Echo text back",
        "inputSchema": {
            "type": "object",
            "properties": {"text": {"type": "string"}},
            "required": ["text"],
        },
        "outputSchema": {"type": "object"},
        "annotations": {"readOnlyHint": True},
        "icons": [{"src": "https://example.test/icon.png"}],
        "execution": {"taskSupport": "optional"},
    },
    {
        "name": "add",
        "description": "Add two numbers",
        "inputSchema": {
            "type": "object",
            "properties": {"a": {"type": "number"}, "b": {"type": "number"}},
        },
    },
    {
        "name": "slow",
        "inputSchema": {"type": "object"},
    },
    {
        "name": "fail",
        "inputSchema": {"type": "object"},
    },
    {
        "name": "count",
        "inputSchema": {"type": "object"},
    },
]


def _tool_result(name: str) -> dict[str, Any]:
    return {
        "content": [
            {"type": "text", "text": f"{name} ok"},
            {"type": "image", "data": "AAAA", "mimeType": "image/png"},
        ],
        "structuredContent": {"name": name},
        "isError": name == "fail",
        "futureField": {"kept": True},
    }


class FakeMcpServer:
    """In-process MCP server with JSON, SSE and legacy transport modes."""

    def __init__(self, behavior: str = "json") -> None:
        self.behavior = behavior
        self.requests: list[dict[str, Any]] = []
        self.lock = threading.Lock()
        self.session_id: str | None = None
        self.session_counter = 0
        self.expired_once = False
        self.cancel_seen = threading.Event()
        self.legacy_queue: queue.Queue[Any] = queue.Queue()
        self.legacy_stop = threading.Event()
        self.legacy_counter = 0
        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
        self.httpd.daemon_threads = True
        self.httpd.fake = self  # type: ignore[attr-defined]
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)

    @property
    def url(self) -> str:
        """Endpoint URL for the client."""
        host, port = self.httpd.server_address[:2]
        return f"http://{host}:{port}/mcp"

    def start(self) -> None:
        self.thread.start()

    def stop(self) -> None:
        self.legacy_stop.set()
        self.legacy_queue.put(None)
        self.httpd.shutdown()
        self.httpd.server_close()
        self.thread.join(timeout=2)

    def record(self, handler: BaseHTTPRequestHandler, body: bytes) -> None:
        try:
            parsed = json.loads(body) if body else None
        except json.JSONDecodeError:
            parsed = None
        entry = {
            "method": handler.command,
            "path": handler.path,
            "headers": {name.lower(): value for name, value in handler.headers.items()},
            "body": parsed,
        }
        with self.lock:
            self.requests.append(entry)

    def requests_for(self, method: str) -> list[dict[str, Any]]:
        with self.lock:
            return [entry for entry in self.requests if entry["method"] == method]

    # ── response helpers ──

    def respond_json(
        self,
        handler: BaseHTTPRequestHandler,
        payload: Any,
        *,
        status: int = 200,
        headers: dict[str, str] | None = None,
    ) -> None:
        body = json.dumps(payload).encode("utf-8")
        handler.send_response(status)
        handler.send_header("Content-Type", "application/json")
        handler.send_header("Content-Length", str(len(body)))
        handler.send_header("Connection", "close")
        for name, value in (headers or {}).items():
            handler.send_header(name, value)
        handler.end_headers()
        handler.wfile.write(body)
        handler.wfile.flush()

    def respond_empty(
        self,
        handler: BaseHTTPRequestHandler,
        status: int = 202,
    ) -> None:
        handler.send_response(status)
        handler.send_header("Content-Length", "0")
        handler.send_header("Connection", "close")
        handler.end_headers()
        handler.wfile.flush()

    def start_sse(
        self,
        handler: BaseHTTPRequestHandler,
        headers: dict[str, str] | None = None,
    ) -> None:
        handler.send_response(200)
        handler.send_header("Content-Type", "text/event-stream")
        handler.send_header("Cache-Control", "no-cache")
        handler.send_header("Connection", "close")
        for name, value in (headers or {}).items():
            handler.send_header(name, value)
        handler.end_headers()
        handler.wfile.flush()

    def sse_event(
        self,
        handler: BaseHTTPRequestHandler,
        data: str,
        *,
        event: str | None = None,
        event_id: str | None = None,
        retry: int | None = None,
    ) -> None:
        lines: list[str] = []
        if event is not None:
            lines.append(f"event: {event}")
        if event_id is not None:
            lines.append(f"id: {event_id}")
        if retry is not None:
            lines.append(f"retry: {retry}")
        for line in data.split("\n") if data else [""]:
            lines.append(f"data: {line}")
        lines.append("")
        handler.wfile.write(("\n".join(lines) + "\n").encode("utf-8"))
        handler.wfile.flush()

    def respond_sse_result(
        self,
        handler: BaseHTTPRequestHandler,
        request_id: Any,
        result: Any,
        *,
        notify: bool = False,
        close_early: bool = False,
        session_id: str | None = None,
        huge: bool = False,
    ) -> None:
        headers = {"MCP-Session-Id": session_id} if session_id else None
        self.start_sse(handler, headers)
        self.sse_event(handler, "", event_id="prime-1")
        if notify:
            self.sse_event(
                handler,
                json.dumps(
                    {
                        "jsonrpc": "2.0",
                        "method": "notifications/tools/list_changed",
                    }
                ),
                event_id="evt-list-changed",
            )
        if close_early:
            self.sse_event(handler, "", retry=1)
            return
        payload = {"jsonrpc": "2.0", "id": request_id, "result": result}
        if huge:
            payload["result"] = {"tools": [], "blob": "x" * 10000}
        self.sse_event(handler, json.dumps(payload), event_id="evt-response")

    # ── protocol handling ──

    def handle_mcp_post(self, handler: BaseHTTPRequestHandler, body: bytes) -> None:
        message = json.loads(body) if body else {}
        method = message.get("method")
        headers = {name.lower(): value for name, value in handler.headers.items()}
        if method == "notifications/cancelled":
            self.cancel_seen.set()
            self.respond_empty(handler)
            return
        if method == "initialize":
            self.handle_initialize(handler, message)
            return
        if self.session_id is not None:
            if headers.get("mcp-session-id") != self.session_id:
                self.respond_json(
                    handler,
                    {
                        "jsonrpc": "2.0",
                        "id": message.get("id"),
                        "error": {"code": -32600, "message": "missing session"},
                    },
                    status=400,
                )
                return
        expected_version = self.protocol_version
        if headers.get("mcp-protocol-version") != expected_version:
            self.respond_json(
                handler,
                {
                    "jsonrpc": "2.0",
                    "id": message.get("id"),
                    "error": {"code": -32600, "message": "missing version header"},
                },
                status=400,
            )
            return
        if method == "notifications/initialized":
            self.respond_empty(handler)
        elif method == "tools/list":
            self.handle_list_tools(handler, message)
        elif method == "tools/call":
            self.handle_call_tool(handler, message)
        else:
            self.respond_json(
                handler,
                {
                    "jsonrpc": "2.0",
                    "id": message.get("id"),
                    "error": {"code": -32601, "message": "method not found"},
                },
            )

    @property
    def protocol_version(self) -> str:
        if self.behavior == "older_version":
            return "2025-06-18"
        if self.behavior == "unsupported_version":
            return "1999-01-01"
        return "2025-11-25"

    def initialize_result(self) -> dict[str, Any]:
        capabilities: dict[str, Any] = {
            "tools": {"listChanged": True},
            "prompts": {"listChanged": True},
            "customCapability": {"kept": True},
        }
        if self.behavior == "no_tools":
            capabilities = {"logging": {}}
        return {
            "protocolVersion": self.protocol_version,
            "capabilities": capabilities,
            "serverInfo": {
                "name": "fake-mcp",
                "version": "1.0.0",
                "customInfo": "kept",
            },
            "instructions": "fake server",
            "customResult": {"kept": True},
        }

    def handle_initialize(
        self, handler: BaseHTTPRequestHandler, message: dict[str, Any]
    ) -> None:
        if self.behavior in ("legacy", "legacy_cross_origin"):
            self.respond_json(handler, {"error": "use legacy"}, status=405)
            return
        self.session_counter += 1
        self.session_id = f"session-{self.session_counter}"
        result = self.initialize_result()
        if self.behavior in ("sse",):
            self.respond_sse_result(
                handler,
                message.get("id"),
                result,
                session_id=self.session_id,
            )
        else:
            self.respond_json(
                handler,
                {"jsonrpc": "2.0", "id": message.get("id"), "result": result},
                headers={"MCP-Session-Id": self.session_id},
            )

    def handle_list_tools(
        self, handler: BaseHTTPRequestHandler, message: dict[str, Any]
    ) -> None:
        if self.behavior == "unauthorized":
            authorization = handler.headers.get("Authorization", "")
            self.respond_json(
                handler,
                {"error": "denied", "echo": authorization},
                status=401,
            )
            return
        if self.behavior == "session404" and not self.expired_once:
            self.expired_once = True
            self.session_id = None
            self.respond_json(
                handler,
                {
                    "jsonrpc": "2.0",
                    "id": message.get("id"),
                    "error": {"code": -32000, "message": "expired"},
                },
                status=404,
            )
            return
        params = message.get("params") or {}
        result = self.list_tools_result(params.get("cursor"))
        if self.behavior == "large":
            result["tools"][0]["description"] = "x" * 2000
        if self.behavior in ("sse", "list_changed", "close_early", "large_sse"):
            self.respond_sse_result(
                handler,
                message.get("id"),
                result,
                notify=self.behavior == "list_changed",
                close_early=self.behavior == "close_early",
                huge=self.behavior == "large_sse",
            )
            return
        self.respond_json(
            handler,
            {"jsonrpc": "2.0", "id": message.get("id"), "result": result},
        )

    def list_tools_result(self, cursor: str | None) -> dict[str, Any]:
        if self.behavior == "pagination":
            start = int(cursor or 0)
            page = TOOLS[start : start + 2]
            next_cursor = str(start + 2) if start + 2 < len(TOOLS) else None
            result: dict[str, Any] = {"tools": page}
            if next_cursor is not None:
                result["nextCursor"] = next_cursor
            return result
        if self.behavior == "pagination_infinite":
            start = int(cursor or 0)
            return {
                "tools": [TOOLS[0]],
                "nextCursor": str(start + 1),
                "customPage": True,
            }
        if self.behavior == "repeated_cursor":
            return {"tools": [TOOLS[0]], "nextCursor": "same"}
        return {"tools": TOOLS, "customList": {"kept": True}}

    def handle_call_tool(
        self, handler: BaseHTTPRequestHandler, message: dict[str, Any]
    ) -> None:
        params = message.get("params") or {}
        name = params.get("name", "")
        if name == "missing":
            self.respond_json(
                handler,
                {
                    "jsonrpc": "2.0",
                    "id": message.get("id"),
                    "error": {"code": -32602, "message": "unknown tool"},
                },
            )
            return
        if self.behavior == "timeout":
            time.sleep(0.8)
        self.respond_json(
            handler,
            {
                "jsonrpc": "2.0",
                "id": message.get("id"),
                "result": _tool_result(name),
            },
        )

    def handle_delete(self, handler: BaseHTTPRequestHandler) -> None:
        if self.behavior == "delete_405":
            self.respond_json(handler, {"error": "no delete"}, status=405)
            return
        self.respond_empty(handler, status=200)

    def handle_get(self, handler: BaseHTTPRequestHandler) -> None:
        if self.behavior in ("legacy", "legacy_cross_origin"):
            self.handle_legacy_get(handler)
            return
        self.respond_json(handler, {"error": "GET not supported"}, status=405)

    def handle_legacy_get(self, handler: BaseHTTPRequestHandler) -> None:
        self.start_sse(handler)
        if self.behavior == "legacy_cross_origin":
            self.sse_event(
                handler,
                "http://evil.example/messages",
                event="endpoint",
            )
            return
        self.sse_event(handler, "/messages", event="endpoint")
        while not self.legacy_stop.is_set():
            try:
                message = self.legacy_queue.get(timeout=0.05)
            except queue.Empty:
                continue
            if message is None:
                break
            self.legacy_counter += 1
            self.sse_event(
                handler,
                json.dumps(message),
                event_id=f"legacy-{self.legacy_counter}",
            )

    def handle_legacy_post(self, handler: BaseHTTPRequestHandler, body: bytes) -> None:
        message = json.loads(body) if body else {}
        method = message.get("method")
        if method == "initialize":
            result = {
                "protocolVersion": LEGACY_PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": True}},
                "serverInfo": {"name": "legacy", "version": "1.0.0"},
            }
            self.legacy_queue.put(
                {
                    "jsonrpc": "2.0",
                    "id": message.get("id"),
                    "result": result,
                }
            )
            self.respond_empty(handler)
        elif method == "notifications/initialized":
            self.respond_empty(handler)
        elif method == "tools/list":
            self.legacy_queue.put(
                {
                    "jsonrpc": "2.0",
                    "id": message.get("id"),
                    "result": {"tools": TOOLS},
                }
            )
            self.respond_empty(handler)
        elif method == "tools/call":
            name = (message.get("params") or {}).get("name", "")
            self.legacy_queue.put(
                {
                    "jsonrpc": "2.0",
                    "id": message.get("id"),
                    "result": _tool_result(name),
                }
            )
            self.respond_empty(handler)
        else:
            self.respond_json(
                handler,
                {"error": "method not found"},
                status=400,
            )


class _Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *args: Any) -> None:
        pass

    @property
    def fake(self) -> FakeMcpServer:
        return self.server.fake  # type: ignore[attr-defined]

    def _read_body(self) -> bytes:
        length = int(self.headers.get("Content-Length") or 0)
        return self.rfile.read(length) if length else b""

    def do_POST(self) -> None:
        body = self._read_body()
        self.fake.record(self, body)
        try:
            if self.path == "/messages":
                self.fake.handle_legacy_post(self, body)
            else:
                self.fake.handle_mcp_post(self, body)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def do_GET(self) -> None:
        self.fake.record(self, b"")
        try:
            self.fake.handle_get(self)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def do_DELETE(self) -> None:
        self.fake.record(self, b"")
        try:
            self.fake.handle_delete(self)
        except (BrokenPipeError, ConnectionResetError):
            pass


@pytest.fixture
def server_factory():
    """Start fake servers and stop them after the test."""
    servers: list[FakeMcpServer] = []

    def make(behavior: str = "json") -> FakeMcpServer:
        server = FakeMcpServer(behavior)
        server.start()
        servers.append(server)
        return server

    yield make
    for server in servers:
        server.stop()


# ── Type tests ──


class TestTypes:
    def test_tool_round_trip_keeps_unknown_fields(self):
        raw = TOOLS[0]
        tool = MCPTool.from_dict(raw)
        assert tool.name == "echo"
        assert tool.title == "Echo"
        assert tool.description == "Echo text back"
        assert tool.input_schema["type"] == "object"
        assert tool.output_schema == {"type": "object"}
        assert tool.annotations == {"readOnlyHint": True}
        assert tool.extra["icons"] == [{"src": "https://example.test/icon.png"}]
        assert tool.extra["execution"] == {"taskSupport": "optional"}
        assert tool.to_dict() == raw

    def test_tool_requires_a_name(self):
        with pytest.raises(MCPProtocolError):
            MCPTool.from_dict({"description": "no name"})

    def test_content_block_round_trip(self):
        raw = {"type": "image", "data": "AAAA", "mimeType": "image/png", "x": 1}
        block = ContentBlock.from_dict(raw)
        assert block.type == "image"
        assert block.data == "AAAA"
        assert block.mime_type == "image/png"
        assert block.extra == {"x": 1}
        assert block.to_dict() == raw

    def test_call_tool_result_round_trip(self):
        raw = _tool_result("echo")
        result = CallToolResult.from_dict(raw)
        assert result.text == "echo ok"
        assert result.structured_content == {"name": "echo"}
        assert result.is_error is False
        assert result.extra["futureField"] == {"kept": True}
        assert result.to_dict() == raw

    def test_call_tool_result_is_error(self):
        result = CallToolResult.from_dict(_tool_result("fail"))
        assert result.is_error is True

    def test_initialize_result_keeps_unknown_fields(self):
        raw = {
            "protocolVersion": LATEST_PROTOCOL_VERSION,
            "capabilities": {"tools": {"listChanged": True}, "custom": {}},
            "serverInfo": {"name": "s", "version": "1", "extraInfo": 1},
            "instructions": "hello",
            "customResult": {"kept": True},
        }
        result = InitializeResult.from_dict(raw)
        assert result.protocol_version == LATEST_PROTOCOL_VERSION
        assert result.capabilities.tools == {"listChanged": True}
        assert result.capabilities.extra == {"custom": {}}
        assert result.server_info is not None
        assert result.server_info.extra == {"extraInfo": 1}
        assert result.extra["customResult"] == {"kept": True}
        assert result.to_dict() == raw

    def test_list_tools_result_keeps_unknown_fields(self):
        raw = {"tools": [TOOLS[0]], "nextCursor": "n", "custom": True}
        result = ListToolsResult.from_dict(raw)
        assert result.next_cursor == "n"
        assert result.extra == {"custom": True}
        assert result.to_dict() == raw

    def test_capabilities_round_trip(self):
        client = ClientCapabilities(roots={"listChanged": True}, extra={"x": 1})
        assert client.to_dict() == {"roots": {"listChanged": True}, "x": 1}
        server = ServerCapabilities(tools={"listChanged": True}, extra={"y": 2})
        assert server.supports_tools is True
        assert server.to_dict() == {"tools": {"listChanged": True}, "y": 2}
        assert ServerCapabilities().supports_tools is False

    def test_implementation_round_trip(self):
        raw = {"name": "n", "version": "1", "websiteUrl": "https://x", "z": 3}
        info = Implementation.from_dict(raw)
        assert info.website_url == "https://x"
        assert info.extra == {"z": 3}
        assert info.to_dict() == raw

    def test_protocol_constants(self):
        assert LATEST_PROTOCOL_VERSION == "2026-07-28"
        assert LEGACY_PROTOCOL_VERSION in SUPPORTED_PROTOCOL_VERSIONS
        assert DEFAULT_MAX_PAGINATION_ROUNDS > 0


class TestClientCapabilityGuard:
    def test_default_capabilities_are_empty(self):
        assert ClientCapabilities().to_dict() == {}

    @pytest.mark.parametrize("field", ["roots", "sampling", "elicitation"])
    def test_capability_without_handler_is_rejected(self, field):
        capabilities = ClientCapabilities(**{field: {}})
        with pytest.raises(ValueError, match=field):
            MCPClient("https://example.test/mcp", capabilities=capabilities)

    def test_unknown_capabilities_still_allowed(self):
        capabilities = ClientCapabilities(extra={"x-experimental": {}})
        client = MCPClient("https://example.test/mcp", capabilities=capabilities)
        assert client._capabilities.to_dict() == {"x-experimental": {}}


class TestRedaction:
    def test_redact_url_removes_userinfo(self):
        url = "https://user:secret@example.test/mcp?x=1"
        redacted = redact_url(url)
        assert "secret" not in redacted
        assert "user" not in redacted
        assert redacted == "https://example.test/mcp?x=1"

    def test_redact_url_without_userinfo_is_unchanged(self):
        url = "https://example.test/mcp"
        assert redact_url(url) == url

    def test_redact_headers_masks_credentials(self):
        headers = {
            "Authorization": "Bearer secret",
            "X-Api-Key": "key",
            "Cookie": "a=b",
            "Accept": "application/json",
        }
        redacted = redact_headers(headers)
        assert redacted["Authorization"] == "<redacted>"
        assert redacted["X-Api-Key"] == "<redacted>"
        assert redacted["Cookie"] == "<redacted>"
        assert redacted["Accept"] == "application/json"

    def test_client_repr_does_not_leak_credentials(self):
        client = MCPClient(
            "https://user:secret@example.test/mcp",
            headers={"Authorization": "Bearer token-value"},
        )
        rendered = repr(client)
        assert "secret" not in rendered
        assert "token-value" not in rendered
        assert "user" not in rendered
        assert "token-value" not in repr(client._transport)

    def test_http_error_scrubs_body_and_url(self):
        error = MCPHTTPError(
            401,
            "https://user:secret@example.test/mcp",
            body="Bearer token-value",
        )
        assert "secret" not in str(error)
        assert "token-value" not in str(error)


# ── Transport and client tests ──


class TestJsonTransport:
    def test_initialize_list_and_call(self, server_factory):
        server = server_factory("json")

        async def body():
            async with MCPClient(server.url) as client:
                tools = await client.list_tools()
                result = await client.call_tool("echo", {"text": "hi"})
                return client, tools, result

        client, tools, result = run(body())
        assert [tool.name for tool in tools] == [tool["name"] for tool in TOOLS]
        assert tools[0].extra["icons"] == TOOLS[0]["icons"]
        assert result.text == "echo ok"
        assert result.structured_content == {"name": "echo"}
        assert client.initialize_result is not None
        assert client.initialize_result.extra["customResult"] == {"kept": True}
        assert client.tools_changed is False

        initialize = [
            entry
            for entry in server.requests_for("POST")
            if (entry["body"] or {}).get("method") == "initialize"
        ][0]
        assert "mcp-session-id" not in initialize["headers"]
        assert "mcp-protocol-version" not in initialize["headers"]
        assert initialize["headers"]["accept"] == (
            "application/json, text/event-stream"
        )

        list_request = [
            entry
            for entry in server.requests_for("POST")
            if (entry["body"] or {}).get("method") == "tools/list"
        ][0]
        assert list_request["headers"]["mcp-session-id"] == "session-1"
        assert list_request["headers"]["mcp-protocol-version"] == "2025-11-25"

    def test_close_sends_delete(self, server_factory):
        server = server_factory("json")

        async def body():
            async with MCPClient(server.url) as client:
                await client.list_tools()

        run(body())
        assert server.requests_for("DELETE")

    def test_close_reaps_reply_tasks_before_closing_the_client(self):
        class Client:
            def __init__(self, reply_started, reply_finished):
                self.reply_started = reply_started
                self.reply_finished = reply_finished

            async def request(self, *args, **kwargs):
                self.reply_started.set()
                try:
                    await asyncio.Future()
                finally:
                    self.reply_finished.set()

            async def aclose(self):
                assert self.reply_finished.is_set(), (
                    "HTTP client closed before the reply task finished"
                )

        async def body():
            reply_started = asyncio.Event()
            reply_finished = asyncio.Event()
            transport = StreamableHTTPTransport("https://example.test/mcp")
            transport._client = Client(reply_started, reply_finished)
            transport._dispatch_incoming(
                {"jsonrpc": "2.0", "id": "ping-1", "method": "ping"}
            )
            await asyncio.wait_for(reply_started.wait(), timeout=1)

            await transport.close()

            assert reply_finished.is_set()
            assert transport._background == set()

        run(body())

    def test_delete_405_is_not_an_error(self, server_factory):
        server = server_factory("delete_405")

        async def body():
            async with MCPClient(server.url) as client:
                await client.list_tools()

        run(body())
        assert server.requests_for("DELETE")

    def test_older_version_is_accepted_and_sent_back(self, server_factory):
        server = server_factory("older_version")

        async def body():
            async with MCPClient(server.url) as client:
                await client.list_tools()
                return client.protocol_version

        assert run(body()) == "2025-06-18"
        list_request = [
            entry
            for entry in server.requests_for("POST")
            if (entry["body"] or {}).get("method") == "tools/list"
        ][0]
        assert list_request["headers"]["mcp-protocol-version"] == "2025-06-18"

    def test_unsupported_version_fails_clearly(self, server_factory):
        server = server_factory("unsupported_version")

        async def body():
            async with MCPClient(server.url):
                pass

        with pytest.raises(MCPUnsupportedVersionError) as excinfo:
            run(body())
        assert "1999-01-01" in str(excinfo.value)
        assert "2025-11-25" in str(excinfo.value)

    def test_missing_tools_capability_fails(self, server_factory):
        server = server_factory("no_tools")

        async def body():
            async with MCPClient(server.url) as client:
                await client.list_tools()

        with pytest.raises(MCPCapabilityError):
            run(body())

    def test_json_rpc_error_is_not_an_http_error(self, server_factory):
        server = server_factory("json")

        async def body():
            async with MCPClient(server.url) as client:
                await client.call_tool("missing")

        with pytest.raises(MCPJSONRPCError) as excinfo:
            run(body())
        assert excinfo.value.code == -32602
        assert "unknown tool" in str(excinfo.value)


class TestPagination:
    def test_follows_next_cursor(self, server_factory):
        server = server_factory("pagination")

        async def body():
            async with MCPClient(server.url) as client:
                return await client.list_tools()

        tools = run(body())
        assert [tool.name for tool in tools] == [tool["name"] for tool in TOOLS]
        list_requests = [
            entry
            for entry in server.requests_for("POST")
            if (entry["body"] or {}).get("method") == "tools/list"
        ]
        assert len(list_requests) == 3

    def test_pagination_limit_stops_a_hostile_server(self, server_factory):
        server = server_factory("pagination_infinite")

        async def body():
            async with MCPClient(server.url, max_pagination_rounds=3) as client:
                await client.list_tools()

        with pytest.raises(MCPProtocolError) as excinfo:
            run(body())
        assert "pagination limit" in str(excinfo.value)

    def test_repeated_cursor_is_rejected(self, server_factory):
        server = server_factory("repeated_cursor")

        async def body():
            async with MCPClient(server.url) as client:
                await client.list_tools()

        with pytest.raises(MCPProtocolError) as excinfo:
            run(body())
        assert "repeated cursor" in str(excinfo.value)

    def test_single_page_helper(self, server_factory):
        server = server_factory("pagination")

        async def body():
            async with MCPClient(server.url) as client:
                return await client.list_tools_page()

        page = run(body())
        assert len(page.tools) == 2
        assert page.next_cursor == "2"


class TestSseTransport:
    def test_initialize_and_list_over_sse(self, server_factory):
        server = server_factory("sse")

        async def body():
            async with MCPClient(server.url) as client:
                return await client.list_tools()

        tools = run(body())
        assert [tool.name for tool in tools] == [tool["name"] for tool in TOOLS]

    def test_list_changed_sets_flag_and_calls_back(self, server_factory):
        server = server_factory("list_changed")
        calls: list[str] = []

        async def body():
            async with MCPClient(
                server.url, on_tools_changed=lambda: calls.append("changed")
            ) as client:
                await client.list_tools()
                return client.tools_changed

        assert run(body()) is True
        assert calls == ["changed"]

    def test_early_close_surfaces_a_transport_error(self, server_factory):
        server = server_factory("close_early")

        async def body():
            async with MCPClient(server.url) as client:
                await client.list_tools()

        with pytest.raises(MCPTransportError):
            run(body())

    def test_sse_size_cap(self, server_factory):
        server = server_factory("large_sse")

        async def body():
            async with MCPClient(server.url, max_response_size=500) as client:
                await client.list_tools()

        with pytest.raises(MCPResponseTooLargeError):
            run(body())

    def test_json_size_cap(self, server_factory):
        server = server_factory("large")

        async def body():
            async with MCPClient(server.url, max_response_size=500) as client:
                await client.list_tools()

        with pytest.raises(MCPResponseTooLargeError):
            run(body())


class TestSessionRecovery:
    def test_404_starts_a_new_session(self, server_factory):
        server = server_factory("session404")

        async def body():
            async with MCPClient(server.url) as client:
                tools = await client.list_tools()
                return client, tools

        client, tools = run(body())
        assert [tool.name for tool in tools] == [tool["name"] for tool in TOOLS]
        initialize_requests = [
            entry
            for entry in server.requests_for("POST")
            if (entry["body"] or {}).get("method") == "initialize"
        ]
        assert len(initialize_requests) == 2
        assert client.session_id == "session-2"


class TestLegacyTransport:
    def test_legacy_http_sse_fallback(self, server_factory):
        server = server_factory("legacy")

        async def body():
            async with MCPClient(server.url) as client:
                tools = await client.list_tools()
                result = await client.call_tool("echo", {"text": "hi"})
                return client, tools, result

        client, tools, result = run(body())
        assert client.protocol_version == LEGACY_PROTOCOL_VERSION
        assert [tool.name for tool in tools] == [tool["name"] for tool in TOOLS]
        assert result.text == "echo ok"
        assert server.requests_for("GET")
        assert any(
            entry["path"] == "/messages" for entry in server.requests_for("POST")
        )

    def test_legacy_endpoint_origin_is_checked(self, server_factory):
        server = server_factory("legacy_cross_origin")

        async def body():
            async with MCPClient(server.url):
                pass

        with pytest.raises(MCPProtocolError) as excinfo:
            run(body())
        assert "different origin" in str(excinfo.value)


class TestSecurity:
    def test_http_error_does_not_leak_authorization(self, server_factory):
        server = server_factory("unauthorized")
        token = "Bearer top-secret-token"

        async def body():
            async with MCPClient(
                server.url, headers={"Authorization": token}
            ) as client:
                await client.list_tools()

        with pytest.raises(MCPHTTPError) as excinfo:
            run(body())
        error = excinfo.value
        assert error.status_code == 401
        assert token not in str(error)
        assert token not in repr(error)
        assert token not in error.body

    def test_url_userinfo_becomes_basic_auth_and_is_redacted(self, server_factory):
        server = server_factory("json")
        url = server.url.replace("http://", "http://user:secret@")

        async def body():
            async with MCPClient(url) as client:
                await client.list_tools()
                return repr(client)

        rendered = run(body())
        assert "secret" not in rendered
        initialize = server.requests_for("POST")[0]
        assert initialize["headers"]["authorization"].startswith("Basic ")

    def test_timeout_sends_cancellation(self, server_factory):
        server = server_factory("timeout")

        async def body():
            async with MCPClient(server.url, timeout=0.3, io_timeout=2.0) as client:
                await client.call_tool("slow")

        with pytest.raises(MCPTimeoutError):
            run(body())
        assert server.cancel_seen.wait(2)
        cancelled = [
            entry
            for entry in server.requests_for("POST")
            if (entry["body"] or {}).get("method") == "notifications/cancelled"
        ]
        assert cancelled
        assert cancelled[0]["body"]["params"]["reason"] == "timeout"


class TestCorrectnessAgainstOfficialSdk:
    """Compare tolerant parsing with the official ``mcp`` Python SDK."""

    def test_parses_like_official_sdk(self):
        repo_root = Path(__file__).resolve().parent.parent
        module_path = Path(__file__).resolve().parent / "mcp.py"
        raw_tool_json = json.dumps(TOOLS[0])
        raw_result_json = json.dumps(_tool_result("echo"))
        raw_init_json = json.dumps(
            {
                "protocolVersion": LATEST_PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": True}},
                "serverInfo": {"name": "s", "version": "1"},
                "instructions": "hi",
            }
        )
        script = f"""
import importlib.util
import json

try:
    from mcp import types
except ImportError:
    print("NO_SDK")
    raise SystemExit(0)

spec = importlib.util.spec_from_file_location("zerodep_mcp", {str(module_path)!r})
mod = importlib.util.module_from_spec(spec)
import sys as _sys
_sys.modules["zerodep_mcp"] = mod
spec.loader.exec_module(mod)

raw_tool = json.loads({raw_tool_json!r})
official_tool = types.Tool.model_validate(raw_tool)
ours_tool = mod.MCPTool.from_dict(raw_tool)
assert official_tool.name == ours_tool.name
assert official_tool.title == ours_tool.title
assert official_tool.description == ours_tool.description
assert official_tool.input_schema == ours_tool.input_schema
assert official_tool.output_schema == ours_tool.output_schema
assert (
    official_tool.annotations.model_dump(by_alias=True, exclude_none=True)
    == ours_tool.annotations
)
assert [
    icon.model_dump(by_alias=True, exclude_none=True)
    for icon in official_tool.icons
] == ours_tool.extra["icons"]

raw_result = json.loads({raw_result_json!r})
official_result = types.CallToolResult.model_validate(raw_result)
ours_result = mod.CallToolResult.from_dict(raw_result)
assert official_result.is_error == ours_result.is_error
assert official_result.structured_content == ours_result.structured_content
assert [block.type for block in official_result.content] == [
    block.type for block in ours_result.content
]

raw_init = json.loads({raw_init_json!r})
official_init = types.InitializeResult.model_validate(raw_init)
ours_init = mod.InitializeResult.from_dict(raw_init)
assert official_init.protocol_version == ours_init.protocol_version
assert official_init.instructions == ours_init.instructions
print("ok")
"""
        result = subprocess.run(
            [sys.executable, "-c", script],
            cwd=repo_root,
            capture_output=True,
            text=True,
            timeout=60,
        )
        if "NO_SDK" in result.stdout:
            pytest.skip("official mcp SDK is not installed")
        assert result.returncode == 0, result.stderr
        assert "ok" in result.stdout

    def test_streamable_transport_is_constructible(self):
        transport = StreamableHTTPTransport(
            "https://example.test/mcp",
            headers={"Authorization": "Bearer secret"},
            allow_legacy=False,
        )
        assert "secret" not in repr(transport)
        assert transport.redacted_url == "https://example.test/mcp"
