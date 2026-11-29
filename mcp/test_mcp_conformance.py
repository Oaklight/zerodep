"""Conformance tests for the zerodep MCP Phase-1 client.

The suite has two parts:

* Rule ids such as ``MCP-JSONRPC-REQUEST`` and ``MCP-TRANSPORT-POST-ONCE``
  name the specification rule that each test enforces.
* SDK tests compare the module with the official ``mcp`` Python SDK.  The
  SDK tests use real SDK models, transports, and client constructors; they do
  not replace the SDK with a stub.

Transport tests use an in-process HTTP server.  Its scenarios are local to
this file so the tests do not depend on private helpers in the existing
correctness suite.
"""

from __future__ import annotations

import asyncio
import importlib.util
import json
import logging
import queue
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Mapping

import pytest

_THIS_DIR = Path(__file__).resolve().parent
_REPO_ROOT = _THIS_DIR.parent


def _load_zerodep_mcp():
    """Load ``mcp/mcp.py`` under a private name so ``mcp`` stays free."""
    spec = importlib.util.spec_from_file_location(
        "zerodep_mcp_conformance", _THIS_DIR / "mcp.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


zd = _load_zerodep_mcp()
import jsonrpc as zd_jsonrpc  # noqa: E402  (path is prepared by zd's loader)


@pytest.fixture(scope="module")
def sdk():
    """Return the official SDK while keeping the local ``mcp`` shadow out."""
    saved_path = sys.path[:]
    saved_modules = {
        name: module
        for name, module in sys.modules.items()
        if name == "mcp" or name.startswith("mcp.")
    }
    sys.path = [
        path
        for path in sys.path
        if Path(path or ".").resolve() not in (_THIS_DIR, _REPO_ROOT)
    ]
    for name in list(sys.modules):
        if name == "mcp" or name.startswith("mcp."):
            sys.modules.pop(name, None)
    try:
        package = pytest.importorskip("mcp")
        types_module = pytest.importorskip("mcp.types")
        transport_module = pytest.importorskip("mcp.client.streamable_http")
    finally:
        sys.path[:] = saved_path
        for name in list(sys.modules):
            if name == "mcp" or name.startswith("mcp."):
                sys.modules.pop(name, None)
        sys.modules.update(saved_modules)
    return SimpleNamespace(
        package=package,
        types=types_module,
        transport=transport_module.StreamableHTTPTransport,
    )


def run(coro):
    """Run an async test body on a fresh event loop."""
    return asyncio.run(coro)


# ── Test data ──


TOOL = {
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
    "icons": [{"src": "https://example.test/icon.png", "mimeType": "image/png"}],
    "execution": {"taskSupport": "optional"},
    "futureToolField": {"kept": True},
}

TOOLS = [
    TOOL,
    {"name": "add", "inputSchema": {"type": "object"}},
    {"name": "fail", "inputSchema": {"type": "object"}},
    {"name": "missing", "inputSchema": {"type": "object"}},
    {"name": "echo2", "inputSchema": {"type": "object"}},
]


def _tool_result(name: str) -> dict[str, Any]:
    if name == "fail":
        return {
            "content": [
                {"type": "text", "text": "tool failed", "futureContentField": 1}
            ],
            "structuredContent": {"ok": False},
            "isError": True,
            "futureResultField": {"kept": True},
        }
    return {
        "content": [
            {"type": "text", "text": f"{name} ok"},
            {"type": "image", "data": "AAAA", "mimeType": "image/png"},
        ],
        "structuredContent": {"name": name},
        "isError": False,
        "futureResultField": {"kept": True},
    }


# ── In-process fake server ──


class ConformanceServer:
    """Configurable MCP server for transport conformance tests."""

    LEGACY_SCENARIOS = {
        "legacy",
        "legacy_cross_origin",
        "fallback_400",
        "fallback_404",
        "fallback_405",
    }

    def __init__(self, scenario: str = "json") -> None:
        self.scenario = scenario
        self.requests: list[dict[str, Any]] = []
        self.lock = threading.Lock()
        self.session_id: str | None = None
        self.session_counter = 0
        self.protocol_version = "2025-11-25"
        self.last_tools_list_id: Any = None
        self.last_tools_list_request_id: Any = None
        self.tools_list_calls = 0
        self.cursors: list[str | None] = []
        self.initialize_status = 0
        self.notification_status = 0
        self.delete_status = 0
        self.resume_header: str | None = None
        self.legacy_queue: queue.Queue[Any] = queue.Queue()
        self.legacy_stop = threading.Event()
        self.legacy_counter = 0
        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
        self.httpd.daemon_threads = True
        self.httpd.fake = self  # type: ignore[attr-defined]
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)

    @property
    def url(self) -> str:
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

    def posts_to(self, path: str) -> list[dict[str, Any]]:
        return [entry for entry in self.requests_for("POST") if entry["path"] == path]

    # ── response helpers ──

    def respond_json(
        self,
        handler: BaseHTTPRequestHandler,
        payload: Any,
        *,
        status: int = 200,
        headers: Mapping[str, str] | None = None,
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
        handler.close_connection = True

    def respond_empty(self, handler: BaseHTTPRequestHandler, status: int = 202) -> None:
        handler.send_response(status)
        handler.send_header("Content-Length", "0")
        handler.send_header("Connection", "close")
        handler.end_headers()
        handler.wfile.flush()
        handler.close_connection = True

    def start_sse(
        self,
        handler: BaseHTTPRequestHandler,
        headers: Mapping[str, str] | None = None,
    ) -> None:
        handler.send_response(200)
        handler.send_header("Content-Type", "text/event-stream")
        handler.send_header("Cache-Control", "no-cache")
        handler.send_header("Connection", "close")
        for name, value in (headers or {}).items():
            handler.send_header(name, value)
        handler.end_headers()
        handler.wfile.flush()
        handler.close_connection = True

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
        handler.wfile.write(("\n".join(lines) + "\n\n").encode("utf-8"))
        handler.wfile.flush()

    # ── MCP protocol ──

    def handle_mcp_post(self, handler: BaseHTTPRequestHandler, body: bytes) -> None:
        message = json.loads(body) if body else {}
        method = message.get("method")
        headers = {name.lower(): value for name, value in handler.headers.items()}

        fallback_status = self._fallback_status()
        if fallback_status is not None:
            self.initialize_status = fallback_status
            self.respond_json(handler, {"error": "use legacy"}, status=fallback_status)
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
        if headers.get("mcp-protocol-version") != self.protocol_version:
            self.respond_json(
                handler,
                {
                    "jsonrpc": "2.0",
                    "id": message.get("id"),
                    "error": {"code": -32600, "message": "missing version"},
                },
                status=400,
            )
            return

        if method == "notifications/initialized":
            self.notification_status = 202
            self.respond_empty(handler, status=202)
        elif method == "notifications/cancelled":
            self.respond_empty(handler, status=202)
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

    def _fallback_status(self) -> int | None:
        if self.scenario == "fallback_400":
            return 400
        if self.scenario == "fallback_404":
            return 404
        if self.scenario == "fallback_405":
            return 405
        if self.scenario == "fallback_500":
            return 500
        if self.scenario == "legacy_cross_origin":
            return 405
        if self.scenario == "legacy":
            return 405
        return None

    def initialize_result(self) -> dict[str, Any]:
        return {
            "protocolVersion": self.protocol_version,
            "capabilities": {
                "tools": {"listChanged": True},
                "prompts": {"listChanged": True},
                "customCapability": {"kept": True},
            },
            "serverInfo": {
                "name": "conformance-server",
                "version": "1.0.0",
                "customInfo": {"kept": True},
            },
            "instructions": "conformance server",
            "customResult": {"kept": True},
        }

    def handle_initialize(
        self, handler: BaseHTTPRequestHandler, message: dict[str, Any]
    ) -> None:
        self.session_counter += 1
        self.session_id = f"session-{self.session_counter}"
        self.initialize_status = 200
        result = self.initialize_result()
        self.respond_json(
            handler,
            {"jsonrpc": "2.0", "id": message.get("id"), "result": result},
            headers={"MCP-Session-Id": self.session_id},
        )

    def handle_list_tools(
        self, handler: BaseHTTPRequestHandler, message: dict[str, Any]
    ) -> None:
        request_id = message.get("id")
        params = message.get("params") or {}
        cursor = params.get("cursor")
        self.last_tools_list_id = request_id
        self.last_tools_list_request_id = request_id
        self.tools_list_calls += 1
        self.cursors.append(cursor)

        if self.scenario == "unauthorized":
            self.respond_json(
                handler,
                {
                    "error": "denied",
                    "echo": {
                        "authorization": handler.headers.get("Authorization", ""),
                        "api_key": handler.headers.get("X-Api-Key", ""),
                    },
                },
                status=401,
            )
            return
        if self.scenario == "list_405":
            self.respond_json(handler, {"error": "no list"}, status=405)
            return
        if self.scenario == "jsonrpc_error_echo":
            token = handler.headers.get("Authorization", "")
            self.respond_json(
                handler,
                {
                    "jsonrpc": "2.0",
                    "id": request_id,
                    "error": {
                        "code": -32000,
                        "message": f"server rejected {token}",
                    },
                },
            )
            return
        if self.scenario == "json_wrong_id":
            self.respond_json(
                handler,
                {
                    "jsonrpc": "2.0",
                    "id": f"unrelated-{request_id}",
                    "result": {"tools": TOOLS},
                },
            )
            return
        if self.scenario == "large_json":
            result = {"tools": TOOLS, "blob": "x" * 4000}
            self.respond_json(
                handler, {"jsonrpc": "2.0", "id": request_id, "result": result}
            )
            return
        if self.scenario in ("sse_notify", "sse_unrelated", "sse_retry"):
            self.respond_sse_list(handler, request_id)
            return
        if self.scenario == "sse_close_no_id":
            self.start_sse(handler)
            self.sse_event(handler, "")
            return
        if self.scenario == "large_sse":
            self.start_sse(handler)
            self.sse_event(handler, "", event_id="prime-1")
            self.sse_event(
                handler,
                json.dumps(
                    {
                        "jsonrpc": "2.0",
                        "id": "large",
                        "result": {"tools": [], "blob": "x" * 4000},
                    }
                ),
                event_id="large-1",
            )
            return

        result = self.list_tools_result(cursor)
        self.respond_json(
            handler,
            {"jsonrpc": "2.0", "id": request_id, "result": result},
        )

    def respond_sse_list(
        self, handler: BaseHTTPRequestHandler, request_id: Any
    ) -> None:
        self.start_sse(handler)
        self.sse_event(handler, "", event_id="prime-1")
        if self.scenario == "sse_notify":
            self.sse_event(
                handler,
                json.dumps(
                    {
                        "jsonrpc": "2.0",
                        "method": "notifications/tools/list_changed",
                    }
                ),
                event_id="notify-1",
            )
        if self.scenario == "sse_unrelated":
            self.sse_event(
                handler,
                json.dumps(
                    {
                        "jsonrpc": "2.0",
                        "id": f"unrelated-{request_id}",
                        "result": {"tools": []},
                    }
                ),
                event_id="unrelated-1",
            )
        if self.scenario == "sse_retry":
            self.sse_event(handler, "", retry=300)
            return
        self.sse_event(
            handler,
            json.dumps(
                {
                    "jsonrpc": "2.0",
                    "id": request_id,
                    "result": {"tools": TOOLS},
                }
            ),
            event_id="response-1",
        )

    def list_tools_result(self, cursor: str | None) -> dict[str, Any]:
        if self.scenario == "pagination":
            start = int(cursor or 0)
            page = TOOLS[start : start + 2]
            next_cursor = str(start + 2) if start + 2 < len(TOOLS) else None
            result: dict[str, Any] = {"tools": page}
            if next_cursor is not None:
                result["nextCursor"] = next_cursor
            return result
        if self.scenario == "pagination_repeat":
            return {"tools": [TOOL], "nextCursor": "same"}
        if self.scenario == "pagination_infinite":
            return {
                "tools": [TOOL],
                "nextCursor": f"page-{self.tools_list_calls}",
            }
        return {"tools": TOOLS}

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
        self.respond_json(
            handler,
            {
                "jsonrpc": "2.0",
                "id": message.get("id"),
                "result": _tool_result(name),
            },
        )

    def handle_delete(self, handler: BaseHTTPRequestHandler) -> None:
        if self.scenario == "delete_405":
            self.delete_status = 405
            self.respond_json(handler, {"error": "no delete"}, status=405)
            return
        self.delete_status = 200
        self.respond_empty(handler, status=200)

    def handle_get(self, handler: BaseHTTPRequestHandler) -> None:
        if self.scenario in self.LEGACY_SCENARIOS:
            self.handle_legacy_get(handler)
            return
        if self.scenario == "sse_retry":
            last_event_id = handler.headers.get("Last-Event-ID")
            self.resume_header = last_event_id
            if not last_event_id:
                self.respond_json(handler, {"error": "no resume"}, status=405)
                return
            self.start_sse(handler)
            self.sse_event(
                handler,
                json.dumps(
                    {
                        "jsonrpc": "2.0",
                        "id": self.last_tools_list_request_id,
                        "result": {"tools": TOOLS},
                    }
                ),
                event_id="resume-1",
            )
            return
        self.respond_json(handler, {"error": "GET not supported"}, status=405)

    def handle_legacy_get(self, handler: BaseHTTPRequestHandler) -> None:
        self.start_sse(handler)
        endpoint = (
            "http://evil.example/messages"
            if self.scenario == "legacy_cross_origin"
            else "/messages"
        )
        self.sse_event(handler, endpoint, event="endpoint")
        if self.scenario == "legacy_cross_origin":
            return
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
            self.legacy_queue.put(
                {
                    "jsonrpc": "2.0",
                    "id": message.get("id"),
                    "result": {
                        "protocolVersion": zd.LEGACY_PROTOCOL_VERSION,
                        "capabilities": {"tools": {"listChanged": True}},
                        "serverInfo": {"name": "legacy", "version": "1.0.0"},
                    },
                }
            )
            self.respond_empty(handler, status=202)
        elif method == "notifications/initialized":
            self.notification_status = 202
            self.respond_empty(handler, status=202)
        elif method == "tools/list":
            self.legacy_queue.put(
                {
                    "jsonrpc": "2.0",
                    "id": message.get("id"),
                    "result": {"tools": TOOLS},
                }
            )
            self.respond_empty(handler, status=202)
        elif method == "tools/call":
            params = message.get("params") or {}
            self.legacy_queue.put(
                {
                    "jsonrpc": "2.0",
                    "id": message.get("id"),
                    "result": _tool_result(params.get("name", "")),
                }
            )
            self.respond_empty(handler, status=202)
        else:
            self.respond_json(handler, {"error": "method not found"}, status=400)


class _Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *args: Any) -> None:
        pass

    @property
    def fake(self) -> ConformanceServer:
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
    servers: list[ConformanceServer] = []

    def make(scenario: str = "json") -> ConformanceServer:
        server = ConformanceServer(scenario)
        server.start()
        servers.append(server)
        return server

    yield make
    for server in servers:
        server.stop()


