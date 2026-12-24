"""Conformance tests for the MCP 2026-07-28 stateless client path.

Each test names the rule it enforces.  The fake server is local to this file
and exercises the modern ``server/discover`` flow, modern request metadata,
version negotiation, and request-scoped SSE retries.
"""

from __future__ import annotations

import asyncio
import importlib.util
import json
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
    spec = importlib.util.spec_from_file_location(
        "zerodep_mcp_modern_conformance", _THIS_DIR / "mcp.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


zd = _load_zerodep_mcp()


@pytest.fixture(scope="module")
def sdk():
    """Load the official SDK without leaving its ``mcp`` name behind."""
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
    finally:
        sys.path[:] = saved_path
        for name in list(sys.modules):
            if name == "mcp" or name.startswith("mcp."):
                sys.modules.pop(name, None)
        sys.modules.update(saved_modules)
    return SimpleNamespace(package=package, types=types_module)


def run(coro):
    return asyncio.run(coro)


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
    "futureToolField": {"kept": True},
}

SERVER_INFO_KEY = "io.modelcontextprotocol/serverInfo"
UNKNOWN_META_KEY = "io.modelcontextprotocol/futureMetadata"


class ModernServer:
    """Configurable 2026-07-28 server with fallback and SSE-retry modes."""

    def __init__(self, scenario: str = "modern") -> None:
        self.scenario = scenario
        self.mode, _, self.argument = scenario.partition(":")
        self.requests: list[dict[str, Any]] = []
        self.lock = threading.Lock()
        self.discover_calls = 0
        self.initialize_calls = 0
        self.tools_list_calls = 0
        self.tools_call_calls = 0
        self.tools_list_ids: list[Any] = []
        self.session_counter = 0
        self.client_replies: list[dict[str, Any]] = []
        self.session_id: str | None = None
        self.notification_status = 0
        self.delete_status = 0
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

    def start_sse(self, handler: BaseHTTPRequestHandler) -> None:
        handler.send_response(200)
        handler.send_header("Content-Type", "text/event-stream")
        handler.send_header("Cache-Control", "no-cache")
        handler.send_header("Connection", "close")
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

    # ── response payloads ──

    def discover_result(self) -> dict[str, Any]:
        return {
            "supportedVersions": [
                zd.LATEST_PROTOCOL_VERSION,
                zd.HANDSHAKE_PROTOCOL_VERSIONS[0],
            ],
            "capabilities": {
                "tools": {"listChanged": True},
                "prompts": {"listChanged": False},
                "customCapability": {"kept": True},
            },
            "instructions": "modern server instructions",
            "ttlMs": 1500,
            "cacheScope": "public",
            "resultType": "complete",
            "_meta": {
                SERVER_INFO_KEY: {
                    "name": "modern-server",
                    "version": "1.0.0",
                    "customInfo": {"kept": True},
                },
                UNKNOWN_META_KEY: {"kept": True},
            },
            "futureDiscoverField": {"kept": True},
        }

    def list_result(self) -> dict[str, Any]:
        return {
            "tools": [TOOL],
            "ttlMs": 250,
            "cacheScope": "private",
            "resultType": "complete",
            "unknownListField": {"kept": True},
        }

    def call_result(self) -> dict[str, Any]:
        return {
            "content": [{"type": "text", "text": "ok"}],
            "structuredContent": {"ok": True},
            "isError": False,
            "resultType": "complete",
            "unknownCallField": {"kept": True},
        }

    # ── MCP protocol ──

    def handle_post(self, handler: BaseHTTPRequestHandler, body: bytes) -> None:
        message = json.loads(body) if body else {}
        method = message.get("method")
        if method is None and ("result" in message or "error" in message):
            with self.lock:
                self.client_replies.append(message)
            self.respond_empty(handler, status=202)
        elif method == "server/discover":
            self.handle_discover(handler, message)
        elif method == "initialize":
            self.handle_initialize(handler, message)
        elif method == "notifications/initialized":
            self.notification_status = 202
            self.respond_empty(handler, status=202)
        elif method == "tools/list":
            self.handle_tools_list(handler, message)
        elif method == "tools/call":
            self.handle_tools_call(handler, message)
        else:
            self.respond_json(
                handler,
                {
                    "jsonrpc": "2.0",
                    "id": message.get("id"),
                    "error": {"code": -32601, "message": "method not found"},
                },
            )

    def handle_discover(
        self, handler: BaseHTTPRequestHandler, message: dict[str, Any]
    ) -> None:
        self.discover_calls += 1
        if self.mode == "negotiate_modern" and self.discover_calls == 1:
            self.respond_json(
                handler,
                {
                    "jsonrpc": "2.0",
                    "id": message.get("id"),
                    "error": {
                        "code": zd.UNSUPPORTED_PROTOCOL_VERSION,
                        "message": "unsupported protocol version",
                        "data": {
                            "requested": zd.LATEST_PROTOCOL_VERSION,
                            "supported": [zd.LATEST_PROTOCOL_VERSION],
                        },
                    },
                },
            )
            return
        if self.mode == "negotiate":
            self.respond_json(
                handler,
                {
                    "jsonrpc": "2.0",
                    "id": message.get("id"),
                    "error": {
                        "code": zd.UNSUPPORTED_PROTOCOL_VERSION,
                        "message": "unsupported protocol version",
                        "data": {
                            "requested": zd.LATEST_PROTOCOL_VERSION,
                            "supported": [self.argument],
                        },
                    },
                },
            )
            return
        if self.mode == "recognized":
            status_text, code_text = self.argument.split(":")
            self.respond_json(
                handler,
                {
                    "jsonrpc": "2.0",
                    "id": message.get("id"),
                    "error": {
                        "code": int(code_text),
                        "message": "recognized modern error",
                    },
                },
                status=int(status_text),
            )
            return
        if self.mode == "empty_400":
            self.respond_empty(handler, status=400)
            return
        if self.mode == "unrecognized_400":
            self.respond_json(
                handler,
                {
                    "jsonrpc": "2.0",
                    "id": message.get("id"),
                    "error": {"code": -32601, "message": "method not found"},
                },
                status=400,
            )
            return
        if self.mode == "to_legacy_sse":
            self.respond_empty(handler, status=400)
            return
        response_headers = (
            {"MCP-Session-Id": "server-session"}
            if self.mode == "session_header"
            else None
        )
        self.respond_json(
            handler,
            {
                "jsonrpc": "2.0",
                "id": message.get("id"),
                "result": self.discover_result(),
            },
            headers=response_headers,
        )

    def handle_initialize(
        self, handler: BaseHTTPRequestHandler, message: dict[str, Any]
    ) -> None:
        self.initialize_calls += 1
        if self.mode == "to_legacy_sse":
            self.respond_json(handler, {"error": "use legacy"}, status=405)
            return
        params = message.get("params") or {}
        version = params.get("protocolVersion") or zd.HANDSHAKE_PROTOCOL_VERSIONS[0]
        self.session_counter += 1
        self.session_id = f"session-{self.session_counter}"
        self.respond_json(
            handler,
            {
                "jsonrpc": "2.0",
                "id": message.get("id"),
                "result": {
                    "protocolVersion": version,
                    "capabilities": {"tools": {"listChanged": True}},
                    "serverInfo": {"name": "handshake", "version": "1.0.0"},
                    "instructions": "handshake",
                },
            },
            headers={"MCP-Session-Id": self.session_id},
        )

    def handle_tools_list(
        self, handler: BaseHTTPRequestHandler, message: dict[str, Any]
    ) -> None:
        self.tools_list_calls += 1
        self.tools_list_ids.append(message.get("id"))
        if self.mode == "server_requests":
            self.start_sse(handler)
            self.sse_event(
                handler,
                json.dumps({"jsonrpc": "2.0", "id": "srv-ping", "method": "ping"}),
            )
            self.sse_event(
                handler,
                json.dumps(
                    {"jsonrpc": "2.0", "id": 7, "method": "sampling/createMessage"}
                ),
            )
            self.sse_event(
                handler,
                json.dumps(
                    {
                        "jsonrpc": "2.0",
                        "method": "notifications/tools/list_changed",
                    }
                ),
            )
            deadline = time.monotonic() + 3
            while time.monotonic() < deadline and len(self.client_replies) < 2:
                time.sleep(0.01)
            self.sse_event(
                handler,
                json.dumps(
                    {
                        "jsonrpc": "2.0",
                        "id": message.get("id"),
                        "result": self.list_result(),
                    }
                ),
            )
            return
        if self.mode == "sse_retry_always" or (
            self.mode == "sse_retry" and self.tools_list_calls == 1
        ):
            self.start_sse(handler)
            self.sse_event(handler, "", event_id="prime-1")
            self.sse_event(handler, "", retry=1)
            return
        self.respond_json(
            handler,
            {
                "jsonrpc": "2.0",
                "id": message.get("id"),
                "result": self.list_result(),
            },
        )

    def handle_tools_call(
        self, handler: BaseHTTPRequestHandler, message: dict[str, Any]
    ) -> None:
        self.tools_call_calls += 1
        self.respond_json(
            handler,
            {
                "jsonrpc": "2.0",
                "id": message.get("id"),
                "result": self.call_result(),
            },
        )

    def handle_get(self, handler: BaseHTTPRequestHandler) -> None:
        if self.mode == "to_legacy_sse":
            self.handle_legacy_get(handler)
            return
        self.respond_json(handler, {"error": "GET not supported"}, status=405)

    def handle_delete(self, handler: BaseHTTPRequestHandler) -> None:
        self.delete_status = 200
        self.respond_empty(handler, status=200)

    def handle_legacy_get(self, handler: BaseHTTPRequestHandler) -> None:
        self.start_sse(handler)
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
                    "result": {"tools": [TOOL]},
                }
            )
            self.respond_empty(handler, status=202)
        elif method == "tools/call":
            self.legacy_queue.put(
                {
                    "jsonrpc": "2.0",
                    "id": message.get("id"),
                    "result": self.call_result(),
                }
            )
            self.respond_empty(handler, status=202)
        else:
            self.respond_json(handler, {"error": "unsupported"}, status=400)


