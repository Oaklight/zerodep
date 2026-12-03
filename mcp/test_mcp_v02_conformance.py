"""Conformance tests for the MCP 0.2 client features.

Covers multi round-trip requests, ``x-mcp-header`` tool annotations,
``subscriptions/listen``, per-result server metadata, log level metadata and
cache hints.  Each test names the rule it enforces.
"""

from __future__ import annotations

import asyncio
import importlib.util
import json
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

_THIS_DIR = Path(__file__).resolve().parent
_REPO_ROOT = _THIS_DIR.parent


def _load_zerodep_mcp():
    spec = importlib.util.spec_from_file_location(
        "zerodep_mcp_v02_conformance", _THIS_DIR / "mcp.py"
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


SERVER_INFO_KEY = "io.modelcontextprotocol/serverInfo"
SUBSCRIPTION_ID_KEY = "io.modelcontextprotocol/subscriptionId"
LOG_LEVEL_KEY = "io.modelcontextprotocol/logLevel"

HEADER_TOOL = {
    "name": "execute_sql",
    "description": "Execute a query",
    "inputSchema": {
        "type": "object",
        "properties": {
            "region": {"type": "string", "x-mcp-header": "Region"},
            "limit": {"type": "integer", "x-mcp-header": "Limit"},
            "verbose": {"type": "boolean", "x-mcp-header": "Verbose"},
            "greeting": {"type": "string", "x-mcp-header": "Greeting"},
            "nested": {
                "type": "object",
                "properties": {"tenant": {"type": "string", "x-mcp-header": "Tenant"}},
            },
            "query": {"type": "string"},
        },
        "required": ["query"],
    },
}

INVALID_NUMBER_TOOL = {
    "name": "bad_number",
    "inputSchema": {
        "type": "object",
        "properties": {
            "ratio": {"type": "number", "x-mcp-header": "Ratio"},
        },
    },
}

INVALID_ITEMS_TOOL = {
    "name": "bad_items",
    "inputSchema": {
        "type": "object",
        "properties": {
            "tags": {
                "type": "array",
                "items": {"type": "string", "x-mcp-header": "Tag"},
            }
        },
    },
}

DUPLICATE_HEADER_TOOL = {
    "name": "bad_duplicate",
    "inputSchema": {
        "type": "object",
        "properties": {
            "first": {"type": "string", "x-mcp-header": "Tenant"},
            "second": {"type": "string", "x-mcp-header": "tenant"},
        },
    },
}

NULLABLE_HEADER_TOOL = {
    "name": "bad_nullable",
    "inputSchema": {
        "type": "object",
        "properties": {
            "query": {"type": ["string", "null"], "x-mcp-header": "Query"},
        },
    },
}


def server_info_payload(name: str = "v02-server") -> dict[str, Any]:
    return {"name": name, "version": "2.0.0", "extraInfo": {"kept": True}}


def complete_call_result() -> dict[str, Any]:
    return {
        "resultType": "complete",
        "content": [{"type": "text", "text": "done"}],
        "isError": False,
        "_meta": {SERVER_INFO_KEY: server_info_payload("call-server")},
        "futureCallField": {"kept": True},
    }


class V02Server:
    """Small 2026-07-28 server covering MRTR, headers and subscriptions."""

    def __init__(self) -> None:
        self.requests: list[dict[str, Any]] = []
        self.lock = threading.Lock()
        self.tools: list[dict[str, Any]] = [HEADER_TOOL]
        self.mrtr_calls = 0
        self.always_input = False
        self.require_header: str | None = None
        self.header_reject_once = False
        self.subscription_before_ack = False
        self.subscription_wrong_id = False
        self.subscription_final_before_ack = False
        self.subscription_cancelled = False
        self.state_only_rounds = 0
        self.advertised_capabilities: dict[str, Any] | None = None
        self.tools_calls = 0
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
            "headers": {name.lower(): value for name, value in handler.headers.items()},
            "body": parsed,
        }
        with self.lock:
            self.requests.append(entry)

    def posts(self) -> list[dict[str, Any]]:
        with self.lock:
            return [entry for entry in self.requests if entry["method"] == "POST"]

    def posts_for(self, method: str) -> list[dict[str, Any]]:
        return [
            entry
            for entry in self.posts()
            if isinstance(entry["body"], dict) and entry["body"].get("method") == method
        ]

    # ── response helpers ──

    def respond_json(
        self,
        handler: BaseHTTPRequestHandler,
        payload: Any,
        *,
        status: int = 200,
    ) -> None:
        body = json.dumps(payload).encode("utf-8")
        handler.send_response(status)
        handler.send_header("Content-Type", "application/json")
        handler.send_header("Content-Length", str(len(body)))
        handler.send_header("Connection", "close")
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

    def sse_event(self, handler: BaseHTTPRequestHandler, payload: Any) -> None:
        data = json.dumps(payload)
        handler.wfile.write(f"data: {data}\n\n".encode("utf-8"))
        handler.wfile.flush()

    # ── protocol handlers ──

    def handle_post(self, handler: BaseHTTPRequestHandler, body: bytes) -> None:
        message = json.loads(body) if body else {}
        method = message.get("method")
        if method == "server/discover":
            self.handle_discover(handler, message)
        elif method == "tools/list":
            self.handle_tools_list(handler, message)
        elif method == "tools/call":
            self.handle_tools_call(handler, message)
        elif method == "subscriptions/listen":
            self.handle_subscription(handler, message)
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
        self.respond_json(
            handler,
            {
                "jsonrpc": "2.0",
                "id": message.get("id"),
                "result": {
                    "resultType": "complete",
                    "supportedVersions": [zd.LATEST_PROTOCOL_VERSION],
                    "capabilities": self.advertised_capabilities
                    or {
                        "tools": {"listChanged": True},
                        "resources": {"listChanged": True, "subscribe": True},
                        "prompts": {"listChanged": True},
                    },
                    "instructions": "v0.2 server",
                    "ttlMs": 1500,
                    "cacheScope": "public",
                    "_meta": {SERVER_INFO_KEY: server_info_payload()},
                },
            },
        )

    def handle_tools_list(
        self, handler: BaseHTTPRequestHandler, message: dict[str, Any]
    ) -> None:
        self.tools_calls += 1
        self.respond_json(
            handler,
            {
                "jsonrpc": "2.0",
                "id": message.get("id"),
                "result": {
                    "resultType": "complete",
                    "tools": self.tools,
                    "ttlMs": 500,
                    "cacheScope": "public",
                    "_meta": {SERVER_INFO_KEY: server_info_payload("list-server")},
                },
            },
        )

    def handle_tools_call(
        self, handler: BaseHTTPRequestHandler, message: dict[str, Any]
    ) -> None:
        params = message.get("params") or {}
        if self.header_reject_once:
            self.header_reject_once = False
            self.tools = [HEADER_TOOL]
            self.respond_json(
                handler,
                {
                    "jsonrpc": "2.0",
                    "id": message.get("id"),
                    "error": {
                        "code": zd.HEADER_MISMATCH,
                        "message": "required header missing",
                    },
                },
            )
            return
        if self.require_header is not None:
            header_value = handler.headers.get(self.require_header)
            if header_value is None:
                self.respond_json(
                    handler,
                    {
                        "jsonrpc": "2.0",
                        "id": message.get("id"),
                        "error": {
                            "code": zd.HEADER_MISMATCH,
                            "message": "required header missing",
                        },
                    },
                )
                return
        if self.state_only_rounds:
            self.state_only_rounds -= 1
            self.respond_json(
                handler,
                {
                    "jsonrpc": "2.0",
                    "id": message.get("id"),
                    "result": {
                        "resultType": "input_required",
                        "requestState": "poll-state",
                    },
                },
            )
            return
        if params.get("name") == "needs_input" or self.always_input:
            self.mrtr_calls += 1
            if self.always_input or self.mrtr_calls == 1:
                self.respond_json(
                    handler,
                    {
                        "jsonrpc": "2.0",
                        "id": message.get("id"),
                        "result": {
                            "resultType": "input_required",
                            "inputRequests": {
                                "login": {
                                    "method": "elicitation/create",
                                    "params": {
                                        "message": "Log in",
                                        "requestedSchema": {
                                            "type": "object",
                                            "properties": {"name": {"type": "string"}},
                                        },
                                    },
                                }
                            },
                            "requestState": "opaque-state",
                            "futureInputField": {"kept": True},
                        },
                    },
                )
                return
        self.respond_json(
            handler,
            {
                "jsonrpc": "2.0",
                "id": message.get("id"),
                "result": complete_call_result(),
            },
        )

    def handle_subscription(
        self, handler: BaseHTTPRequestHandler, message: dict[str, Any]
    ) -> None:
        request_id = message.get("id")
        self.start_sse(handler)
        meta = {SUBSCRIPTION_ID_KEY: request_id}
        if self.subscription_final_before_ack:
            self.sse_event(
                handler,
                {
                    "jsonrpc": "2.0",
                    "id": request_id,
                    "result": {"resultType": "complete", "_meta": meta},
                },
            )
            return
        if not self.subscription_before_ack:
            self.sse_event(
                handler,
                {
                    "jsonrpc": "2.0",
                    "method": "notifications/subscriptions/acknowledged",
                    "params": {
                        "_meta": meta,
                        "notifications": {"toolsListChanged": True},
                    },
                },
            )
        notification_id = -1 if self.subscription_wrong_id else request_id
        self.sse_event(
            handler,
            {
                "jsonrpc": "2.0",
                "method": "notifications/tools/list_changed",
                "params": {"_meta": {SUBSCRIPTION_ID_KEY: notification_id}},
            },
        )
        if self.subscription_cancelled:
            self.sse_event(
                handler,
                {
                    "jsonrpc": "2.0",
                    "method": "notifications/cancelled",
                    "params": {
                        "requestId": request_id,
                        "reason": "server shutting down",
                    },
                },
            )
            return
        self.sse_event(
            handler,
            {
                "jsonrpc": "2.0",
                "id": request_id,
                "result": {
                    "resultType": "complete",
                    "_meta": meta,
                },
            },
        )

    def handle_get(self, handler: BaseHTTPRequestHandler) -> None:
        self.respond_json(handler, {"error": "GET not supported"}, status=405)

    def handle_delete(self, handler: BaseHTTPRequestHandler) -> None:
        self.respond_empty(handler, status=200)