def _client(server: ConformanceServer, **kwargs: Any) -> zd.MCPClient:
    kwargs.setdefault("timeout", 5.0)
    kwargs.setdefault("io_timeout", 5.0)
    kwargs.setdefault("protocol_version", "2025-11-25")
    return zd.MCPClient(server.url, **kwargs)


# ── JSON-RPC envelope rules ──


@pytest.mark.parametrize(
    "message, required, forbidden",
    [
        pytest.param(
            zd_jsonrpc.JSONRPCRequest(method="tools/list", params={}, id=7).to_dict(),
            {
                "jsonrpc": "2.0",
                "id": 7,
                "method": "tools/list",
                "params": {},
            },
            {"result", "error"},
            id="MCP-JSONRPC-REQUEST",
        ),
        pytest.param(
            zd_jsonrpc.JSONRPCRequest(method="notifications/initialized").to_dict(),
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"id", "result", "error"},
            id="MCP-JSONRPC-NOTIFICATION",
        ),
        pytest.param(
            zd_jsonrpc.JSONRPCResponse(id=7, result={"ok": True}).to_dict(),
            {"jsonrpc": "2.0", "id": 7, "result": {"ok": True}},
            {"method", "error"},
            id="MCP-JSONRPC-RESPONSE-RESULT",
        ),
        pytest.param(
            zd_jsonrpc.JSONRPCResponse(
                id=7,
                error=zd_jsonrpc.JSONRPCError(code=-32602, message="bad"),
            ).to_dict(),
            {
                "jsonrpc": "2.0",
                "id": 7,
                "error": {"code": -32602, "message": "bad"},
            },
            {"method", "result"},
            id="MCP-JSONRPC-RESPONSE-ERROR",
        ),
    ],
)
def test_jsonrpc_envelope_shape(
    message: dict[str, Any],
    required: dict[str, Any],
    forbidden: set[str],
) -> None:
    """Rule MCP-JSONRPC-ENVELOPE: JSON-RPC 2.0 message shape."""
    for key, value in required.items():
        assert message[key] == value
    for key in forbidden:
        assert key not in message
    if "id" in message:
        assert message["id"] is not None
    json.dumps(message)