class _Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *args: Any) -> None:
        pass

    @property
    def fake(self) -> ModernServer:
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
                self.fake.handle_post(self, body)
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
    servers: list[ModernServer] = []

    def make(scenario: str = "modern") -> ModernServer:
        server = ModernServer(scenario)
        server.start()
        servers.append(server)
        return server

    yield make
    for server in servers:
        server.stop()


def _client(server: ModernServer, **kwargs: Any) -> zd.MCPClient:
    kwargs.setdefault("timeout", 5.0)
    kwargs.setdefault("io_timeout", 5.0)
    return zd.MCPClient(server.url, **kwargs)


# ── Modern discovery and headers ──


def test_modern_discovery_first_then_tools(server_factory) -> None:
    """Rule MCP-MODERN-DISCOVER-FIRST: discover, never initialize."""
    server = server_factory("modern")

    async def body():
        async with _client(server) as client:
            await client.list_tools()
            await client.call_tool("echo", {"text": "hi"})
            return client.is_modern, client.protocol_version, client.session_id

    is_modern, version, session_id = run(body())
    assert is_modern is True
    assert version == zd.LATEST_PROTOCOL_VERSION
    assert session_id is None
    assert server.initialize_calls == 0
    assert server.requests_for("DELETE") == []
    posts = server.requests_for("POST")
    assert [entry["body"]["method"] for entry in posts] == [
        "server/discover",
        "tools/list",
        "tools/call",
    ]
    for entry in posts:
        assert entry["body"]["method"] != "initialize"
        assert "mcp-session-id" not in entry["headers"]
        assert entry["headers"]["mcp-protocol-version"] == "2026-07-28"
        assert entry["headers"]["mcp-method"] == entry["body"]["method"]
        assert entry["headers"]["accept"] == "application/json, text/event-stream"
        assert entry["headers"]["content-type"] == "application/json"
    for entry in server.requests:
        assert "mcp-session-id" not in entry["headers"]