class _Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, format: str, *args: Any) -> None:
        return

    @property
    def fake(self) -> V02Server:
        return self.server.fake  # type: ignore[attr-defined]

    def do_POST(self) -> None:  # noqa: N802
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length) if length else b""
        self.fake.record(self, body)
        self.fake.handle_post(self, body)

    def do_GET(self) -> None:  # noqa: N802
        self.fake.record(self, b"")
        self.fake.handle_get(self)

    def do_DELETE(self) -> None:  # noqa: N802
        self.fake.record(self, b"")
        self.fake.handle_delete(self)


@pytest.fixture
def server():
    fake = V02Server()
    fake.start()
    try:
        yield fake
    finally:
        fake.stop()


def _client(server: V02Server, **kwargs: Any) -> zd.MCPClient:
    return zd.MCPClient(server.url, timeout=5.0, **kwargs)


# ── MRTR ──


def test_mrtr_handler_retries_with_input_responses_and_state(server) -> None:
    """Rule MCP-MRTR-RETRY: echo inputResponses and exact requestState."""
    seen: list[zd.InputRequiredResult] = []

    async def body():
        async with _client(server) as client:
            result = await client.call_tool(
                "needs_input",
                {"query": "x"},
                input_handler=lambda required: (
                    seen.append(required)
                    or {"login": {"action": "accept", "content": {"name": "octocat"}}}
                ),
            )
            return result, client.server_info

    result, server_info = run(body())
    assert isinstance(result, zd.CallToolResult)
    assert result.text == "done"
    assert server_info is not None and server_info.name == "call-server"
    assert len(seen) == 1
    assert seen[0].request_state == "opaque-state"
    assert seen[0].input_requests["login"]["method"] == "elicitation/create"
    assert seen[0].extra["futureInputField"] == {"kept": True}
    calls = server.posts_for("tools/call")
    assert len(calls) == 2
    assert calls[0]["body"]["id"] != calls[1]["body"]["id"]
    retry_params = calls[1]["body"]["params"]
    assert retry_params["requestState"] == "opaque-state"
    assert retry_params["inputResponses"]["login"]["action"] == "accept"
    assert retry_params["_meta"] == calls[0]["body"]["params"]["_meta"]
    assert calls[1]["headers"]["mcp-name"] == "needs_input"