def test_request_ids_are_non_null_and_unique() -> None:
    """Rule MCP-JSONRPC-ID: request ids are non-null and not reused."""
    ids = [zd_jsonrpc.next_id() for _ in range(100)]
    assert all(isinstance(value, int) and not isinstance(value, bool) for value in ids)
    assert len(set(ids)) == len(ids)


# ── Streamable HTTP transport rules ──


def test_each_message_is_one_post_with_dual_accept(server_factory) -> None:
    """Rule MCP-TRANSPORT-POST-ONCE: one POST per message, dual Accept."""
    server = server_factory("json")

    async def body():
        async with _client(server) as client:
            await client.list_tools()
            await client.call_tool("echo", {"text": "hi"})

    run(body())
    posts = server.requests_for("POST")
    methods = [(entry["body"] or {}).get("method") for entry in posts]
    assert methods == [
        "initialize",
        "notifications/initialized",
        "tools/list",
        "tools/call",
    ]
    for entry in posts:
        assert isinstance(entry["body"], dict)
        assert entry["headers"]["accept"] == "application/json, text/event-stream"
        assert entry["headers"]["content-type"] == "application/json"


def test_session_and_protocol_headers_follow_lifecycle(server_factory) -> None:
    """Rule MCP-TRANSPORT-HEADERS: session and version after initialize only."""
    server = server_factory("json")

    async def body():
        async with _client(server) as client:
            await client.list_tools()
            await client.call_tool("echo", {})
            return client.session_id, client.protocol_version

    session_id, protocol_version = run(body())
    posts = server.requests_for("POST")
    initialize = posts[0]
    assert "mcp-session-id" not in initialize["headers"]
    assert "mcp-protocol-version" not in initialize["headers"]
    assert session_id == server.session_id == "session-1"
    assert protocol_version == zd.HANDSHAKE_PROTOCOL_VERSIONS[0]
    for entry in posts[1:]:
        assert entry["headers"]["mcp-session-id"] == session_id
        assert entry["headers"]["mcp-protocol-version"] == protocol_version
    delete = server.requests_for("DELETE")[0]
    assert delete["headers"]["mcp-session-id"] == session_id
    assert delete["headers"]["mcp-protocol-version"] == protocol_version