def test_modern_ignores_server_session_header(server_factory) -> None:
    """Rule MCP-MODERN-NO-SESSION: a modern server cannot create a session."""
    server = server_factory("session_header")

    async def body():
        async with _client(server) as client:
            await client.list_tools()
            return client.session_id

    session_id = run(body())
    assert session_id is None
    assert server.requests_for("DELETE") == []
    for entry in server.requests:
        assert "mcp-session-id" not in entry["headers"]


def test_modern_request_meta_and_mcp_name(server_factory) -> None:
    """Rule MCP-MODERN-META: every request carries modern _meta and Mcp-Name."""
    server = server_factory("modern")

    async def body():
        async with _client(server) as client:
            await client.list_tools()
            await client.call_tool("echo", {"text": "hi"})

    run(body())
    posts = server.requests_for("POST")
    metadata = {
        entry["body"]["method"]: entry["body"]["params"]["_meta"] for entry in posts
    }
    for meta in metadata.values():
        assert meta[zd.PROTOCOL_VERSION_META_KEY] == zd.LATEST_PROTOCOL_VERSION
        assert meta[zd.CLIENT_INFO_META_KEY]["name"] == "zerodep-mcp"
        assert "version" in meta[zd.CLIENT_INFO_META_KEY]
        assert isinstance(meta[zd.CLIENT_CAPABILITIES_META_KEY], dict)
    headers = {entry["body"]["method"]: entry["headers"] for entry in posts}
    assert "mcp-name" not in headers["server/discover"]
    assert "mcp-name" not in headers["tools/list"]
    assert headers["tools/call"]["mcp-name"] == "echo"