def test_mrtr_without_handler_raises_typed_error(server) -> None:
    """Rule MCP-MRTR-ERROR: no handler surfaces the parsed interim result."""

    async def body():
        async with _client(server) as client:
            await client.call_tool("needs_input", {})

    with pytest.raises(zd.MCPInputRequiredError) as excinfo:
        run(body())
    assert excinfo.value.result.request_state == "opaque-state"
    assert "login" in excinfo.value.result.input_requests


def test_mrtr_round_trip_bound(server) -> None:
    """Rule MCP-MRTR-BOUND: max_input_rounds bounds retries after the first call."""
    server.always_input = True
    seen: list[zd.InputRequiredResult] = []

    async def body():
        async with _client(server) as client:
            await client.call_tool(
                "needs_input",
                {},
                max_input_rounds=2,
                input_handler=lambda required: (
                    seen.append(required) or {"login": {"action": "accept"}}
                ),
            )

    with pytest.raises(zd.MCPInputRequiredError) as excinfo:
        run(body())
    assert "2 retries" in str(excinfo.value)
    assert len(seen) == 2
    assert len(server.posts_for("tools/call")) == 3


def test_mrtr_zero_retries_raises_typed_error(server) -> None:
    """Rule MCP-MRTR-BOUND: zero retries accepts the first interim result."""
    seen: list[zd.InputRequiredResult] = []

    async def body():
        async with _client(server) as client:
            await client.call_tool(
                "needs_input",
                {},
                max_input_rounds=0,
                input_handler=lambda required: seen.append(required),
            )

    with pytest.raises(zd.MCPInputRequiredError) as excinfo:
        run(body())
    assert excinfo.value.result.request_state == "opaque-state"
    assert seen == []
    assert len(server.posts_for("tools/call")) == 1