def test_initialize_then_initialized_then_requests(server_factory) -> None:
    """Rule MCP-LIFECYCLE-ORDER: initialize, then initialized notification."""
    server = server_factory("json")

    async def body():
        async with _client(server) as client:
            await client.list_tools()

    run(body())
    posts = server.requests_for("POST")
    assert [(entry["body"] or {}).get("method") for entry in posts[:3]] == [
        "initialize",
        "notifications/initialized",
        "tools/list",
    ]
    initialized = posts[1]["body"]
    assert initialized["jsonrpc"] == "2.0"
    assert initialized["method"] == "notifications/initialized"
    assert "id" not in initialized
    assert server.initialize_status == 200
    assert server.notification_status == 202


def test_json_reply_resolves_matching_request_id(server_factory) -> None:
    """Rule MCP-TRANSPORT-JSON-ID: a JSON reply resolves its request id."""
    server = server_factory("json")

    async def body():
        async with _client(server) as client:
            return await client.list_tools()

    tools = run(body())
    assert [tool.name for tool in tools] == [tool["name"] for tool in TOOLS]


def test_json_reply_with_unrelated_id_is_rejected(server_factory) -> None:
    """Rule MCP-JSONRPC-RESPONSE-ID: a reply must carry the request id."""
    server = server_factory("json_wrong_id")

    async def body():
        async with _client(server) as client:
            await client.list_tools()

    with pytest.raises(zd.MCPProtocolError):
        run(body())


def test_sse_reply_resolves_matching_id_and_ignores_priming(server_factory) -> None:
    """Rule MCP-SSE-PRIME: ignore the priming event, resolve the response."""
    server = server_factory("sse_notify")
    calls: list[str] = []

    async def body():
        async with _client(
            server, on_tools_changed=lambda: calls.append("changed")
        ) as client:
            tools = await client.list_tools()
            return tools, client.tools_changed

    tools, changed = run(body())
    assert [tool.name for tool in tools] == [tool["name"] for tool in TOOLS]
    assert changed is True
    assert calls == ["changed"]
    assert server.requests_for("GET") == []


def test_sse_ignores_unrelated_response_ids(server_factory) -> None:
    """Rule MCP-SSE-UNRELATED-ID: ignore a response for another request id."""
    server = server_factory("sse_unrelated")

    async def body():
        async with _client(server) as client:
            return await client.list_tools()

    tools = run(body())
    assert [tool.name for tool in tools] == [tool["name"] for tool in TOOLS]


def test_sse_retry_then_resume_with_last_event_id(server_factory) -> None:
    """Rule MCP-SSE-RETRY: honour retry and resume with Last-Event-ID."""
    server = server_factory("sse_retry")

    async def body():
        async with _client(server) as client:
            return await client.list_tools()

    started = time.monotonic()
    tools = run(body())
    elapsed = time.monotonic() - started
    assert [tool.name for tool in tools] == [tool["name"] for tool in TOOLS]
    assert elapsed >= 0.2
    gets = server.requests_for("GET")
    assert len(gets) == 1
    assert server.resume_header == "prime-1"
    assert gets[0]["headers"]["last-event-id"] == "prime-1"