def test_discover_via_client_reports_modern_fields(server_factory) -> None:
    """Rule MCP-MODERN-DISCOVER-RESULT: discover result is exposed."""
    server = server_factory("modern")

    async def body():
        async with _client(server) as client:
            discover = await client.discover()
            initialized = client.initialize_result
            return discover, initialized

    discover, initialized = run(body())
    assert discover.supported_versions == [
        zd.LATEST_PROTOCOL_VERSION,
        zd.HANDSHAKE_PROTOCOL_VERSIONS[0],
    ]
    assert discover.ttl_ms == 1500
    assert discover.cache_scope == "public"
    assert discover.result_type == "complete"
    assert discover.instructions == "modern server instructions"
    assert discover.server_info is not None
    assert discover.server_info.name == "modern-server"
    assert discover.capabilities.tools == {"listChanged": True}
    assert initialized is not None
    assert initialized.protocol_version == zd.LATEST_PROTOCOL_VERSION
    assert initialized.extra["supportedVersions"] == discover.supported_versions


def test_modern_result_fields_on_list_and_call(server_factory) -> None:
    """Rule MCP-MODERN-RESULT-FIELDS: resultType/ttlMs/cacheScope parse."""
    server = server_factory("modern")

    async def body():
        async with _client(server) as client:
            page = await client.list_tools_page()
            result = await client.call_tool("echo", {"text": "hi"})
            return page, result

    page, result = run(body())
    assert [tool.name for tool in page.tools] == [TOOL["name"]]
    assert page.ttl_ms == 250
    assert page.cache_scope == "private"
    assert page.result_type == "complete"
    assert page.effective_result_type == "complete"
    assert page.extra["unknownListField"] == {"kept": True}
    assert page.to_dict() == server.list_result()
    assert result.result_type == "complete"
    assert result.effective_result_type == "complete"
    assert result.is_error is False
    assert result.text == "ok"
    assert result.structured_content == {"ok": True}
    assert result.extra["unknownCallField"] == {"kept": True}
    assert result.to_dict() == server.call_result()


def test_modern_result_type_defaults_to_complete() -> None:
    """Rule MCP-MODERN-RESULT-DEFAULT: omitted resultType reads as complete."""
    page = zd.ListToolsResult.from_dict({"tools": []})
    result = zd.CallToolResult.from_dict({"content": [], "isError": False})
    discover = zd.DiscoverResult.from_dict(
        {"supportedVersions": [zd.LATEST_PROTOCOL_VERSION]}
    )
    assert page.result_type is None
    assert page.effective_result_type == "complete"
    assert result.result_type is None
    assert result.effective_result_type == "complete"
    assert discover.result_type is None
    assert discover.effective_result_type == "complete"


# ── DiscoverResult round-trip ──