def test_state_only_input_retries_without_handler_and_backs_off(
    server, monkeypatch
) -> None:
    """Rule MCP-MRTR-STATE: requestState-only results retry with bounded backoff."""
    server.state_only_rounds = 4
    delays: list[float] = []

    async def fake_sleep(delay: float) -> None:
        delays.append(delay)

    monkeypatch.setattr(zd.asyncio, "sleep", fake_sleep)

    async def body():
        async with _client(server) as client:
            return await client.call_tool("execute_sql", {"query": "SELECT 1"})

    result = run(body())
    assert result.text == "done"
    calls = server.posts_for("tools/call")
    assert len(calls) == 5
    for retry in calls[1:]:
        assert "inputResponses" not in retry["body"]["params"]
        assert retry["body"]["params"]["requestState"] == "poll-state"
    assert delays == [0.05, 0.1, 0.2, 0.25]


def test_input_required_result_requires_payload() -> None:
    """Rule MCP-MRTR-SHAPE: input_required needs requests or state."""
    with pytest.raises(zd.MCPProtocolError):
        zd.InputRequiredResult.from_dict({"resultType": "input_required"})


def test_mrtr_wire_body_validates_in_official_sdk(server, sdk) -> None:
    """Rule MCP-SDK-MRTR: the retry body matches the official SDK model."""

    async def body():
        async with _client(server) as client:
            await client.call_tool(
                "needs_input",
                {"query": "x"},
                input_handler=lambda required: {"login": {"action": "accept"}},
            )

    run(body())
    calls = server.posts_for("tools/call")
    sdk.types.CallToolRequest.model_validate(calls[1]["body"])
    required = zd.InputRequiredResult.from_dict(
        {
            "resultType": "input_required",
            "inputRequests": {
                "login": {
                    "method": "elicitation/create",
                    "params": {
                        "message": "Log in",
                        "requestedSchema": {
                            "type": "object",
                            "properties": {"name": {"type": "string"}},
                        },
                    },
                }
            },
            "requestState": "opaque",
        }
    )
    sdk.types.InputRequiredResult.model_validate(required.to_dict())