def test_no_resume_without_last_event_id(server_factory) -> None:
    """Rule MCP-SSE-RESUME-ONLY: no Last-Event-ID means no resume."""
    server = server_factory("sse_close_no_id")

    async def body():
        async with _client(server) as client:
            await client.list_tools()

    with pytest.raises(zd.MCPTransportError):
        run(body())
    assert server.requests_for("GET") == []


def test_pagination_follows_next_cursor(server_factory) -> None:
    """Rule MCP-PAGINATION-CURSOR: follow nextCursor to the end."""
    server = server_factory("pagination")

    async def body():
        async with _client(server) as client:
            return await client.list_tools()

    tools = run(body())
    assert [tool.name for tool in tools] == [tool["name"] for tool in TOOLS]
    assert server.cursors == [None, "2", "4"]


def test_pagination_repeated_cursor_terminates(server_factory) -> None:
    """Rule MCP-PAGINATION-REPEAT: repeated cursor is a protocol error."""
    server = server_factory("pagination_repeat")

    async def body():
        async with _client(server) as client:
            await client.list_tools()

    with pytest.raises(zd.MCPProtocolError) as excinfo:
        run(body())
    assert "repeated cursor" in str(excinfo.value)


def test_pagination_max_rounds_terminates(server_factory) -> None:
    """Rule MCP-PAGINATION-LIMIT: max rounds bounds a hostile server."""
    server = server_factory("pagination_infinite")

    async def body():
        async with _client(server, max_pagination_rounds=3) as client:
            await client.list_tools()

    with pytest.raises(zd.MCPProtocolError) as excinfo:
        run(body())
    assert "pagination limit of 3" in str(excinfo.value)
    assert server.tools_list_calls == 3


@pytest.mark.parametrize("value", [0, -1])
def test_pagination_bound_rejects_non_positive_values(value: int) -> None:
    """Rule MCP-PAGINATION-BOUND: pagination limits must be positive."""
    with pytest.raises(ValueError):
        zd.MCPClient("http://127.0.0.1:1/mcp", max_pagination_rounds=value)


def test_tool_execution_error_is_a_result(server_factory) -> None:
    """Rule MCP-TOOL-ISERROR: isError is a result, not an exception."""
    server = server_factory("json")

    async def body():
        async with _client(server) as client:
            return await client.call_tool("fail")

    result = run(body())
    assert isinstance(result, zd.CallToolResult)
    assert result.is_error is True
    assert result.text == "tool failed"
    assert result.structured_content == {"ok": False}
    assert result.extra["futureResultField"] == {"kept": True}


def test_jsonrpc_error_stays_a_separate_error_type(server_factory) -> None:
    """Rule MCP-TOOL-PROTOCOL-ERROR: JSON-RPC errors are protocol errors."""
    server = server_factory("json")

    async def body():
        async with _client(server) as client:
            await client.call_tool("missing")

    with pytest.raises(zd.MCPJSONRPCError) as excinfo:
        run(body())
    error = excinfo.value
    assert error.code == -32602
    assert not isinstance(error, zd.MCPHTTPError)
    assert not isinstance(error, zd.MCPTransportError)


def test_notification_202_and_delete_405(server_factory) -> None:
    """Rule MCP-HTTP-202-DELETE: 202 notifications and 405 DELETE are okay."""
    server = server_factory("delete_405")

    async def body():
        async with _client(server) as client:
            await client.list_tools()

    run(body())
    assert server.notification_status == 202
    assert server.delete_status == 405
    assert server.requests_for("DELETE")


@pytest.mark.parametrize("status", [400, 404, 405])
def test_legacy_fallback_only_on_initialize_statuses(
    server_factory, status: int
) -> None:
    """Rule MCP-LEGACY-FALLBACK: fallback on initialize 400, 404, or 405."""
    server = server_factory(f"fallback_{status}")

    async def body():
        async with _client(server) as client:
            return await client.list_tools()

    tools = run(body())
    assert [tool.name for tool in tools] == [tool["name"] for tool in TOOLS]
    assert server.initialize_status == status
    assert len(server.requests_for("GET")) == 1
    legacy_posts = server.posts_to("/messages")
    assert [entry["body"]["method"] for entry in legacy_posts] == [
        "initialize",
        "notifications/initialized",
        "tools/list",
    ]
    assert len(server.posts_to("/mcp")) == 1


def test_no_legacy_fallback_on_other_initialize_status(server_factory) -> None:
    """Rule MCP-LEGACY-STATUS: a 500 does not trigger legacy fallback."""
    server = server_factory("fallback_500")

    async def body():
        async with _client(server) as client:
            await client.list_tools()

    with pytest.raises(zd.MCPHTTPError) as excinfo:
        run(body())
    assert excinfo.value.status_code == 500
    assert server.requests_for("GET") == []


def test_no_legacy_fallback_after_initialize(server_factory) -> None:
    """Rule MCP-LEGACY-SCOPE: only initialize may trigger fallback."""
    server = server_factory("list_405")

    async def body():
        async with _client(server) as client:
            await client.list_tools()

    with pytest.raises(zd.MCPHTTPError) as excinfo:
        run(body())
    assert excinfo.value.status_code == 405
    assert server.requests_for("GET") == []


def test_legacy_endpoint_must_be_same_origin(server_factory) -> None:
    """Rule MCP-LEGACY-SAME-ORIGIN: reject a cross-origin endpoint event."""
    server = server_factory("legacy_cross_origin")

    async def body():
        async with _client(server) as client:
            await client.list_tools()

    with pytest.raises(zd.MCPProtocolError) as excinfo:
        run(body())
    assert "different origin" in str(excinfo.value)
    assert server.posts_to("/messages") == []


