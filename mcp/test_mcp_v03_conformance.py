"""Conformance tests for the MCP 0.3 resources, prompts and completion client."""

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
        "zerodep_mcp_v03_conformance", _THIS_DIR / "mcp.py"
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


def _discover_result(capabilities: dict[str, Any]) -> dict[str, Any]:
    return {
        "resultType": "complete",
        "supportedVersions": [zd.LATEST_PROTOCOL_VERSION],
        "capabilities": capabilities,
        "instructions": "v0.3 server",
        "ttlMs": 1000,
        "cacheScope": "private",
        "_meta": {
            SERVER_INFO_KEY: {"name": "v03-server", "version": "3.0.0"},
        },
    }


class V03Server:
    """Small 2026-07-28 server covering resources, prompts and completion."""

    def __init__(self) -> None:
        self.requests: list[dict[str, Any]] = []
        self.lock = threading.Lock()
        self.capabilities: dict[str, Any] = {
            "tools": {},
            "resources": {"listChanged": True, "subscribe": True},
            "prompts": {"listChanged": True},
            "completions": {},
        }
        self.resources_calls = 0
        self.templates_calls = 0
        self.read_calls = 0
        self.prompts_calls = 0
        self.get_prompt_calls = 0
        self.completion_calls = 0
        self.always_input = False
        self.completion_values = ["python", "pytorch"]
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

    def posts_for(self, method: str) -> list[dict[str, Any]]:
        with self.lock:
            return [
                entry
                for entry in self.requests
                if entry["method"] == "POST"
                and isinstance(entry["body"], dict)
                and entry["body"].get("method") == method
            ]

    def respond_json(
        self, handler: BaseHTTPRequestHandler, payload: Any, *, status: int = 200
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

    def respond_result(
        self, handler: BaseHTTPRequestHandler, message: dict[str, Any], result: Any
    ) -> None:
        self.respond_json(
            handler,
            {"jsonrpc": "2.0", "id": message.get("id"), "result": result},
        )

    def handle_post(self, handler: BaseHTTPRequestHandler, body: bytes) -> None:
        message = json.loads(body) if body else {}
        method = message.get("method")
        if method == "server/discover":
            self.handle_discover(handler, message)
        elif method == "resources/list":
            self.handle_resources_list(handler, message)
        elif method == "resources/templates/list":
            self.handle_templates_list(handler, message)
        elif method == "resources/read":
            self.handle_read_resource(handler, message)
        elif method == "prompts/list":
            self.handle_prompts_list(handler, message)
        elif method == "prompts/get":
            self.handle_get_prompt(handler, message)
        elif method == "completion/complete":
            self.handle_complete(handler, message)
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
        self.respond_result(handler, message, _discover_result(self.capabilities))

    def handle_resources_list(
        self, handler: BaseHTTPRequestHandler, message: dict[str, Any]
    ) -> None:
        self.resources_calls += 1
        cursor = (message.get("params") or {}).get("cursor")
        if cursor is None:
            result = {
                "resultType": "complete",
                "resources": [
                    {
                        "uri": "file:///a.txt",
                        "name": "a.txt",
                        "title": "A",
                        "mimeType": "text/plain",
                        "size": 3,
                        "annotations": {"audience": ["user"]},
                        "_meta": {"kept": True},
                        "futureResource": {"kept": True},
                    }
                ],
                "nextCursor": "cursor-2",
                "ttlMs": 1200,
                "cacheScope": "public",
                "futureListField": "kept",
            }
        else:
            assert cursor == "cursor-2"
            result = {
                "resultType": "complete",
                "resources": [
                    {
                        "uri": "resource://b",
                        "name": "b",
                        "size": 0,
                    }
                ],
                "ttlMs": 1200,
                "cacheScope": "public",
            }
        self.respond_result(handler, message, result)

    def handle_templates_list(
        self, handler: BaseHTTPRequestHandler, message: dict[str, Any]
    ) -> None:
        self.templates_calls += 1
        self.respond_result(
            handler,
            message,
            {
                "resultType": "complete",
                "resourceTemplates": [
                    {
                        "uriTemplate": "file:///{path}",
                        "name": "file",
                        "mimeType": "text/plain",
                        "futureTemplate": {"kept": True},
                    }
                ],
                "ttlMs": 500,
                "cacheScope": "private",
            },
        )

    def handle_read_resource(
        self, handler: BaseHTTPRequestHandler, message: dict[str, Any]
    ) -> None:
        self.read_calls += 1
        params = message.get("params") or {}
        uri = params.get("uri")
        if uri == "resource://mrtr":
            if self.always_input or self.read_calls == 1:
                self.respond_result(
                    handler,
                    message,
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
                        "requestState": "read-state",
                    },
                )
                return
            assert params.get("requestState") == "read-state"
            assert params.get("inputResponses") == {
                "login": {"action": "accept", "content": {"name": "octocat"}}
            }
            text = "resolved"
        elif uri == "resource://blob":
            self.respond_result(
                handler,
                message,
                {
                    "resultType": "complete",
                    "contents": [
                        {
                            "uri": uri,
                            "mimeType": "image/png",
                            "blob": "aGVsbG8=",
                        }
                    ],
                    "ttlMs": 5000,
                    "cacheScope": "private",
                },
            )
            return
        else:
            text = "hello"
        self.respond_result(
            handler,
            message,
            {
                "resultType": "complete",
                "contents": [
                    {
                        "uri": uri,
                        "mimeType": "text/plain",
                        "text": text,
                        "_meta": {"contentKept": True},
                        "futureContent": "kept",
                    }
                ],
                "ttlMs": 2500,
                "cacheScope": "public",
                "futureReadField": {"kept": True},
            },
        )

    def handle_prompts_list(
        self, handler: BaseHTTPRequestHandler, message: dict[str, Any]
    ) -> None:
        self.prompts_calls += 1
        cursor = (message.get("params") or {}).get("cursor")
        if cursor is None:
            result = {
                "resultType": "complete",
                "prompts": [
                    {
                        "name": "code_review",
                        "title": "Code review",
                        "description": "Review code",
                        "arguments": [
                            {
                                "name": "code",
                                "description": "Code to review",
                                "required": True,
                            }
                        ],
                        "futurePrompt": {"kept": True},
                    }
                ],
                "nextCursor": "prompt-2",
                "ttlMs": 700,
                "cacheScope": "public",
            }
        else:
            assert cursor == "prompt-2"
            result = {
                "resultType": "complete",
                "prompts": [{"name": "summarize"}],
            }
        self.respond_result(handler, message, result)

    def handle_get_prompt(
        self, handler: BaseHTTPRequestHandler, message: dict[str, Any]
    ) -> None:
        self.get_prompt_calls += 1
        params = message.get("params") or {}
        name = params.get("name")
        if name == "needs_input":
            if self.always_input or self.get_prompt_calls == 1:
                self.respond_result(
                    handler,
                    message,
                    {
                        "resultType": "input_required",
                        "inputRequests": {
                            "login": {"method": "elicitation/create", "params": {}}
                        },
                        "requestState": "prompt-state",
                    },
                )
                return
            assert params.get("requestState") == "prompt-state"
            assert params.get("inputResponses") == {
                "login": {"action": "accept", "content": {"name": "octocat"}}
            }
        self.respond_result(
            handler,
            message,
            {
                "resultType": "complete",
                "description": "Resolved prompt",
                "messages": [
                    {
                        "role": "user",
                        "content": {"type": "text", "text": "Review this"},
                    },
                    {
                        "role": "assistant",
                        "content": {
                            "type": "resource",
                            "resource": {
                                "uri": "resource://embedded",
                                "mimeType": "text/plain",
                                "text": "embedded",
                            },
                        },
                        "futureMessage": {"kept": True},
                    },
                ],
                "futurePromptResult": "kept",
            },
        )

    def handle_complete(
        self, handler: BaseHTTPRequestHandler, message: dict[str, Any]
    ) -> None:
        self.completion_calls += 1
        self.respond_result(
            handler,
            message,
            {
                "resultType": "complete",
                "completion": {
                    "values": self.completion_values,
                    "total": len(self.completion_values) + 3,
                    "hasMore": True,
                    "futureCompletion": "kept",
                },
                "futureCompleteResult": {"kept": True},
            },
        )