# ── x-mcp-header ──


def test_custom_headers_are_mirrored_from_tool_schema(server) -> None:
    """Rule MCP-HEADER-MIRROR: primitive arguments become Mcp-Param headers."""

    async def body():
        async with _client(server) as client:
            await client.list_tools()
            return await client.call_tool(
                "execute_sql",
                {
                    "region": "us-west1",
                    "limit": 42,
                    "verbose": True,
                    "greeting": "Hello, 世界",
                    "nested": {"tenant": "acme"},
                    "query": "SELECT 1",
                },
            )

    run(body())
    call = server.posts_for("tools/call")[0]
    headers = call["headers"]
    assert headers["mcp-param-region"] == "us-west1"
    assert headers["mcp-param-limit"] == "42"
    assert headers["mcp-param-verbose"] == "true"
    assert headers["mcp-param-greeting"] == "=?base64?SGVsbG8sIOS4lueVjA==?="
    assert headers["mcp-param-tenant"] == "acme"
    assert "mcp-param-query" not in headers
    assert call["body"]["params"]["arguments"]["query"] == "SELECT 1"


def test_missing_annotated_argument_omits_header(server) -> None:
    """Rule MCP-HEADER-OMIT: absent values produce no header."""

    async def body():
        async with _client(server) as client:
            await client.list_tools()
            await client.call_tool("execute_sql", {"query": "SELECT 1"})

    run(body())
    call = server.posts_for("tools/call")[0]
    assert not any(name.startswith("mcp-param-") for name in call["headers"])


def test_null_annotated_argument_omits_header(server) -> None:
    """Rule MCP-HEADER-NULL: a JSON null is absent and produces no header."""

    async def body():
        async with _client(server) as client:
            await client.list_tools()
            await client.call_tool(
                "execute_sql",
                {"region": None, "limit": None, "query": "SELECT 1"},
            )

    run(body())
    call = server.posts_for("tools/call")[0]
    assert not any(name.startswith("mcp-param-") for name in call["headers"])


def test_deep_schema_is_walked_without_recursion() -> None:
    """Rule MCP-HEADER-DEPTH: the annotation walk is iterative."""
    schema: dict[str, Any] = {
        "type": "object",
        "properties": {"leaf": {"type": "string", "x-mcp-header": "Leaf"}},
    }
    for _ in range(1500):
        schema = {"type": "object", "properties": {"child": schema}}
    tool = zd.Tool.from_dict({"name": "deep", "inputSchema": schema})
    assert tool.header_error is None


def test_example_data_is_not_a_header_annotation() -> None:
    """Rule MCP-HEADER-EXAMPLE: instance data does not annotate a property."""
    tool = zd.Tool.from_dict(
        {
            "name": "example",
            "inputSchema": {
                "type": "object",
                "properties": {"query": {"type": "string"}},
                "examples": [{"x-mcp-header": "Query"}],
            },
        }
    )
    assert tool.header_error is None


def test_unanalysable_tool_is_skipped(server, monkeypatch) -> None:
    """Rule MCP-HEADER-GUARD: one bad schema cannot hide the other tools."""
    server.tools = [HEADER_TOOL, {"name": "broken", "inputSchema": {}}]

    def explode(self: zd.Tool) -> str | None:
        if self.name == "broken":
            raise RuntimeError("cannot analyse")
        return None

    monkeypatch.setattr(zd.Tool, "header_error", property(explode))

    async def body():
        async with _client(server) as client:
            return await client.list_tools()

    tools = run(body())
    assert [tool.name for tool in tools] == ["execute_sql"]