def test_json_response_size_bound(server_factory) -> None:
    """Rule MCP-BOUND-JSON: a JSON response cannot exceed the size cap."""
    server = server_factory("large_json")

    async def body():
        async with _client(server, max_response_size=500) as client:
            await client.list_tools()

    with pytest.raises(zd.MCPResponseTooLargeError):
        run(body())


def test_sse_response_size_bound(server_factory) -> None:
    """Rule MCP-BOUND-SSE: an SSE stream cannot exceed the size cap."""
    server = server_factory("large_sse")

    async def body():
        async with _client(server, max_response_size=500) as client:
            await client.list_tools()

    with pytest.raises(zd.MCPResponseTooLargeError):
        run(body())


# ── Credential redaction rules ──


def test_repr_redacts_userinfo_and_sensitive_headers() -> None:
    """Rule MCP-SECURITY-REPR: repr never shows credentials."""
    client = zd.MCPClient(
        "https://alice:s3cret@example.test/mcp",
        headers={
            "Authorization": "Bearer token-abc",
            "X-Api-Key": "key-xyz",
            "Accept": "application/json",
        },
    )
    rendered = "\n".join([repr(client), repr(client._transport), client.url])
    for secret in ("alice", "s3cret", "token-abc", "key-xyz"):
        assert secret not in rendered


@pytest.mark.parametrize(
    "name",
    [
        "Authorization",
        "Proxy-Authorization",
        "Cookie",
        "X-Auth-Token",
        "X-Secret",
        "X-Password",
        "X-Api-Key",
        "apikey",
    ],
)
def test_redact_headers_masks_credential_names(name: str) -> None:
    """Rule MCP-SECURITY-HEADERS: credential header values are masked."""
    assert zd.redact_headers({name: "value"})[name] == "<redacted>"


@pytest.mark.parametrize("name", ["Accept", "Content-Type", "X-Trace-Id"])
def test_redact_headers_keeps_non_credentials(name: str) -> None:
    """Rule MCP-SECURITY-HEADERS: non-credential headers stay readable."""
    assert zd.redact_headers({name: "value"})[name] == "value"


def test_http_error_scrubs_body_url_and_logs(server_factory, caplog) -> None:
    """Rule MCP-SECURITY-ERRORS: no credentials in errors, repr, or logs."""
    server = server_factory("unauthorized")
    token = "Bearer top-secret-token"
    api_key = "api-secret-value"
    url = server.url.replace("http://", "http://alice:url-secret@")
    caplog.set_level(logging.DEBUG, logger="mcp")

    async def body():
        async with zd.MCPClient(
            url,
            headers={"Authorization": token, "X-Api-Key": api_key},
            timeout=5,
            io_timeout=5,
        ) as client:
            await client.list_tools()

    with pytest.raises(zd.MCPHTTPError) as excinfo:
        run(body())
    error = excinfo.value
    for secret in ("top-secret-token", "api-secret-value", "url-secret"):
        assert secret not in str(error)
        assert secret not in repr(error)
        assert secret not in error.body
        assert secret not in error.url
        assert secret not in caplog.text
    assert "<redacted>" in error.body


def test_jsonrpc_error_scrubs_credentials(server_factory, caplog) -> None:
    """Rule MCP-SECURITY-ERRORS: JSON-RPC error text is scrubbed too."""
    server = server_factory("jsonrpc_error_echo")
    token = "Bearer jsonrpc-secret-token"
    caplog.set_level(logging.DEBUG, logger="mcp")

    async def body():
        async with zd.MCPClient(
            server.url,
            headers={"Authorization": token},
            timeout=5,
            io_timeout=5,
        ) as client:
            await client.list_tools()

    with pytest.raises(zd.MCPJSONRPCError) as excinfo:
        run(body())
    error = excinfo.value
    assert token not in str(error)
    assert token not in repr(error)
    assert token not in caplog.text
    assert "<redacted>" in str(error)


# ── Type round-trip rules ──


ROUND_TRIP_CASES = [
    pytest.param(
        zd.Implementation,
        {
            "name": "client",
            "title": "Client",
            "version": "1.2.3",
            "description": "implementation",
            "icons": [{"src": "https://example.test/i.png"}],
            "websiteUrl": "https://example.test",
            "futureInfo": {"nested": [1, True, None, "x"]},
        },
        id="MCP-TYPE-IMPLEMENTATION",
    ),
    pytest.param(
        zd.ClientCapabilities,
        {
            "roots": {"listChanged": True},
            "sampling": {},
            "experimental": {"future": 1},
            "futureCapability": {"kept": True},
        },
        id="MCP-TYPE-CLIENT-CAPABILITIES",
    ),
    pytest.param(
        zd.ServerCapabilities,
        {
            "tools": {"listChanged": True},
            "prompts": {"listChanged": False},
            "customCapability": {"kept": True},
        },
        id="MCP-TYPE-SERVER-CAPABILITIES",
    ),
    pytest.param(
        zd.Tool,
        TOOL,
        id="MCP-TYPE-TOOL",
    ),
    pytest.param(
        zd.ContentBlock,
        {
            "type": "text",
            "text": "hello",
            "futureBlockField": {"exact": [1, 2.5, False, None]},
        },
        id="MCP-TYPE-CONTENT-BLOCK",
    ),
    pytest.param(
        zd.CallToolResult,
        _tool_result("echo"),
        id="MCP-TYPE-CALL-RESULT",
    ),
    pytest.param(
        zd.InitializeResult,
        {
            "protocolVersion": zd.LATEST_PROTOCOL_VERSION,
            "capabilities": {
                "tools": {"listChanged": True},
                "customCapability": {"kept": True},
            },
            "serverInfo": {
                "name": "server",
                "version": "1.0.0",
                "customInfo": {"kept": True},
            },
            "instructions": "hi",
            "customResult": {"kept": True},
        },
        id="MCP-TYPE-INITIALIZE-RESULT",
    ),
    pytest.param(
        zd.ListToolsResult,
        {"tools": [TOOL], "nextCursor": "next", "customPage": {"kept": True}},
        id="MCP-TYPE-LIST-TOOLS-RESULT",
    ),
]