class _Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    @property
    def fake(self) -> V03Server:
        return self.server.fake  # type: ignore[attr-defined]

    def do_POST(self) -> None:  # noqa: N802
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length) if length else b""
        self.fake.record(self, body)
        self.fake.handle_post(self, body)

    def log_message(self, *args: Any) -> None:
        return


@pytest.fixture
def server():
    fake = V03Server()
    fake.start()
    try:
        yield fake
    finally:
        fake.stop()


def _client(server: V03Server, **kwargs: Any) -> zd.MCPClient:
    return zd.MCPClient(server.url, timeout=5.0, **kwargs)


def _assert_modern_meta(body: dict[str, Any]) -> None:
    meta = body["params"]["_meta"]
    assert meta[zd.PROTOCOL_VERSION_META_KEY] == zd.LATEST_PROTOCOL_VERSION
    assert zd.CLIENT_INFO_META_KEY in meta
    assert zd.CLIENT_CAPABILITIES_META_KEY in meta


# ── resources ──


def test_resources_list_paginates_and_cache_hint(server) -> None:
    """Rule MCP-RES-LIST: follow nextCursor and expose the cache hint."""

    async def main() -> None:
        async with _client(server) as client:
            page = await client.list_resources_page()
            assert page.next_cursor == "cursor-2"
            assert page.resources[0].uri == "file:///a.txt"
            assert page.resources[0].size == 3
            assert page.resources[0].meta == {"kept": True}
            assert page.resources[0].extra["futureResource"] == {"kept": True}
            assert page.extra["futureListField"] == "kept"
            assert page.cache_hint.effective_ttl_ms == 1200
            assert page.cache_hint.is_public
            assert page.cache_hint.is_fresh()

            resources = await client.list_resources()
            assert [item.uri for item in resources] == [
                "file:///a.txt",
                "resource://b",
            ]
            assert server.resources_calls == 3

    run(main())