def test_invalid_header_tools_are_excluded(server) -> None:
    """Rule MCP-HEADER-REJECT: invalid annotations remove only that tool."""
    server.tools = [
        HEADER_TOOL,
        INVALID_NUMBER_TOOL,
        INVALID_ITEMS_TOOL,
        DUPLICATE_HEADER_TOOL,
    ]

    async def body():
        async with _client(server) as client:
            return await client.list_tools()

    tools = run(body())
    assert [tool.name for tool in tools] == ["execute_sql"]


@pytest.mark.parametrize(
    ("arguments", "header", "expected"),
    [
        ({"limit": 2.0}, "Limit", "2.0"),
        ({"limit": 2**53}, "Limit", "9007199254740992"),
        ({"limit": 10**40}, "Limit", "1" + "0" * 40),
        ({"limit": "7"}, "Limit", "7"),
        ({"limit": 1.5}, "Limit", "1.5"),
        ({"verbose": 1}, "Verbose", "1"),
        ({"verbose": "true"}, "Verbose", "true"),
        ({"region": "café"}, "Region", "=?base64?Y2Fmw6k=?="),
    ],
)
def test_header_scalars_render_like_the_sdk(
    arguments: dict[str, Any], header: str, expected: str
) -> None:
    """Rule MCP-HEADER-SCALAR: scalar values render exactly like the SDK."""
    tool = zd.Tool.from_dict(HEADER_TOOL)
    assert tool.param_headers(arguments) == {f"Mcp-Param-{header}": expected}


@pytest.mark.parametrize(
    "value",
    [{"n": 1}, ["a"], b"bytes"],
)
def test_non_scalar_header_value_is_omitted(value: Any) -> None:
    """Rule MCP-HEADER-SCALAR: values with no rendering produce no header."""
    tool = zd.Tool.from_dict(HEADER_TOOL)
    assert tool.param_headers({"limit": value, "region": ["x"]}) == {}


def test_nullable_type_union_is_rejected_without_crashing(server) -> None:
    """Rule MCP-HEADER-UNION: a list-valued type rejects only its own tool."""
    server.tools = [HEADER_TOOL, NULLABLE_HEADER_TOOL]

    async def body():
        async with _client(server) as client:
            return await client.list_tools()

    tools = run(body())
    assert [tool.name for tool in tools] == ["execute_sql"]
    error = zd.Tool.from_dict(NULLABLE_HEADER_TOOL).header_error
    assert error is not None and "requires type" in error


def test_header_mismatch_refreshes_tools_and_retries(server) -> None:
    """Rule MCP-HEADER-MISMATCH: -32020 triggers tools/list and one retry."""
    server.header_reject_once = True

    async def body():
        async with _client(server) as client:
            await client.list_tools()
            return await client.call_tool(
                "execute_sql", {"region": "us-west1", "query": "SELECT 1"}
            )

    result = run(body())
    assert result.text == "done"
    assert server.tools_calls == 2
    assert len(server.posts_for("tools/call")) == 2


def test_header_mirroring_is_modern_only(server) -> None:
    """Rule MCP-HEADER-MODERN: handshake-era calls never carry Mcp-Param headers."""
    version = zd.HANDSHAKE_PROTOCOL_VERSIONS[0]

    async def body():
        client = zd.MCPClient(server.url, protocol_version=version, timeout=5.0)
        client._initialize_result = zd.InitializeResult(
            protocol_version=version,
            capabilities=zd.ServerCapabilities(tools={}),
        )
        client._modern = False
        client._transport.set_protocol_version(version)
        client._tool_cache["execute_sql"] = zd.Tool.from_dict(HEADER_TOOL)
        try:
            return await client.call_tool(
                "execute_sql",
                {"region": None, "limit": 5, "query": "SELECT 1"},
            )
        finally:
            await client.close()

    result = run(body())
    assert result.text == "done"
    call = server.posts_for("tools/call")[-1]
    assert not any(name.startswith("mcp-param-") for name in call["headers"])


# ── subscriptions/listen ──