def test_discover_result_parses_modern_fields() -> None:
    """Rule MCP-MODERN-DISCOVER-PARSE: known discover fields are typed."""
    raw = {
        "supportedVersions": [zd.LATEST_PROTOCOL_VERSION, "2025-11-25"],
        "capabilities": {
            "tools": {"listChanged": True},
            "customCapability": {"kept": True},
        },
        "instructions": "hi",
        "ttlMs": 900,
        "cacheScope": "private",
        "resultType": "complete",
        "_meta": {
            SERVER_INFO_KEY: {"name": "s", "version": "1", "customInfo": 1},
        },
        "futureDiscoverField": {"kept": True},
    }
    result = zd.DiscoverResult.from_dict(raw)
    assert result.supported_versions == raw["supportedVersions"]
    assert result.ttl_ms == 900
    assert result.cache_scope == "private"
    assert result.result_type == "complete"
    assert result.instructions == "hi"
    assert result.server_info is not None
    assert result.server_info.name == "s"
    assert result.server_info.version == "1"
    assert result.server_info.extra["customInfo"] == 1
    assert result.capabilities.tools == {"listChanged": True}
    assert result.extra["futureDiscoverField"] == {"kept": True}
    assert result.to_dict() == raw


def test_discover_result_preserves_unknown_meta_keys() -> None:
    """Rule MCP-MODERN-DISCOVER-META: unknown _meta keys survive round-trip."""
    raw = {
        "supportedVersions": [zd.LATEST_PROTOCOL_VERSION],
        "capabilities": {"tools": {}},
        "instructions": "hi",
        "ttlMs": 1,
        "cacheScope": "public",
        "resultType": "complete",
        "_meta": {
            SERVER_INFO_KEY: {"name": "s", "version": "1"},
            UNKNOWN_META_KEY: {"kept": True},
        },
    }
    result = zd.DiscoverResult.from_dict(raw)
    assert result.to_dict() == raw


# ── Version negotiation and fallback ──


@pytest.mark.parametrize(
    "version",
    list(zd.HANDSHAKE_PROTOCOL_VERSIONS),
    ids=[
        f"MCP-MODERN-NEGOTIATE-{version}" for version in zd.HANDSHAKE_PROTOCOL_VERSIONS
    ],
)
def test_unsupported_version_negotiates_handshake(server_factory, version: str) -> None:
    """Rule MCP-MODERN-32022: -32022 negotiates a supported handshake."""
    server = server_factory(f"negotiate:{version}")

    async def body():
        async with _client(server) as client:
            tools = await client.list_tools()
            return tools, client.is_modern, client.protocol_version

    tools, is_modern, protocol_version = run(body())
    assert [tool.name for tool in tools] == [TOOL["name"]]
    assert is_modern is False
    assert protocol_version == version
    methods = [entry["body"]["method"] for entry in server.requests_for("POST")]
    assert methods[:4] == [
        "server/discover",
        "initialize",
        "notifications/initialized",
        "tools/list",
    ]
    discover = server.requests_for("POST")[0]["body"]
    initialize = server.requests_for("POST")[1]["body"]
    assert (
        discover["params"]["_meta"][zd.PROTOCOL_VERSION_META_KEY]
        == zd.LATEST_PROTOCOL_VERSION
    )
    assert initialize["params"]["protocolVersion"] == version
    assert "_meta" not in initialize["params"]
    assert server.initialize_calls == 1


def test_unsupported_version_reprobes_mutual_modern(server_factory) -> None:
    """Rule MCP-MODERN-32022-NEGOTIATE: -32022 re-probes a mutual modern version."""
    server = server_factory("negotiate_modern")

    async def body():
        async with _client(server) as client:
            tools = await client.list_tools()
            return tools, client.is_modern, client.protocol_version, client.session_id

    tools, is_modern, protocol_version, session_id = run(body())
    assert [tool.name for tool in tools] == [TOOL["name"]]
    assert is_modern is True
    assert protocol_version == zd.LATEST_PROTOCOL_VERSION
    assert session_id is None
    assert server.discover_calls == 2
    assert server.initialize_calls == 0
    assert server.requests_for("DELETE") == []
    posts = server.requests_for("POST")
    assert [entry["body"]["method"] for entry in posts] == [
        "server/discover",
        "server/discover",
        "tools/list",
    ]
    for entry in posts[:2]:
        assert entry["headers"]["mcp-protocol-version"] == zd.LATEST_PROTOCOL_VERSION
        assert (
            entry["body"]["params"]["_meta"][zd.PROTOCOL_VERSION_META_KEY]
            == zd.LATEST_PROTOCOL_VERSION
        )
    assert [entry["headers"]["mcp-method"] for entry in posts] == [
        "server/discover",
        "server/discover",
        "tools/list",
    ]
    assert all("mcp-session-id" not in entry["headers"] for entry in server.requests)