def test_resources_list_wire_body_validates_in_official_sdk(server, sdk) -> None:
    """Rule MCP-RES-LIST-WIRE: the request matches the official SDK shape."""

    async def main() -> None:
        async with _client(server) as client:
            await client.list_resources_page("cursor-2")

    run(main())
    request = server.posts_for("resources/list")[-1]
    sdk.types.ListResourcesRequest.model_validate(request["body"])
    _assert_modern_meta(request["body"])
    assert request["headers"]["mcp-method"] == "resources/list"


def test_resource_templates_list_and_extra_retention(server) -> None:
    """Rule MCP-RES-TEMPLATES: parse templates and retain unknown fields."""

    async def main() -> None:
        async with _client(server) as client:
            templates = await client.list_resource_templates()
            assert len(templates) == 1
            assert templates[0].uri_template == "file:///{path}"
            assert templates[0].extra["futureTemplate"] == {"kept": True}

    run(main())
    request = server.posts_for("resources/templates/list")[-1]
    assert request["body"]["params"]["_meta"][zd.PROTOCOL_VERSION_META_KEY]


def test_resource_templates_wire_body_validates_in_official_sdk(server, sdk) -> None:
    """Rule MCP-RES-TEMPLATES-WIRE: the request matches the SDK request type."""

    async def main() -> None:
        async with _client(server) as client:
            await client.list_resource_templates_page("cursor-2")

    run(main())
    request = server.posts_for("resources/templates/list")[-1]
    sdk.types.ListResourceTemplatesRequest.model_validate(request["body"])
    assert request["body"]["params"]["cursor"] == "cursor-2"


def test_read_text_resource(server) -> None:
    """Rule MCP-RES-READ-TEXT: text contents and cache hints are exposed."""

    async def main() -> None:
        async with _client(server) as client:
            result = await client.read_resource("file:///a.txt")
            assert result.text == "hello"
            assert result.contents[0].is_text
            assert not result.contents[0].is_blob
            assert result.contents[0].extra["futureContent"] == "kept"
            assert result.extra["futureReadField"] == {"kept": True}
            assert result.cache_hint.effective_ttl_ms == 2500
            assert result.cache_hint.is_public

    run(main())
    request = server.posts_for("resources/read")[-1]
    assert request["headers"]["mcp-name"] == "file:///a.txt"