def test_subscription_ack_notification_and_clean_close(server) -> None:
    """Rule MCP-SUBSCRIBE: ack, delivery, dispatch and final response."""
    events: list[str] = []

    async def body():
        callbacks: list[str] = []
        async with _client(
            server, on_tools_changed=lambda: callbacks.append("changed")
        ) as client:
            sub = await client.subscribe({"toolsListChanged": True})
            async with sub:
                assert sub.acknowledged is not None
                assert sub.acknowledged.notifications == {"toolsListChanged": True}
                async for message in sub:
                    events.append(message["method"])
            return callbacks, client.tools_changed

    callbacks, tools_changed = run(body())
    assert events == ["notifications/tools/list_changed"]
    assert callbacks == ["changed"]
    assert tools_changed is True
    request = server.posts_for("subscriptions/listen")[0]
    assert request["body"]["params"]["notifications"] == {"toolsListChanged": True}
    assert request["headers"]["mcp-method"] == "subscriptions/listen"
    assert request["headers"]["accept"] == "text/event-stream"


def test_subscription_wire_body_validates_in_official_sdk(server, sdk) -> None:
    """Rule MCP-SDK-SUBSCRIBE: listen params match the official SDK model."""

    async def body():
        async with _client(server) as client:
            sub = await client.subscribe(
                {"toolsListChanged": True, "resourceSubscriptions": ["file:///a"]}
            )
            async with sub:
                async for _ in sub:
                    pass

    run(body())
    request = server.posts_for("subscriptions/listen")[0]
    sdk.types.SubscriptionsListenRequest.model_validate(request["body"])


def test_subscription_notification_before_ack_fails(server) -> None:
    """Rule MCP-SUBSCRIBE-ACK: the acknowledgment must be first."""
    server.subscription_before_ack = True

    async def body():
        async with _client(server) as client:
            await client.subscribe({"toolsListChanged": True})

    with pytest.raises(zd.MCPSubscriptionError):
        run(body())


def test_subscription_wrong_id_fails(server) -> None:
    """Rule MCP-SUBSCRIBE-ID: every message carries the listen request id."""
    server.subscription_wrong_id = True

    async def body():
        async with _client(server) as client:
            sub = await client.subscribe({"toolsListChanged": True})
            async for _ in sub:
                pass

    with pytest.raises(zd.MCPSubscriptionError):
        run(body())


def test_subscription_server_cancellation_ends_cleanly(server) -> None:
    """Rule MCP-SUBSCRIBE-CANCEL: a server cancellation ends the stream."""
    server.subscription_cancelled = True
    events: list[str] = []

    async def body():
        async with _client(server) as client:
            sub = await client.subscribe({"toolsListChanged": True})
            async with sub:
                async for message in sub:
                    events.append(message["method"])
            return sub.cancelled, sub.cancel_reason

    cancelled, reason = run(body())
    assert events == ["notifications/tools/list_changed"]
    assert cancelled is True
    assert reason == "server shutting down"


def test_subscription_final_response_closes_response(server) -> None:
    """Rule MCP-SUBSCRIBE-CLOSE: the final response releases the HTTP body."""
    closed: list[bool] = []

    async def body():
        async with _client(server) as client:
            sub = await client.subscribe({"toolsListChanged": True})
            async for _ in sub:
                pass
            closed.append(sub._response._closed)
            await sub.close()
            closed.append(sub._response._closed)

    run(body())
    assert closed == [True, True]


def test_subscription_stream_ending_before_ack_raises_typed_error(server) -> None:
    """Rule MCP-SUBSCRIBE-ACK: an early final response is a subscription error."""
    server.subscription_final_before_ack = True

    async def body():
        async with _client(server) as client:
            await client.subscribe({"toolsListChanged": True})

    with pytest.raises(zd.MCPSubscriptionError, match="before the acknowledgment"):
        run(body())


def test_subscribe_rejects_unadvertised_capability(server) -> None:
    """Rule MCP-SUBSCRIBE-CAP: the filter must match advertised capabilities."""
    server.advertised_capabilities = {"tools": {"listChanged": True}}

    async def body():
        async with _client(server) as client:
            await client.subscribe({"promptsListChanged": True})

    with pytest.raises(zd.MCPCapabilityError, match="prompts"):
        run(body())