@pytest.mark.parametrize(
    "status,code",
    [
        (200, zd.HEADER_MISMATCH),
        (200, zd.MISSING_REQUIRED_CLIENT_CAPABILITY),
        (400, zd.HEADER_MISMATCH),
        (400, zd.MISSING_REQUIRED_CLIENT_CAPABILITY),
    ],
    ids=[
        "MCP-MODERN-RECOGNIZED-200-32020",
        "MCP-MODERN-RECOGNIZED-200-32021",
        "MCP-MODERN-RECOGNIZED-400-32020",
        "MCP-MODERN-RECOGNIZED-400-32021",
    ],
)
def test_recognized_modern_error_does_not_fallback(
    server_factory, status: int, code: int
) -> None:
    """Rule MCP-MODERN-RECOGNIZED-ERROR: recognized errors do not fallback."""
    server = server_factory(f"recognized:{status}:{code}")

    async def body():
        async with _client(server) as client:
            await client.list_tools()

    with pytest.raises(zd.MCPJSONRPCError) as excinfo:
        run(body())
    assert excinfo.value.code == code
    assert server.initialize_calls == 0
    assert [entry["body"]["method"] for entry in server.requests_for("POST")] == [
        "server/discover"
    ]
    assert server.requests_for("GET") == []


@pytest.mark.parametrize(
    "scenario",
    ["empty_400", "unrecognized_400"],
    ids=["MCP-MODERN-FALLBACK-EMPTY-400", "MCP-MODERN-FALLBACK-UNRECOGNIZED-400"],
)
def test_unrecognized_http_400_falls_back_to_handshake(
    server_factory, scenario: str
) -> None:
    """Rule MCP-MODERN-400-FALLBACK: empty/unrecognized 400 falls back."""
    server = server_factory(scenario)

    async def body():
        async with _client(server) as client:
            tools = await client.list_tools()
            return tools, client.is_modern, client.protocol_version

    tools, is_modern, protocol_version = run(body())
    assert [tool.name for tool in tools] == [TOOL["name"]]
    assert is_modern is False
    assert protocol_version == zd.HANDSHAKE_PROTOCOL_VERSIONS[0]
    methods = [entry["body"]["method"] for entry in server.requests_for("POST")]
    assert methods[:4] == [
        "server/discover",
        "initialize",
        "notifications/initialized",
        "tools/list",
    ]
    assert server.initialize_calls == 1
    assert server.requests_for("GET") == []


def test_modern_400_then_initialize_405_uses_legacy_sse(server_factory) -> None:
    """Rule MCP-MODERN-LEGACY-CHAIN: 400 then 405 reaches HTTP+SSE."""
    server = server_factory("to_legacy_sse")

    async def body():
        async with _client(server) as client:
            tools = await client.list_tools()
            return tools, client.is_modern, client.protocol_version

    tools, is_modern, protocol_version = run(body())
    assert [tool.name for tool in tools] == [TOOL["name"]]
    assert is_modern is False
    assert protocol_version == zd.LEGACY_PROTOCOL_VERSION
    assert len(server.requests_for("GET")) == 1
    legacy_posts = server.posts_to("/messages")
    assert [entry["body"]["method"] for entry in legacy_posts] == [
        "initialize",
        "notifications/initialized",
        "tools/list",
    ]


# ── Request-scoped SSE retry ──


def test_broken_modern_sse_is_retried_once_with_new_id(server_factory) -> None:
    """Rule MCP-MODERN-SSE-RETRY: one retry, new id, no Last-Event-ID."""
    server = server_factory("sse_retry")

    async def body():
        async with _client(server) as client:
            return await client.list_tools_page()

    page = run(body())
    assert [tool.name for tool in page.tools] == [TOOL["name"]]
    assert server.tools_list_calls == 2
    assert len(server.tools_list_ids) == 2
    assert server.tools_list_ids[0] != server.tools_list_ids[1]
    tools_posts = [
        entry
        for entry in server.requests_for("POST")
        if entry["body"]["method"] == "tools/list"
    ]
    assert len(tools_posts) == 2
    for entry in tools_posts:
        assert entry["headers"]["mcp-protocol-version"] == zd.LATEST_PROTOCOL_VERSION
        assert entry["headers"]["mcp-method"] == "tools/list"
        assert (
            entry["body"]["params"]["_meta"][zd.PROTOCOL_VERSION_META_KEY]
            == zd.LATEST_PROTOCOL_VERSION
        )
    assert server.requests_for("GET") == []
    for entry in server.requests:
        assert "last-event-id" not in entry["headers"]


