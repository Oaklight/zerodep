"""Conformance tests for the MCP 0.4.3 capability and cancellation fixes.

The rules are grounded in MCP 2026-07-28:

* a client must not declare a capability it cannot serve, and a server must
  not rely on an undeclared capability;
* a server tears down a ``subscriptions/listen`` stream with
  ``notifications/cancelled`` carrying the listen request id and an optional
  human-readable ``reason``.

Each test names the rule it enforces in its docstring.
"""

from __future__ import annotations

import asyncio
import importlib.util
import json
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

import pytest

_THIS_DIR = Path(__file__).resolve().parent


def _load_zerodep_mcp():
    spec = importlib.util.spec_from_file_location(
        "zerodep_mcp_v04_conformance", _THIS_DIR / "mcp.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


zd = _load_zerodep_mcp()

# Pinned wire keys from the 2026-07-28 revision.
CLIENT_CAPABILITIES_KEY = "io.modelcontextprotocol/clientCapabilities"
SUBSCRIPTION_ID_KEY = "io.modelcontextprotocol/subscriptionId"
SERVER_INFO_KEY = "io.modelcontextprotocol/serverInfo"


def run(coro):
    return asyncio.run(coro)


class V04Server:
    """Small 2026-07-28 server covering discovery and cancellation."""

    def __init__(self) -> None:
        self.requests: list[dict[str, Any]] = []
        self.lock = threading.Lock()
        # "reason" | "noreason" | "other"
        self.cancel_mode = "reason"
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
                    "capabilities": {"tools": {"listChanged": True}},
                    "instructions": "v0.4.3 conformance server",
                    "ttlMs": 1000,
                    "cacheScope": "public",
                    "_meta": {
                        SERVER_INFO_KEY: {"name": "v04-server", "version": "0.4.3"}
                    },
                },
            },
        )

    def handle_subscription(
        self, handler: BaseHTTPRequestHandler, message: dict[str, Any]
    ) -> None:
        request_id = message.get("id")
        meta = {SUBSCRIPTION_ID_KEY: request_id}
        self.start_sse(handler)
        self.sse_event(
            handler,
            {
                "jsonrpc": "2.0",
                "method": "notifications/subscriptions/acknowledged",
                "params": {"_meta": meta, "notifications": {"toolsListChanged": True}},
            },
        )
        self.sse_event(
            handler,
            {
                "jsonrpc": "2.0",
                "method": "notifications/tools/list_changed",
                "params": {"_meta": meta},
            },
        )
        if self.cancel_mode == "untagged_then_reason":
            # A notification sharing this transport but addressed to no
            # subscription at all (e.g. server-side logging) -- must not
            # kill the stream before the real cancellation arrives.
            self.sse_event(
                handler,
                {
                    "jsonrpc": "2.0",
                    "method": "notifications/message",
                    "params": {"level": "info", "data": "unrelated log line"},
                },
            )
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
        elif self.cancel_mode == "reason_as_string_id":
            self.sse_event(
                handler,
                {
                    "jsonrpc": "2.0",
                    "method": "notifications/cancelled",
                    "params": {
                        "requestId": str(request_id),
                        "reason": "server shutting down",
                    },
                },
            )
        elif self.cancel_mode == "reason":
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
        elif self.cancel_mode == "noreason":
            self.sse_event(
                handler,
                {
                    "jsonrpc": "2.0",
                    "method": "notifications/cancelled",
                    "params": {"requestId": request_id},
                },
            )
        else:
            self.sse_event(
                handler,
                {
                    "jsonrpc": "2.0",
                    "method": "notifications/cancelled",
                    "params": {"requestId": "srv-other", "reason": "not yours"},
                },
            )

    def handle_get(self, handler: BaseHTTPRequestHandler) -> None:
        self.respond_json(handler, {"error": "GET not supported"}, status=405)

    def handle_delete(self, handler: BaseHTTPRequestHandler) -> None:
        self.respond_json(handler, {"error": "DELETE not supported"}, status=405)