def test_read_binary_resource(server) -> None:
    """Rule MCP-RES-READ-BLOB: base64 blobs are preserved and flagged."""

    async def main() -> None:
        async with _client(server) as client:
            result = await client.read_resource("resource://blob")
            assert result.contents[0].is_blob
            assert not result.contents[0].is_text
            assert result.contents[0].blob == "aGVsbG8="
            with pytest.raises(ValueError):
                _ = result.text

    run(main())


def test_read_resource_mrtr_retry(server) -> None:
    """Rule MCP-RES-READ-MRTR: retry with inputResponses and requestState."""

    async def main() -> None:
        async with _client(server) as client:
            result = await client.read_resource(
                "resource://mrtr",
                input_handler=lambda required: {
                    "login": {
                        "action": "accept",
                        "content": {"name": "octocat"},
                    }
                },
            )
            assert result.text == "resolved"
            assert server.read_calls == 2

    run(main())


def test_read_resource_mrtr_wire_validates_in_official_sdk(server, sdk) -> None:
    """Rule MCP-RES-READ-MRTR-WIRE: the retry matches the SDK request type."""

    async def main() -> None:
        async with _client(server) as client:
            await client.read_resource(
                "resource://mrtr",
                input_handler=lambda required: (
                    required.input_requests
                    and {
                        "login": {
                            "action": "accept",
                            "content": {"name": "octocat"},
                        }
                    }
                ),
            )

    run(main())
    retry = server.posts_for("resources/read")[-1]
    sdk.types.ReadResourceRequest.model_validate(retry["body"])
    assert retry["body"]["params"]["requestState"] == "read-state"


def test_read_resource_without_handler_raises(server) -> None:
    """Rule MCP-RES-READ-MRTR-ERR: no handler surfaces the typed interim result."""

    async def main() -> None:
        async with _client(server) as client:
            with pytest.raises(zd.MCPInputRequiredError) as exc_info:
                await client.read_resource("resource://mrtr")
            assert exc_info.value.result.request_state == "read-state"
            assert "login" in exc_info.value.result.input_requests

    run(main())


def test_resources_capability_required(server) -> None:
    """Rule MCP-RES-CAP: resources methods require the server capability."""
    server.capabilities = {"tools": {}, "prompts": {}, "completions": {}}

    async def main() -> None:
        async with _client(server) as client:
            with pytest.raises(zd.MCPCapabilityError):
                await client.list_resources()
            with pytest.raises(zd.MCPCapabilityError):
                await client.list_resource_templates()
            with pytest.raises(zd.MCPCapabilityError):
                await client.read_resource("file:///a.txt")

    run(main())


def test_resources_cursor_loop_detected(server) -> None:
    """Rule MCP-RES-LIST-LOOP: a repeated cursor is a protocol error."""

    def repeated(handler, message):
        server.respond_result(
            handler,
            message,
            {
                "resultType": "complete",
                "resources": [],
                "nextCursor": "same",
            },
        )

    server.handle_resources_list = repeated  # type: ignore[method-assign]

    async def main() -> None:
        async with _client(server) as client:
            with pytest.raises(zd.MCPProtocolError, match="repeated cursor"):
                await client.list_resources(max_pages=3)

    run(main())


# ── prompts ──


def test_prompts_list_paginates(server) -> None:
    """Rule MCP-PROMPT-LIST: follow nextCursor and keep prompt arguments."""

    async def main() -> None:
        async with _client(server) as client:
            page = await client.list_prompts_page()
            assert page.next_cursor == "prompt-2"
            assert page.prompts[0].name == "code_review"
            assert page.prompts[0].arguments[0].required is True
            assert page.prompts[0].extra["futurePrompt"] == {"kept": True}
            assert page.cache_hint.effective_ttl_ms == 700

            prompts = await client.list_prompts()
            assert [prompt.name for prompt in prompts] == [
                "code_review",
                "summarize",
            ]

    run(main())


def test_prompts_list_wire_body_validates_in_official_sdk(server, sdk) -> None:
    """Rule MCP-PROMPT-LIST-WIRE: the request matches the SDK request type."""

    async def main() -> None:
        async with _client(server) as client:
            await client.list_prompts_page("prompt-2")

    run(main())
    request = server.posts_for("prompts/list")[-1]
    sdk.types.ListPromptsRequest.model_validate(request["body"])
    assert request["body"]["params"]["cursor"] == "prompt-2"