@pytest.mark.parametrize("model, raw", ROUND_TRIP_CASES)
def test_type_round_trip_preserves_unknown_fields(model, raw) -> None:
    """Rule MCP-TYPE-ROUNDTRIP: unknown fields survive parse and serialize."""
    parsed = model.from_dict(raw)
    assert parsed.to_dict() == raw
    assert json.loads(json.dumps(parsed.to_dict())) == raw


# ── Official SDK comparisons ──


def test_sdk_tool_and_list_shapes_match(sdk) -> None:
    """Rule MCP-SDK-TOOL: tool fields match the official SDK model."""
    official_tool = sdk.types.Tool.model_validate(TOOL)
    zd_tool = zd.Tool.from_dict(TOOL)
    assert official_tool.name == zd_tool.name
    assert official_tool.title == zd_tool.title
    assert official_tool.description == zd_tool.description
    assert official_tool.input_schema == zd_tool.input_schema
    assert official_tool.output_schema == zd_tool.output_schema
    assert (
        official_tool.annotations.model_dump(by_alias=True, exclude_none=True)
        == zd_tool.annotations
    )
    assert [
        icon.model_dump(by_alias=True, exclude_none=True)
        for icon in official_tool.icons
    ] == zd_tool.extra["icons"]
    assert (
        official_tool.execution.model_dump(by_alias=True, exclude_none=True)
        == zd_tool.extra["execution"]
    )
    sdk.types.Tool.model_validate(zd_tool.to_dict())

    raw_list = {"tools": [TOOL], "nextCursor": "next", "futurePage": 1}
    official_list = sdk.types.ListToolsResult.model_validate(raw_list)
    zd_list = zd.ListToolsResult.from_dict(raw_list)
    assert [tool.name for tool in official_list.tools] == [
        tool.name for tool in zd_list.tools
    ]
    assert official_list.next_cursor == zd_list.next_cursor
    sdk.types.ListToolsResult.model_validate(zd_list.to_dict())


@pytest.mark.parametrize(
    "raw",
    [
        {"type": "text", "text": "hello", "future": 1},
        {"type": "image", "data": "AAAA", "mimeType": "image/png"},
        {"type": "audio", "data": "BBBB", "mimeType": "audio/wav"},
        {
            "type": "resource_link",
            "name": "file",
            "uri": "file:///tmp/x",
            "description": "link",
        },
        {
            "type": "resource",
            "resource": {
                "uri": "file:///tmp/x",
                "mimeType": "text/plain",
                "text": "body",
            },
        },
    ],
    ids=[
        "MCP-SDK-CONTENT-TEXT",
        "MCP-SDK-CONTENT-IMAGE",
        "MCP-SDK-CONTENT-AUDIO",
        "MCP-SDK-CONTENT-RESOURCE-LINK",
        "MCP-SDK-CONTENT-RESOURCE",
    ],
)
def test_sdk_content_block_shapes_match(sdk, raw: dict[str, Any]) -> None:
    """Rule MCP-SDK-CONTENT: content blocks match the official SDK."""
    official = sdk.types.CallToolResult.model_validate({"content": [raw]}).content[0]
    ours = zd.ContentBlock.from_dict(raw)
    official_dump = official.model_dump(by_alias=True, exclude_none=True)
    ours_dump = ours.to_dict()
    for key, value in official_dump.items():
        assert ours_dump[key] == value
    sdk.types.CallToolResult.model_validate({"content": [ours.to_dict()]})


def test_sdk_call_result_shapes_match(sdk) -> None:
    """Rule MCP-SDK-CALL-RESULT: call results match the official SDK."""
    raw = _tool_result("echo")
    official = sdk.types.CallToolResult.model_validate(raw)
    ours = zd.CallToolResult.from_dict(raw)
    assert official.is_error == ours.is_error
    assert official.structured_content == ours.structured_content
    assert [block.type for block in official.content] == [
        block.type for block in ours.content
    ]
    assert official.content[0].text == ours.content[0].text
    assert official.content[1].data == ours.content[1].data
    assert official.content[1].mime_type == ours.content[1].mime_type
    sdk.types.CallToolResult.model_validate(ours.to_dict())

    official_dump = official.model_dump(by_alias=True, exclude_none=True)
    from_official = zd.CallToolResult.from_dict(official_dump)
    assert from_official.effective_result_type == "complete"


def test_sdk_initialize_result_and_capabilities_match(sdk) -> None:
    """Rule MCP-SDK-INITIALIZE: initialize result matches the SDK."""
    raw = {
        "protocolVersion": zd.LATEST_PROTOCOL_VERSION,
        "capabilities": {
            "tools": {"listChanged": True},
            "prompts": {"listChanged": False},
            "customCapability": {"kept": True},
        },
        "serverInfo": {
            "name": "server",
            "version": "1.0.0",
            "customInfo": {"kept": True},
        },
        "instructions": "hi",
        "customResult": {"kept": True},
    }
    official = sdk.types.InitializeResult.model_validate(raw)
    ours = zd.InitializeResult.from_dict(raw)
    assert official.protocol_version == ours.protocol_version
    assert official.instructions == ours.instructions
    assert official.capabilities.tools.list_changed is True
    assert ours.capabilities.tools["listChanged"] is True
    assert official.capabilities.prompts.list_changed is False
    assert ours.capabilities.prompts["listChanged"] is False
    assert official.server_info.name == ours.server_info.name
    assert official.server_info.version == ours.server_info.version
    assert ours.capabilities.extra["customCapability"] == {"kept": True}
    assert ours.server_info.extra["customInfo"] == {"kept": True}
    sdk.types.InitializeResult.model_validate(ours.to_dict())