class _Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, format: str, *args: Any) -> None:
        return

    @property
    def fake(self) -> V04Server:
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
    fake = V04Server()
    fake.start()
    try:
        yield fake
    finally:
        fake.stop()


def _client(server: V04Server, **kwargs: Any) -> zd.MCPClient:
    return zd.MCPClient(server.url, timeout=5.0, **kwargs)


# ── capability negotiation ──


@pytest.mark.parametrize("capability", ["roots", "sampling", "elicitation"])
def test_capability_guard_rejects_unserved(capability: str) -> None:
    """Rule MCP-CAP-GUARD: a client must not declare a capability it cannot serve."""
    capabilities = zd.ClientCapabilities(**{capability: {}})
    with pytest.raises(ValueError, match=capability) as excinfo:
        zd.MCPClient(
            "http://127.0.0.1:1/mcp",
            capabilities=capabilities,
        )
    assert "cannot answer server-initiated requests" in str(excinfo.value)


def test_capability_default_is_empty(server: V04Server) -> None:
    """Rule MCP-CAP-DEFAULT: an unconfigured client declares no capabilities."""
    assert zd.ClientCapabilities().to_dict() == {}

    async def body():
        async with _client(server) as client:
            await client.initialize()

    run(body())
    discover = server.posts_for("server/discover")
    assert len(discover) == 1
    meta = discover[0]["body"]["params"]["_meta"]
    assert meta[CLIENT_CAPABILITIES_KEY] == {}


def test_capability_extra_echoed(server: V04Server) -> None:
    """Rule MCP-CAP-EXTRA: unknown capability fields are echoed unchanged."""
    capabilities = zd.ClientCapabilities(extra={"x-demo": {}})
    assert capabilities.to_dict() == {"x-demo": {}}

    async def body():
        async with _client(server, capabilities=capabilities) as client:
            await client.initialize()

    run(body())
    discover = server.posts_for("server/discover")
    assert len(discover) == 1
    meta = discover[0]["body"]["params"]["_meta"]
    assert meta[CLIENT_CAPABILITIES_KEY] == {"x-demo": {}}


# ── server-initiated cancellation of subscriptions/listen ──


def test_subscription_cancel_with_reason(server: V04Server) -> None:
    """Rule MCP-SUB-CANCEL: a matching cancellation ends iteration cleanly."""
    server.cancel_mode = "reason"
    events: list[str] = []
    closed: list[bool] = []

    async def body():
        async with _client(server) as client:
            sub = await client.subscribe({"toolsListChanged": True})
            async with sub:
                async for message in sub:
                    events.append(message["method"])
                closed.append(sub._response._closed)
            return sub.cancelled, sub.cancel_reason

    cancelled, reason = run(body())
    assert events == ["notifications/tools/list_changed"]
    assert cancelled is True
    assert reason == "server shutting down"
    assert closed == [True]
    assert len(server.posts_for("subscriptions/listen")) == 1


def test_subscription_cancel_without_reason(server: V04Server) -> None:
    """Rule MCP-SUB-CANCEL-NOREASON: the reason field is optional."""
    server.cancel_mode = "noreason"
    events: list[str] = []
    closed: list[bool] = []

    async def body():
        async with _client(server) as client:
            sub = await client.subscribe({"toolsListChanged": True})
            async with sub:
                async for message in sub:
                    events.append(message["method"])
                closed.append(sub._response._closed)
            return sub.cancelled, sub.cancel_reason

    cancelled, reason = run(body())
    assert events == ["notifications/tools/list_changed"]
    assert cancelled is True
    assert reason is None
    assert closed == [True]


def test_subscription_cancel_other_request_id(server: V04Server) -> None:
    """Rule MCP-SUB-CANCEL-OTHER: only the listen request id is cancelled."""
    server.cancel_mode = "other"
    subscriptions: list[zd.Subscription] = []

    async def body():
        async with _client(server) as client:
            sub = await client.subscribe({"toolsListChanged": True})
            subscriptions.append(sub)
            async with sub:
                async for _ in sub:
                    pass

    with pytest.raises(zd.MCPSubscriptionError):
        run(body())
    assert len(subscriptions) == 1
    assert subscriptions[0].cancelled is False
    assert subscriptions[0].cancel_reason is None