def test_get_prompt_text_and_embedded_resource(server) -> None:
    """Rule MCP-PROMPT-GET: parse text and embedded resource content."""

    async def main() -> None:
        async with _client(server) as client:
            result = await client.get_prompt("code_review", {"code": "print(1)"})
            assert result.description == "Resolved prompt"
            assert result.messages[0].role == "user"
            assert result.messages[0].content.text == "Review this"
            assert result.messages[1].content.type == "resource"
            assert result.messages[1].content.resource == {
                "uri": "resource://embedded",
                "mimeType": "text/plain",
                "text": "embedded",
            }
            assert result.messages[1].extra["futureMessage"] == {"kept": True}
            assert result.extra["futurePromptResult"] == "kept"

    run(main())
    request = server.posts_for("prompts/get")[-1]
    assert request["headers"]["mcp-name"] == "code_review"


def test_get_prompt_mrtr_retry(server) -> None:
    """Rule MCP-PROMPT-GET-MRTR: prompts/get retries input_required."""

    async def main() -> None:
        async with _client(server) as client:
            result = await client.get_prompt(
                "needs_input",
                input_handler=lambda required: {
                    "login": {
                        "action": "accept",
                        "content": {"name": "octocat"},
                    }
                },
            )
            assert result.messages[0].content.text == "Review this"
            assert server.get_prompt_calls == 2

    run(main())


def test_get_prompt_wire_body_validates_in_official_sdk(server, sdk) -> None:
    """Rule MCP-PROMPT-GET-WIRE: the request matches the SDK request type."""

    async def main() -> None:
        async with _client(server) as client:
            await client.get_prompt("code_review", {"code": "print(1)"})

    run(main())
    request = server.posts_for("prompts/get")[-1]
    sdk.types.GetPromptRequest.model_validate(request["body"])
    assert request["body"]["params"]["arguments"] == {"code": "print(1)"}


def test_prompts_capability_required(server) -> None:
    """Rule MCP-PROMPT-CAP: prompts methods require the server capability."""
    server.capabilities = {"tools": {}, "resources": {}, "completions": {}}

    async def main() -> None:
        async with _client(server) as client:
            with pytest.raises(zd.MCPCapabilityError):
                await client.list_prompts()
            with pytest.raises(zd.MCPCapabilityError):
                await client.get_prompt("code_review")

    run(main())


def test_get_prompt_rejects_non_string_arguments(server) -> None:
    """Rule MCP-PROMPT-ARGS: prompt arguments must be strings."""

    async def main() -> None:
        async with _client(server) as client:
            with pytest.raises(ValueError):
                await client.get_prompt("code_review", {"code": 1})  # type: ignore[dict-item]

    run(main())


# ── completion ──


def test_complete_prompt_with_context(server) -> None:
    """Rule MCP-COMPLETE-PROMPT: ref/prompt carries argument and context."""

    async def main() -> None:
        async with _client(server) as client:
            result = await client.complete_prompt(
                "code_review",
                "language",
                "py",
                context={"framework": "flask"},
            )
            assert result.completion.values == ["python", "pytorch"]
            assert result.completion.total == 5
            assert result.completion.has_more is True
            assert result.completion.extra["futureCompletion"] == "kept"
            assert result.extra["futureCompleteResult"] == {"kept": True}

    run(main())
    request = server.posts_for("completion/complete")[-1]
    params = request["body"]["params"]
    assert params["ref"] == {"type": "ref/prompt", "name": "code_review"}
    assert params["argument"] == {"name": "language", "value": "py"}
    assert params["context"] == {"arguments": {"framework": "flask"}}


def test_complete_resource_template(server) -> None:
    """Rule MCP-COMPLETE-RESOURCE: ref/resource uses the URI template."""

    async def main() -> None:
        async with _client(server) as client:
            result = await client.complete_resource_template(
                "file:///{path}", "path", "src"
            )
            assert result.completion.values == ["python", "pytorch"]

    run(main())
    request = server.posts_for("completion/complete")[-1]
    assert request["body"]["params"]["ref"] == {
        "type": "ref/resource",
        "uri": "file:///{path}",
    }