def test_subscribe_requires_resource_subscribe_subcapability(server) -> None:
    """Rule MCP-SUBSCRIBE-CAP: URI subscriptions need resources.subscribe."""
    server.advertised_capabilities = {"resources": {"listChanged": True}}

    async def body():
        async with _client(server) as client:
            await client.subscribe(
                {"resourceSubscriptions": ["file:///project/config.json"]}
            )

    with pytest.raises(zd.MCPCapabilityError, match=r"resources\.subscribe"):
        run(body())


def test_subscription_requires_modern_protocol() -> None:
    """Rule MCP-SUBSCRIBE-MODERN: the listen RPC is modern-only."""
    version = zd.HANDSHAKE_PROTOCOL_VERSIONS[0]
    client = zd.MCPClient("http://127.0.0.1:1/mcp", protocol_version=version)
    client._initialize_result = zd.InitializeResult(protocol_version=version)
    client._modern = False
    client._transport.set_protocol_version(version)

    async def body():
        await client.subscribe({"toolsListChanged": True})

    with pytest.raises(zd.MCPCapabilityError):
        run(body())


# ── metadata, log level and cache ──


def test_ordinary_result_server_info_is_recorded(server) -> None:
    """Rule MCP-META-SERVERINFO: ordinary results update server_info."""

    async def body():
        async with _client(server) as client:
            await client.list_tools()
            listed = client.server_info
            await client.call_tool("execute_sql", {"query": "SELECT 1"})
            return listed, client.server_info

    listed, called = run(body())
    assert listed is not None and listed.name == "list-server"
    assert called is not None and called.name == "call-server"


def test_default_and_per_request_log_level(server) -> None:
    """Rule MCP-META-LOGLEVEL: default and override reach request _meta."""

    async def body():
        async with _client(server, default_log_level="debug") as client:
            await client.list_tools()
            await client.list_tools(log_level="error")

    run(body())
    posts = server.posts_for("tools/list")
    assert posts[0]["body"]["params"]["_meta"][LOG_LEVEL_KEY] == "debug"
    assert posts[1]["body"]["params"]["_meta"][LOG_LEVEL_KEY] == "error"


def test_invalid_log_level_rejected() -> None:
    """Rule MCP-META-LOGLEVEL-VALID: unknown levels are rejected."""
    with pytest.raises(ValueError):
        zd.MCPClient("http://127.0.0.1:1/mcp", default_log_level="verbose")


def test_cache_hint_ttl_and_scope() -> None:
    """Rule MCP-CACHE-TTL: absent and negative TTLs are immediately stale."""
    page = zd.ListToolsResult.from_dict(
        {"tools": [], "ttlMs": -5, "cacheScope": "private"}
    )
    assert page.cache_hint.effective_ttl_ms == 0
    assert page.cache_hint.is_fresh() is False
    assert page.cache_hint.is_private is True

    fresh = zd.CacheHint(ttl_ms=1000, scope="public")
    assert fresh.is_fresh(now=fresh.received_at + 0.5) is True
    assert fresh.is_fresh(now=fresh.received_at + 1.5) is False
    assert fresh.is_public is True
    assert fresh.has_known_scope is True

    unknown = zd.CacheHint(ttl_ms=1000, scope="shared")
    assert unknown.has_known_scope is False
    assert unknown.is_public is False
    assert unknown.is_private is False
    assert zd.CacheHint(ttl_ms=1000).has_known_scope is False


def test_unknown_result_type_is_rejected(server) -> None:
    """Rule MCP-RESULT-TYPE: unrecognized resultType values are invalid."""

    def handle(handler: BaseHTTPRequestHandler, message: dict[str, Any]) -> None:
        server.respond_json(
            handler,
            {
                "jsonrpc": "2.0",
                "id": message.get("id"),
                "result": {"resultType": "future_type", "content": []},
            },
        )

    server.handle_tools_call = handle  # type: ignore[method-assign]

    async def body():
        async with _client(server) as client:
            await client.call_tool("execute_sql", {})

    with pytest.raises(zd.MCPProtocolError):
        run(body())