def test_sdk_request_and_notification_shapes_match(sdk) -> None:
    """Rule MCP-SDK-JSONRPC: request/notification shapes match the SDK."""
    official_request = sdk.types.JSONRPCRequest(
        jsonrpc="2.0", id=7, method="tools/list", params={}
    )
    ours_request = zd_jsonrpc.JSONRPCRequest(method="tools/list", params={}, id=7)
    assert (
        official_request.model_dump(by_alias=True, exclude_none=True)
        == ours_request.to_dict()
    )

    official_notification = sdk.types.JSONRPCNotification(
        jsonrpc="2.0", method="notifications/initialized"
    )
    ours_notification = zd_jsonrpc.JSONRPCRequest(method="notifications/initialized")
    assert (
        official_notification.model_dump(by_alias=True, exclude_none=True)
        == ours_notification.to_dict()
    )

    official_response = sdk.types.JSONRPCResponse(
        jsonrpc="2.0", id=7, result={"ok": True}
    )
    ours_response = zd_jsonrpc.JSONRPCResponse(id=7, result={"ok": True})
    assert official_response.model_dump(by_alias=True) == ours_response.to_dict()

    official_error = sdk.types.JSONRPCError(
        jsonrpc="2.0",
        id=7,
        error=sdk.types.ErrorData(code=-32602, message="bad", data={"x": 1}),
    )
    ours_error = zd_jsonrpc.JSONRPCResponse(
        id=7,
        error=zd_jsonrpc.JSONRPCError(code=-32602, message="bad", data={"x": 1}),
    )
    assert (
        official_error.model_dump(by_alias=True, exclude_none=True)
        == ours_error.to_dict()
    )


def test_sdk_accepts_our_initialize_request_params(sdk) -> None:
    """Rule MCP-SDK-INIT-PARAMS: initialize params validate in the SDK."""
    params = {
        "protocolVersion": zd.LATEST_PROTOCOL_VERSION,
        "capabilities": {},
        "clientInfo": {"name": "zerodep-mcp", "version": zd.__version__},
    }
    official = sdk.types.InitializeRequestParams.model_validate(params)
    assert official.protocol_version == zd.LATEST_PROTOCOL_VERSION
    assert official.capabilities is not None
    assert official.client_info.name == "zerodep-mcp"
    assert official.client_info.version == zd.__version__


def test_sdk_wire_requests_from_client_validate(server_factory, sdk) -> None:
    """Rule MCP-SDK-WIRE: captured client messages validate in the SDK."""
    server = server_factory("json")

    async def body():
        async with _client(server) as client:
            await client.list_tools()
            await client.call_tool("echo", {"text": "hi"})

    run(body())
    bodies = {
        entry["body"]["method"]: entry["body"] for entry in server.requests_for("POST")
    }
    initialize = sdk.types.InitializeRequest.model_validate(bodies["initialize"])
    assert initialize.params.protocol_version == zd.HANDSHAKE_PROTOCOL_VERSIONS[0]
    assert initialize.params.client_info.name == "zerodep-mcp"

    initialized = sdk.types.InitializedNotification.model_validate(
        bodies["notifications/initialized"]
    )
    assert initialized.method == "notifications/initialized"

    list_request = sdk.types.ListToolsRequest.model_validate(bodies["tools/list"])
    assert list_request.params.cursor is None

    call_request = sdk.types.CallToolRequest.model_validate(bodies["tools/call"])
    assert call_request.params.name == "echo"
    assert call_request.params.arguments == {"text": "hi"}


def test_sdk_protocol_version_constants(sdk) -> None:
    """Rule MCP-SDK-VERSION: protocol constants match the SDK contract."""
    versions = zd.SUPPORTED_PROTOCOL_VERSIONS
    assert zd.LATEST_PROTOCOL_VERSION == versions[0]
    assert len(set(versions)) == len(versions)
    assert list(versions) == sorted(versions, reverse=True)
    assert zd.LEGACY_PROTOCOL_VERSION == "2024-11-05"
    assert zd.LEGACY_PROTOCOL_VERSION in versions
    assert sdk.types.DEFAULT_NEGOTIATED_VERSION in versions
    assert zd.LATEST_PROTOCOL_VERSION <= sdk.types.LATEST_PROTOCOL_VERSION
    assert zd.DEFAULT_TIMEOUT > 0
    assert zd.DEFAULT_IO_TIMEOUT > 0
    assert zd.DEFAULT_MAX_RESPONSE_SIZE > 0
    assert zd.DEFAULT_MAX_PAGINATION_ROUNDS > 0
    sdk.types.InitializeResult.model_validate(
        {
            "protocolVersion": zd.LATEST_PROTOCOL_VERSION,
            "capabilities": {},
            "serverInfo": {"name": "s", "version": "1"},
        }
    )


def test_sdk_transport_and_client_construction_defaults(sdk) -> None:
    """Rule MCP-SDK-CONSTRUCT: transport/client defaults stay constructible."""
    url = "https://example.test/mcp"
    official_transport = sdk.transport(url)
    ours_transport = zd.StreamableHTTPTransport(url)
    assert official_transport.url == ours_transport.url == url
    assert official_transport.session_id is None
    assert ours_transport.session_id is None
    assert official_transport.max_sse_event_size > 0
    assert ours_transport._max_response_size == zd.DEFAULT_MAX_RESPONSE_SIZE

    official_client = sdk.package.Client(url)
    ours_client = zd.MCPClient(url)
    assert official_client.server == url
    assert ours_client.url == url
    assert official_client.read_timeout_seconds is None
    assert ours_client._timeout == zd.DEFAULT_TIMEOUT