def test_modern_sse_server_requests_are_answered(server_factory) -> None:
    """Rule MCP-MODERN-SERVER-REQUEST: ping gets {}, other requests -32601."""
    server = server_factory("server_requests")
    changed: list[bool] = []

    async def body():
        async with _client(server, on_tools_changed=lambda: changed.append(True)) as c:
            return await c.list_tools_page()

    page = run(body())
    assert [tool.name for tool in page.tools] == [TOOL["name"]]
    replies = {reply["id"]: reply for reply in server.client_replies}
    assert replies["srv-ping"] == {"jsonrpc": "2.0", "id": "srv-ping", "result": {}}
    assert replies[7]["error"]["code"] == -32601
    assert "result" not in replies[7]
    assert changed == [True]


def test_import_does_not_mutate_sys_path() -> None:
    """Importing mcp, sse and mcp_server must leave sys.path unchanged."""
    code = (
        "import sys, importlib.util as u\n"
        "before = list(sys.path)\n"
        "for n in ('mcp', 'sse', 'mcp_server'):\n"
        f"    p = r'{_REPO_ROOT}/' + n + '/' + n + '.py'\n"
        "    s = u.spec_from_file_location('t_' + n, p)\n"
        "    m = u.module_from_spec(s); sys.modules['t_' + n] = m\n"
        "    s.loader.exec_module(m)\n"
        "assert sys.path == before, sys.path\n"
    )
    import subprocess

    result = subprocess.run(
        [sys.executable, "-I", "-c", code], capture_output=True, text=True
    )
    assert result.returncode == 0, result.stderr


def test_broken_modern_sse_retries_only_once(server_factory) -> None:
    """Rule MCP-MODERN-SSE-RETRY-ONCE: a second broken stream is not retried."""
    server = server_factory("sse_retry_always")

    async def body():
        async with _client(server) as client:
            await client.list_tools_page()

    with pytest.raises(zd.MCPStreamError):
        run(body())
    assert server.tools_list_calls == 2
    assert len(server.tools_list_ids) == 2
    assert server.tools_list_ids[0] != server.tools_list_ids[1]
    assert server.requests_for("GET") == []
    for entry in server.requests:
        assert "last-event-id" not in entry["headers"]


# ── Official SDK comparison ──


def test_sdk_modern_constants_match(sdk) -> None:
    """Rule MCP-SDK-MODERN-CONSTANTS: constants equal the official SDK."""
    assert zd.LATEST_PROTOCOL_VERSION == sdk.types.LATEST_PROTOCOL_VERSION
    assert zd.LATEST_PROTOCOL_VERSION == "2026-07-28"
    assert zd.PROTOCOL_VERSION_META_KEY == sdk.types.PROTOCOL_VERSION_META_KEY
    assert zd.CLIENT_INFO_META_KEY == sdk.types.CLIENT_INFO_META_KEY
    assert zd.CLIENT_CAPABILITIES_META_KEY == sdk.types.CLIENT_CAPABILITIES_META_KEY
    assert zd.SERVER_INFO_META_KEY == sdk.types.SERVER_INFO_META_KEY
    assert zd.UNSUPPORTED_PROTOCOL_VERSION == sdk.types.UNSUPPORTED_PROTOCOL_VERSION
    assert (
        zd.MISSING_REQUIRED_CLIENT_CAPABILITY
        == sdk.types.MISSING_REQUIRED_CLIENT_CAPABILITY
    )
    assert zd.HEADER_MISMATCH == sdk.types.HEADER_MISMATCH