def test_completion_wire_body_validates_in_official_sdk(server, sdk) -> None:
    """Rule MCP-COMPLETE-WIRE: the request matches the official SDK shape."""

    async def main() -> None:
        async with _client(server) as client:
            await client.complete_prompt("code_review", "language", "py")

    run(main())
    request = server.posts_for("completion/complete")[-1]
    sdk.types.CompleteRequest.model_validate(request["body"])
    sdk.types.CompleteResult.model_validate(
        {
            "resultType": "complete",
            "completion": {"values": ["python"], "total": 1, "hasMore": False},
        }
    )


def test_completion_capability_required(server) -> None:
    """Rule MCP-COMPLETE-CAP: completion requires the server capability."""
    server.capabilities = {"tools": {}, "resources": {}, "prompts": {}}

    async def main() -> None:
        async with _client(server) as client:
            with pytest.raises(zd.MCPCapabilityError):
                await client.complete_prompt("code_review", "language", "py")

    run(main())


def test_completion_rejects_unknown_ref_members(server) -> None:
    """Rule MCP-COMPLETE-REF-WIRE: only validated ref members reach the wire."""

    async def main() -> None:
        async with _client(server) as client:
            await client.complete(
                {"type": "ref/prompt", "name": "code_review", "name2": "x"},
                {"name": "language", "value": "py"},
            )

    run(main())
    ref = server.posts_for("completion/complete")[-1]["body"]["params"]["ref"]
    assert ref == {"type": "ref/prompt", "name": "code_review"}


def test_completion_rejects_non_string_context_arguments(server) -> None:
    """Rule MCP-COMPLETE-CONTEXT: context arguments must be strings."""

    async def main() -> None:
        async with _client(server) as client:
            with pytest.raises(ValueError, match="context arguments"):
                await client.complete(
                    {"type": "ref/prompt", "name": "code_review"},
                    {"name": "language", "value": "py"},
                    context={"arguments": {"count": 5}},
                )

    run(main())
    assert not server.posts_for("completion/complete")


def test_completion_rejects_oversized_values() -> None:
    """Rule MCP-COMPLETE-LIMIT: more than 100 values is a protocol error."""
    with pytest.raises(zd.MCPProtocolError):
        zd.Completion.from_dict({"values": [str(index) for index in range(101)]})


# ── model rules ──


def test_resource_and_prompt_models_keep_extra() -> None:
    """Rule MCP-V03-EXTRA: unknown fields survive round trips."""
    resource = zd.Resource.from_dict(
        {"uri": "u", "name": "n", "future": {"kept": True}}
    )
    assert resource.to_dict()["future"] == {"kept": True}
    prompt = zd.Prompt.from_dict(
        {"name": "p", "arguments": [{"name": "a"}], "future": 1}
    )
    assert prompt.to_dict()["future"] == 1
    message = zd.PromptMessage.from_dict(
        {"role": "user", "content": {"type": "text", "text": "x"}, "f": 2}
    )
    assert message.to_dict()["f"] == 2


def test_resource_contents_requires_text_or_blob() -> None:
    """Rule MCP-RES-CONTENT: a content item needs exactly one payload."""
    with pytest.raises(zd.MCPProtocolError):
        zd.ResourceContents.from_dict({"uri": "u"})
    with pytest.raises(zd.MCPProtocolError):
        zd.ResourceContents.from_dict({"uri": "u", "text": "x", "blob": "eA=="})


def test_resource_contents_validates_blob_base64() -> None:
    """Rule MCP-RES-BLOB: a blob must be base64 text."""
    with pytest.raises(zd.MCPProtocolError, match="not valid base64"):
        zd.ResourceContents.from_dict({"uri": "u", "blob": "not base64!!"})
    padded = zd.ResourceContents.from_dict({"uri": "u", "blob": "aGVsbG8="})
    unpadded = zd.ResourceContents.from_dict({"uri": "u", "blob": "aGVsbG8"})
    assert padded.blob == "aGVsbG8="
    assert unpadded.blob == "aGVsbG8"
    assert zd.ResourceContents.from_dict({"uri": "u", "blob": ""}).blob == ""


def test_read_resource_rejects_empty_uri(server) -> None:
    """Rule MCP-RES-URI: an empty resource URI is rejected locally."""

    async def main() -> None:
        async with _client(server) as client:
            with pytest.raises(ValueError):
                await client.read_resource("")

    run(main())