# ── capability guard: extra= bypass and the tasks capability (PR #346-area
# post-merge review, fixed without a separate issue filed) ──


def test_capability_guard_rejects_tasks() -> None:
    """Rule MCP-CAP-GUARD-TASKS: nothing serves tasks/get|result|cancel."""
    capabilities = zd.ClientCapabilities(tasks={})
    with pytest.raises(ValueError, match="tasks"):
        zd.MCPClient("http://127.0.0.1:1/mcp", capabilities=capabilities)


@pytest.mark.parametrize("capability", ["roots", "sampling", "elicitation", "tasks"])
def test_capability_guard_rejects_unserved_smuggled_via_extra(capability: str) -> None:
    """Rule MCP-CAP-GUARD-EXTRA: extra= cannot smuggle a guarded capability.

    ``to_dict()`` lays ``extra`` down first and only overwrites a key with a
    named attribute when that attribute is not ``None`` -- so
    ``extra={"sampling": {}}`` has ``capabilities.sampling is None`` (passes
    an attribute-only check) while the capability still reaches the wire.
    """
    capabilities = zd.ClientCapabilities(extra={capability: {}})
    assert getattr(capabilities, capability) is None
    assert capability in capabilities.to_dict()
    with pytest.raises(ValueError, match=capability):
        zd.MCPClient("http://127.0.0.1:1/mcp", capabilities=capabilities)


def test_capability_extra_unguarded_field_still_allowed() -> None:
    """Rule MCP-CAP-GUARD-EXTRA-SAFE: an unguarded extra field is unaffected."""
    capabilities = zd.ClientCapabilities(extra={"x-demo": {}})
    zd.MCPClient("http://127.0.0.1:1/mcp", capabilities=capabilities)  # no raise


# ── subscription notifications with no subscription id, and requestId
# type mismatches on cancellation (post-merge review) ──


def test_subscription_tolerates_untagged_notification(server: V04Server) -> None:
    """Rule MCP-SUB-UNTAGGED: a notification with no subscription id at all
    (e.g. server-side logging sharing this transport) is skipped, not fatal.
    """
    server.cancel_mode = "untagged_then_reason"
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


def test_subscription_cancel_matches_string_request_id(server: V04Server) -> None:
    """Rule MCP-SUB-CANCEL-IDTYPE: a server's string echo of an int id still
    matches -- JSON-RPC ids may legally be either form.
    """
    server.cancel_mode = "reason_as_string_id"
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


# ── server-initiated cancellation of a plain (non-subscription) request ──


def test_dispatch_cancels_pending_plain_request() -> None:
    """Rule MCP-REQ-CANCEL: notifications/cancelled for a plain in-flight
    request fails its future with MCPRequestCancelled instead of leaving
    it pending until the caller's own timeout.
    """
    transport = zd.StdioTransport("python", ["-c", "pass"])
    loop = asyncio.new_event_loop()
    try:
        future = loop.create_future()
        transport._pending[3] = future
        transport._dispatch(
            {
                "jsonrpc": "2.0",
                "method": "notifications/cancelled",
                "params": {"requestId": "3", "reason": "shutting down"},
            }
        )
        assert 3 not in transport._pending
        assert future.done()
        with pytest.raises(zd.MCPRequestCancelled, match="shutting down"):
            future.result()
    finally:
        loop.close()


def test_dispatch_ignores_cancellation_for_unknown_request_id() -> None:
    """A cancellation for a request id this transport has no record of is a
    no-op, not an error -- it may belong to a request that already
    completed or to a different client entirely."""
    transport = zd.StdioTransport("python", ["-c", "pass"])
    loop = asyncio.new_event_loop()
    try:
        future = loop.create_future()
        transport._pending[3] = future
        transport._dispatch(
            {
                "jsonrpc": "2.0",
                "method": "notifications/cancelled",
                "params": {"requestId": 99, "reason": "not yours"},
            }
        )
        assert 3 in transport._pending
        assert not future.done()
    finally:
        loop.close()