def test_sdk_discover_result_matches(sdk) -> None:
    """Rule MCP-SDK-MODERN-DISCOVER: DiscoverResult matches the SDK."""
    raw = {
        "supportedVersions": [zd.LATEST_PROTOCOL_VERSION, "2025-11-25"],
        "capabilities": {"tools": {"listChanged": True}},
        "instructions": "hi",
        "ttlMs": 120,
        "cacheScope": "public",
        "resultType": "complete",
        "_meta": {
            sdk.types.SERVER_INFO_META_KEY: {
                "name": "s",
                "version": "1",
                "customInfo": {"kept": True},
            },
            UNKNOWN_META_KEY: {"kept": True},
        },
    }
    official = sdk.types.DiscoverResult.model_validate(raw)
    ours = zd.DiscoverResult.from_dict(raw)
    assert official.supported_versions == ours.supported_versions
    assert official.ttl_ms == ours.ttl_ms
    assert official.cache_scope == ours.cache_scope
    assert official.result_type == ours.effective_result_type
    assert official.instructions == ours.instructions
    assert official.capabilities.tools.list_changed is True
    assert ours.capabilities.tools["listChanged"] is True
    assert official.meta[sdk.types.SERVER_INFO_META_KEY] == {
        "name": "s",
        "version": "1",
        "customInfo": {"kept": True},
    }
    assert official.meta[UNKNOWN_META_KEY] == {"kept": True}
    assert ours.server_info is not None
    assert ours.server_info.name == "s"
    assert ours.server_info.extra["customInfo"] == {"kept": True}
    assert ours.to_dict()["_meta"] == raw["_meta"]
    sdk.types.DiscoverResult.model_validate(ours.to_dict())


def test_sdk_modern_request_meta_shape(sdk) -> None:
    """Rule MCP-SDK-MODERN-META: modern request _meta validates in the SDK."""
    client = zd.MCPClient("https://example.test/mcp")
    discover_params = client._modern_params(None)
    call_params = client._modern_params({"name": "echo", "arguments": {"text": "hi"}})
    for meta in (discover_params["_meta"], call_params["_meta"]):
        assert meta[zd.PROTOCOL_VERSION_META_KEY] == zd.LATEST_PROTOCOL_VERSION
        assert meta[zd.CLIENT_INFO_META_KEY]["name"] == "zerodep-mcp"
        assert isinstance(meta[zd.CLIENT_CAPABILITIES_META_KEY], dict)
    discover = sdk.types.DiscoverRequest.model_validate(
        {"method": "server/discover", "params": discover_params}
    )
    assert discover.params is not None
    assert discover.params.meta[zd.PROTOCOL_VERSION_META_KEY] == (
        zd.LATEST_PROTOCOL_VERSION
    )
    call = sdk.types.CallToolRequest.model_validate(
        {"method": "tools/call", "params": call_params}
    )
    assert call.params.name == "echo"
    assert call.params.arguments == {"text": "hi"}
    assert call.params.meta[zd.CLIENT_INFO_META_KEY]["name"] == "zerodep-mcp"


def test_sdk_validates_captured_modern_wire_bodies(server_factory, sdk) -> None:
    """Rule MCP-SDK-MODERN-WIRE: captured modern bodies validate in SDK."""
    server = server_factory("modern")

    async def body():
        async with _client(server) as client:
            await client.list_tools()
            await client.call_tool("echo", {"text": "hi"})

    run(body())
    bodies = {
        entry["body"]["method"]: entry["body"] for entry in server.requests_for("POST")
    }
    for method, body in bodies.items():
        envelope = sdk.types.JSONRPCRequest.model_validate(body)
        assert envelope.jsonrpc == "2.0"
        assert envelope.method == method
        assert envelope.id is not None
    discover = sdk.types.DiscoverRequest.model_validate(bodies["server/discover"])
    assert discover.params is not None
    assert discover.params.meta[zd.PROTOCOL_VERSION_META_KEY] == (
        zd.LATEST_PROTOCOL_VERSION
    )
    list_request = sdk.types.ListToolsRequest.model_validate(bodies["tools/list"])
    assert list_request.params is not None
    assert list_request.params.meta[zd.CLIENT_INFO_META_KEY]["name"] == "zerodep-mcp"
    call_request = sdk.types.CallToolRequest.model_validate(bodies["tools/call"])
    assert call_request.params.name == "echo"
    assert call_request.params.arguments == {"text": "hi"}
    assert call_request.params.meta[zd.PROTOCOL_VERSION_META_KEY] == (
        zd.LATEST_PROTOCOL_VERSION
    )
