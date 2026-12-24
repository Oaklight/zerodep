# /// zerodep
# version = "0.1.1"
# deps = ["jsonrpc", "httpserver", "sse"]
# tier = "subsystem"
# category = "protocol"
# note = "Install/update via: https://zerodep.readthedocs.io/en/latest/guide/cli/"
# ///
"""Stdlib-only Model Context Protocol server and native transports.

The transport-neutral dispatcher supports the modern 2026-07-28 discovery
protocol, the 2025-11-25 through 2024-11-05 initialize handshake, tools, ping,
and modern subscriptions. Adapters provide newline-delimited stdio, Streamable
HTTP, and legacy HTTP+SSE on the sibling ``httpserver`` module.

Authentication, authorization, host policy, and tool implementation remain
outside this module. HTTP hosts can attach a principal to ``request.state`` and
bind sessions with ``session_owner``.

Part of zerodep: https://github.com/Oaklight/zerodep
Copyright (c) 2026 Peng Ding. MIT License.
"""

from __future__ import annotations

import asyncio
import base64
import binascii
import contextlib
import contextvars
import importlib
import importlib.util
import json
import logging
import os
import re
import secrets
import sys
import time
from collections.abc import AsyncIterator, Awaitable, Callable, Mapping
from dataclasses import dataclass, field
from typing import Any

__version__ = "0.1.1"
logger = logging.getLogger("mcp_server")

LATEST_PROTOCOL_VERSION = "2026-07-28"
MODERN_PROTOCOL_VERSIONS = (LATEST_PROTOCOL_VERSION,)
HANDSHAKE_PROTOCOL_VERSIONS = (
    "2025-11-25",
    "2025-06-18",
    "2025-03-26",
    "2024-11-05",
)
SUPPORTED_PROTOCOL_VERSIONS = MODERN_PROTOCOL_VERSIONS + HANDSHAKE_PROTOCOL_VERSIONS
LEGACY_PROTOCOL_VERSION = "2024-11-05"
PROTOCOL_VERSION_META_KEY = "io.modelcontextprotocol/protocolVersion"
CLIENT_INFO_META_KEY = "io.modelcontextprotocol/clientInfo"
CLIENT_CAPABILITIES_META_KEY = "io.modelcontextprotocol/clientCapabilities"
SERVER_INFO_META_KEY = "io.modelcontextprotocol/serverInfo"
SUBSCRIPTION_ID_META_KEY = "io.modelcontextprotocol/subscriptionId"
MCP_SESSION_ID_HEADER = "mcp-session-id"
MCP_PROTOCOL_VERSION_HEADER = "mcp-protocol-version"
MCP_METHOD_HEADER = "mcp-method"
MCP_NAME_HEADER = "mcp-name"

PARSE_ERROR = -32700
INVALID_REQUEST = -32600
METHOD_NOT_FOUND = -32601
INVALID_PARAMS = -32602
INTERNAL_ERROR = -32603
HEADER_MISMATCH = -32020
MISSING_REQUIRED_CLIENT_CAPABILITY = -32021
UNSUPPORTED_PROTOCOL_VERSION = -32022

_ERROR_HTTP_STATUS = {
    PARSE_ERROR: 400,
    INVALID_REQUEST: 400,
    INVALID_PARAMS: 400,
    METHOD_NOT_FOUND: 404,
    HEADER_MISMATCH: 400,
    MISSING_REQUIRED_CLIENT_CAPABILITY: 400,
    UNSUPPORTED_PROTOCOL_VERSION: 400,
}
_NAME_BEARING_METHODS = {
    "tools/call": "name",
    "prompts/get": "name",
    "resources/read": "uri",
}
_HEADER_SAFE = re.compile(r"^[\x20-\x7E]*$")
_B64_SENTINEL = re.compile(r"^=\?base64\?(?P<payload>.*)\?=$")
_HEADER_NAME = re.compile(r"^[!#$%&'*+\-.^_`|~0-9A-Za-z]+$")
_SUBSCHEMA_SINGLE = frozenset(
    {
        "additionalProperties",
        "contains",
        "contentSchema",
        "else",
        "if",
        "items",
        "not",
        "propertyNames",
        "then",
        "unevaluatedItems",
        "unevaluatedProperties",
    }
)
_SUBSCHEMA_LIST = frozenset({"allOf", "anyOf", "oneOf", "prefixItems"})
_SUBSCHEMA_MAP = frozenset(
    {"$defs", "definitions", "dependentSchemas", "patternProperties"}
)
_REMOVED_MODERN_REQUESTS = frozenset(
    {"ping", "resources/subscribe", "resources/unsubscribe", "logging/setLevel"}
)
_REMOVED_MODERN_NOTIFICATIONS = frozenset(
    {
        "notifications/initialized",
        "notifications/progress",
        "notifications/roots/list_changed",
    }
)
_CACHEABLE_METHODS = frozenset(
    {
        "server/discover",
        "tools/list",
        "prompts/list",
        "resources/list",
        "resources/read",
        "resources/templates/list",
    }
)


class MCPError(Exception):
    """A protocol error that can be returned to the client.

    Args:
        code: JSON-RPC error code.
        message: Safe human-readable message.
        data: Optional structured error data.
    """

    def __init__(self, code: int, message: str, data: Any = None) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.data = data


@dataclass(frozen=True)
class RequestContext:
    """Context for one inbound MCP request.

    Attributes:
        request_id: JSON-RPC request identifier.
        method: MCP method name.
        protocol_version: Negotiated protocol revision.
        session_id: Logical transport session, when the transport has one.
        params: Raw method parameters.
        meta: Request ``_meta`` mapping.
        client_info: Client implementation mapping, if supplied.
        client_capabilities: Client capability mapping, if supplied.
        request: Original transport request, if any.
        principal: Host-authenticated principal, if any.
        session: Transport session object, if any.
    """

    request_id: str | int | None
    method: str
    protocol_version: str
    session_id: str | None = None
    params: Mapping[str, Any] = field(default_factory=dict)
    meta: Mapping[str, Any] = field(default_factory=dict)
    client_info: Mapping[str, Any] | None = None
    client_capabilities: Mapping[str, Any] | None = None
    request: Any = None
    principal: Any = None
    session: Any = None


_MCP_EMPTY = object()
_STDIO_OUTPUT_CLOSE = object()


class _MessageQueue(asyncio.Queue[Any]):
    """Bounded queue with a protected first frame and an idempotent close."""

    _mcp_closed: bool = False

    def __init__(self, maxsize: int = 0) -> None:
        super().__init__(maxsize=maxsize)
        self._mcp_first: Any = _MCP_EMPTY

    def put_first_nowait(self, message: Any) -> None:
        """Reserve the subscription acknowledgment outside the event bound."""
        if self._mcp_closed or self._mcp_first is not _MCP_EMPTY:
            raise asyncio.QueueFull
        self._mcp_first = message

    def _take_first(self) -> Any:
        message = self._mcp_first
        self._mcp_first = _MCP_EMPTY
        return message

    async def get(self) -> Any:
        if self._mcp_first is not _MCP_EMPTY:
            return self._take_first()
        if self._mcp_closed:
            try:
                return super().get_nowait()
            except asyncio.QueueEmpty:
                return None
        return await super().get()

    def get_nowait(self) -> Any:
        if self._mcp_first is not _MCP_EMPTY:
            return self._take_first()
        return super().get_nowait()

    def discard_pending(self) -> None:
        """Drop buffered events without touching the protected first frame."""
        while True:
            try:
                super().get_nowait()
            except asyncio.QueueEmpty:
                return


@dataclass
class _InFlight:
    task: asyncio.Task[Any] | None = None
    handler_task: asyncio.Task[Any] | None = None
    cancel_requested: bool = False
    cancellation_sent: bool = False
    stdio_wrapper: bool = False
    stdio_subscription: bool = False


@dataclass
class _Session:
    id: str
    protocol_version: str
    initialized: bool = False
    initialize_received: bool = False
    owner: Any = None
    created_at: float = field(default_factory=time.monotonic)
    last_used: float = field(default_factory=time.monotonic)
    queue: _MessageQueue = field(default_factory=lambda: _MessageQueue(maxsize=256))
    stdio_delivery: Callable[[Mapping[str, Any]], bool] | None = None
    listeners: int = 0
    in_flight: dict[tuple[type, Any], _InFlight] = field(default_factory=dict)


_current_context: contextvars.ContextVar[RequestContext | None] = (
    contextvars.ContextVar("mcp_server_request_context", default=None)
)


def get_request_context() -> RequestContext | None:
    """Return the context of the request currently being dispatched."""
    return _current_context.get()


def _json_value(value: Any) -> Any:
    if hasattr(value, "to_dict"):
        return value.to_dict()
    if hasattr(value, "model_dump"):
        return value.model_dump(mode="json", by_alias=True, exclude_none=True)
    if isinstance(value, Mapping):
        return {str(key): _json_value(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json_value(item) for item in value]
    if hasattr(value, "__dataclass_fields__"):
        return {
            key: _json_value(getattr(value, key)) for key in value.__dataclass_fields__
        }
    return value


def _result(value: Any) -> dict[str, Any]:
    converted = _json_value(value)
    if not isinstance(converted, Mapping):
        raise MCPError(INTERNAL_ERROR, "Handler result must be a JSON object")
    return dict(converted)


def _error(
    request_id: Any, code: int, message: str, data: Any = None
) -> dict[str, Any]:
    return JSONRPCResponse(
        id=request_id, error=JSONRPCError(code=code, message=message, data=data)
    ).to_dict()


def _response(request_id: Any, result: Any) -> dict[str, Any]:
    return JSONRPCResponse.success(request_id, _result(result)).to_dict()


def _notification(
    method: str, params: Mapping[str, Any] | None = None
) -> dict[str, Any]:
    message: dict[str, Any] = {"jsonrpc": "2.0", "method": method}
    if params is not None:
        message["params"] = dict(params)
    return message


def _valid_envelope(message: Any) -> bool:
    if not isinstance(message, Mapping) or message.get("jsonrpc") != "2.0":
        return False
    if not isinstance(message.get("method"), str) or not message["method"]:
        return False
    if "id" not in message:
        return True
    request_id = message["id"]
    return request_id is None or (
        not isinstance(request_id, bool) and isinstance(request_id, (str, int))
    )


def _decode_header_value(value: str | None) -> str | None:
    if value is None:
        return None
    match = _B64_SENTINEL.fullmatch(value)
    if match is None:
        return value
    try:
        decoded = base64.b64decode(match.group("payload"), validate=True)
        if base64.b64encode(decoded).decode("ascii") != match.group("payload"):
            return None
        return decoded.decode("utf-8")
    except (binascii.Error, UnicodeDecodeError, ValueError):
        return None


def _render_header_scalar(value: Any) -> str | None:
    if isinstance(value, bool):
        return "true" if value else "false"
    if not isinstance(value, (str, int, float)):
        return None
    try:
        return str(value)
    except ValueError:
        return None


def _schema_positions(
    root: Any,
) -> list[tuple[tuple[str, ...] | None, Mapping[str, Any]]]:
    found: list[tuple[tuple[str, ...] | None, Mapping[str, Any]]] = []
    stack: list[tuple[tuple[str, ...] | None, Any]] = [((), root)]
    while stack:
        path, node = stack.pop()
        if not isinstance(node, Mapping):
            continue
        found.append((path, node))
        for keyword, value in node.items():
            if keyword == "properties" and isinstance(value, Mapping):
                for name, child in value.items():
                    if isinstance(name, str):
                        child_path = (*path, name) if path is not None else None
                        stack.append((child_path, child))
            elif keyword in _SUBSCHEMA_SINGLE:
                stack.append((None, value))
            elif keyword in _SUBSCHEMA_LIST and isinstance(value, list):
                stack.extend((None, child) for child in value)
            elif keyword in _SUBSCHEMA_MAP and isinstance(value, Mapping):
                stack.extend((None, child) for child in value.values())
    return found


def _header_annotations(schema: Any) -> list[tuple[tuple[str, ...], str, str]] | None:
    annotations: list[tuple[tuple[str, ...], str, str]] = []
    seen: set[str] = set()
    for path, node in _schema_positions(schema):
        if "x-mcp-header" not in node:
            continue
        name = node.get("x-mcp-header")
        primitive = node.get("type")
        if (
            not path
            or not isinstance(name, str)
            or not _HEADER_NAME.fullmatch(name)
            or name.lower() in seen
            or primitive not in ("string", "integer", "boolean")
        ):
            return None
        seen.add(name.lower())
        annotations.append((path, name, primitive))
    return annotations


def _argument_at(arguments: Mapping[str, Any], path: tuple[str, ...]) -> Any:
    current: Any = arguments
    for part in path:
        if not isinstance(current, Mapping) or part not in current:
            return None
        current = current[part]
    return current


def _header_value_matches(
    primitive: str, argument: Any, rendered: str, decoded: str
) -> bool:
    if (
        primitive == "integer"
        and isinstance(argument, (int, float))
        and not isinstance(argument, bool)
    ):
        integral = isinstance(argument, int) or (
            isinstance(argument, float) and argument.is_integer()
        )
        if re.fullmatch(r"-?[0-9]+(?:\.0+)?", decoded) and integral:
            try:
                return int(decoded.split(".", 1)[0]) == int(argument)
            except (ValueError, OverflowError):
                return False
    return decoded == rendered


def _validate_param_headers(
    schema: Mapping[str, Any] | None,
    arguments: Mapping[str, Any],
    headers: Mapping[str, str],
) -> None:
    if schema is None:
        return
    annotations = _header_annotations(schema)
    if annotations is None:
        return
    for path, name, primitive in annotations:
        header_name = f"mcp-param-{name.lower()}"
        raw = headers.get(header_name)
        argument = _argument_at(arguments, path)
        label = ".".join(path)
        if argument is None:
            if raw is not None:
                raise MCPError(
                    HEADER_MISMATCH,
                    f"{header_name} has no corresponding argument {label!r}",
                )
            continue
        rendered = _render_header_scalar(argument)
        if rendered is None:
            if raw is not None:
                raise MCPError(
                    HEADER_MISMATCH, f"{header_name} does not match argument {label!r}"
                )
            continue
        if raw is None:
            raise MCPError(
                HEADER_MISMATCH, f"{header_name} is missing for argument {label!r}"
            )
        decoded = _decode_header_value(raw)
        if decoded is None or not _header_value_matches(
            primitive, argument, rendered, decoded
        ):
            raise MCPError(
                HEADER_MISMATCH, f"{header_name} does not match argument {label!r}"
            )


class InMemorySubscriptionBus:
    """Bounded in-process fan-out for modern subscription events.

    Events are JSON-RPC notification mappings or objects with ``method`` and
    optional ``params`` attributes. Publishers never wait for slow streams;
    a full subscriber queue is closed and that stream ends.
    """

    def __init__(self) -> None:
        self._listeners: dict[object, Callable[[Any], None]] = {}

    def subscribe(self, listener: Callable[[Any], None]) -> Callable[[], None]:
        """Register a synchronous listener and return an idempotent unsubscribe."""
        token = object()
        self._listeners[token] = listener

        def unsubscribe() -> None:
            self._listeners.pop(token, None)

        return unsubscribe

    async def publish(self, event: Any) -> None:
        """Publish one event to current listeners without blocking on queues."""
        for listener in list(self._listeners.values()):
            try:
                listener(event)
            except Exception:
                logger.exception("Subscription listener failed")
        await asyncio.sleep(0)


class MCPServer:
    """Transport-neutral MCP protocol dispatcher.

    Args:
        name: Server implementation name.
        version: Server implementation version.
        instructions: Optional client usage instructions.
        supported_versions: Protocol revisions accepted by the server.
        list_tools: Async callable receiving ``(context, params)``.
        call_tool: Async callable receiving ``(context, name, arguments)``.
        get_tool_input_schema: Optional synchronous schema lookup for header validation.
        subscription_bus: Optional bus with ``subscribe`` and ``publish`` methods.
        max_sessions: Maximum logical sessions for non-HTTP users.
        queue_size: Maximum pending messages per session or subscription.
        max_subscriptions: Maximum concurrent modern subscription streams.
    """

    def __init__(
        self,
        name: str,
        *,
        version: str = "",
        instructions: str | None = None,
        supported_versions: tuple[str, ...] = SUPPORTED_PROTOCOL_VERSIONS,
        list_tools: Callable[[RequestContext, Mapping[str, Any]], Awaitable[Any]]
        | None = None,
        call_tool: Callable[[RequestContext, str, Mapping[str, Any]], Awaitable[Any]]
        | None = None,
        get_tool_input_schema: Callable[[str], Mapping[str, Any] | None] | None = None,
        subscription_bus: Any = None,
        max_sessions: int = 10000,
        queue_size: int = 256,
        max_subscriptions: int = 1024,
    ) -> None:
        if not name:
            raise ValueError("name must not be empty")
        unknown = set(supported_versions) - set(SUPPORTED_PROTOCOL_VERSIONS)
        if unknown or not supported_versions:
            raise ValueError(f"unsupported protocol versions: {sorted(unknown)}")
        if min(max_sessions, queue_size, max_subscriptions) <= 0:
            raise ValueError("session, queue, and subscription limits must be positive")
        self.name = name
        self.version = version
        self.instructions = instructions
        self.supported_versions = supported_versions
        self.list_tools = list_tools
        self.call_tool = call_tool
        self.get_tool_input_schema = get_tool_input_schema
        self.subscription_bus = subscription_bus
        self.max_sessions = max_sessions
        self.queue_size = queue_size
        self.max_subscriptions = max_subscriptions
        self._handlers: dict[str, Callable[[RequestContext, Any], Awaitable[Any]]] = {}
        self._notification_handlers: dict[
            str, Callable[[RequestContext, Any], Awaitable[Any]]
        ] = {}
        self._sessions: dict[str, _Session] = {}
        self._subscriptions: set[_MessageQueue] = set()
        self._closed = False

    def _capabilities(self, *, modern: bool) -> dict[str, Any]:
        """Derive advertised capabilities from handlers that actually exist."""
        capabilities: dict[str, Any] = {}
        modern_changes = modern and self.subscription_bus is not None
        tools_list = self.list_tools is not None or "tools/list" in self._handlers
        if tools_list or self.call_tool is not None or "tools/call" in self._handlers:
            capabilities["tools"] = {"listChanged": modern_changes and tools_list}
        prompts_list = "prompts/list" in self._handlers
        if prompts_list or "prompts/get" in self._handlers:
            capabilities["prompts"] = {"listChanged": modern_changes and prompts_list}
        resources_list = "resources/list" in self._handlers
        resources_read = resources_list or "resources/read" in self._handlers
        resources_any = resources_read or bool(
            {"resources/templates/list", "resources/subscribe", "resources/unsubscribe"}
            & self._handlers.keys()
        )
        if resources_any:
            capabilities["resources"] = {
                "listChanged": modern_changes and resources_list,
                "subscribe": (modern_changes and resources_read)
                or "resources/subscribe" in self._handlers,
            }
        if "logging/setLevel" in self._handlers:
            capabilities["logging"] = {}
        if "completion/complete" in self._handlers:
            capabilities["completions"] = {}
        return capabilities

    @property
    def capabilities(self) -> dict[str, Any]:
        """Return handshake-era capabilities derived from registered handlers."""
        return self._capabilities(modern=False)

    def register_handler(
        self, method: str, handler: Callable[[RequestContext, Any], Awaitable[Any]]
    ) -> None:
        """Register an async request handler for *method*."""
        if not method or not callable(handler):
            raise ValueError("method and handler are required")
        self._handlers[method] = handler

    def register_notification_handler(
        self, method: str, handler: Callable[[RequestContext, Any], Awaitable[Any]]
    ) -> None:
        """Register an async notification handler for *method*."""
        if not method or not callable(handler):
            raise ValueError("method and handler are required")
        self._notification_handlers[method] = handler

    def server_info(self) -> dict[str, Any]:
        """Return the implementation identity sent to clients."""
        return {"name": self.name, "version": self.version}

    def _initialization_result(self, version: str) -> dict[str, Any]:
        result: dict[str, Any] = {
            "protocolVersion": version,
            "capabilities": self._capabilities(modern=False),
            "serverInfo": self.server_info(),
        }
        if self.instructions is not None:
            result["instructions"] = self.instructions
        return result

    def _discovery_result(self) -> dict[str, Any]:
        result: dict[str, Any] = {
            "supportedVersions": list(self.supported_versions),
            "capabilities": self._capabilities(modern=True),
            "ttlMs": 0,
            "cacheScope": "private",
            "resultType": "complete",
            "_meta": {SERVER_INFO_META_KEY: self.server_info()},
        }
        if self.instructions is not None:
            result["instructions"] = self.instructions
        return result

    def _context(
        self,
        message: Mapping[str, Any],
        *,
        protocol_version: str,
        session_id: str | None = None,
        request: Any = None,
        principal: Any = None,
        session: Any = None,
    ) -> RequestContext:
        params = message.get("params")
        if params is None:
            params = {}
        if not isinstance(params, Mapping):
            raise MCPError(INVALID_PARAMS, "Request params must be an object")
        meta = params.get("_meta", {})
        if not isinstance(meta, Mapping):
            raise MCPError(INVALID_PARAMS, "Request _meta must be an object")
        client_info = meta.get(CLIENT_INFO_META_KEY)
        client_capabilities = meta.get(CLIENT_CAPABILITIES_META_KEY)
        if message["method"] == "initialize":
            client_info = params.get("clientInfo", client_info)
            client_capabilities = params.get("capabilities", client_capabilities)
        return RequestContext(
            request_id=message.get("id"),
            method=message["method"],
            protocol_version=protocol_version,
            session_id=session_id,
            params=params,
            meta=meta,
            client_info=client_info if isinstance(client_info, Mapping) else None,
            client_capabilities=client_capabilities
            if isinstance(client_capabilities, Mapping)
            else None,
            request=request,
            principal=principal,
            session=session,
        )

    def _validate_modern_meta(
        self, context: RequestContext, headers: Mapping[str, str] | None = None
    ) -> None:
        meta = context.meta
        missing = [
            key
            for key in (PROTOCOL_VERSION_META_KEY, CLIENT_CAPABILITIES_META_KEY)
            if key not in meta
        ]
        if missing:
            raise MCPError(
                INVALID_PARAMS,
                f"Modern _meta is missing required key(s): {', '.join(missing)}",
            )
        version = meta[PROTOCOL_VERSION_META_KEY]
        if headers is not None:
            if headers.get(MCP_PROTOCOL_VERSION_HEADER) != version:
                raise MCPError(
                    HEADER_MISMATCH, "MCP-Protocol-Version does not match request _meta"
                )
            if headers.get(MCP_METHOD_HEADER) != context.method:
                raise MCPError(
                    HEADER_MISMATCH, "Mcp-Method does not match the request method"
                )
            name_key = _NAME_BEARING_METHODS.get(context.method)
            if name_key is not None and context.params.get(name_key) is not None:
                if (
                    _decode_header_value(headers.get(MCP_NAME_HEADER))
                    != context.params[name_key]
                ):
                    raise MCPError(
                        HEADER_MISMATCH, f"Mcp-Name does not match {name_key!r}"
                    )
        if not isinstance(version, str):
            raise MCPError(INVALID_PARAMS, "Modern protocol version must be a string")
        if (
            version not in MODERN_PROTOCOL_VERSIONS
            or version not in self.supported_versions
        ):
            raise MCPError(
                UNSUPPORTED_PROTOCOL_VERSION,
                "Unsupported protocol version",
                {"supported": list(self.supported_versions), "requested": version},
            )
        if version != context.protocol_version:
            raise MCPError(
                HEADER_MISMATCH, "Negotiated and request protocol versions differ"
            )

    async def handle_message(
        self,
        message: Mapping[str, Any],
        *,
        protocol_version: str = LATEST_PROTOCOL_VERSION,
        session_id: str | None = None,
        request: Any = None,
        principal: Any = None,
        session: Any = None,
        headers: Mapping[str, str] | None = None,
        validate_headers: bool = False,
        allowed_versions: tuple[str, ...] | None = None,
    ) -> dict[str, Any] | None:
        """Dispatch one decoded JSON-RPC request or notification.

        Args:
            message: Decoded JSON-RPC object.
            protocol_version: Version selected by the transport.
            session_id: Logical session identifier, if any.
            request: Original transport request.
            principal: Host-authenticated principal.
            session: Transport session object.
            headers: Lowercase HTTP headers for modern consistency checks.
            validate_headers: Whether to validate modern routing and tool headers.
            allowed_versions: Optional transport restriction for initialization.

        Returns:
            A JSON-RPC response, or ``None`` for a notification.
        """
        if not _valid_envelope(message):
            request_id = message.get("id") if isinstance(message, Mapping) else None
            if not isinstance(request_id, (str, int)) or isinstance(request_id, bool):
                request_id = None
            return _error(request_id, INVALID_REQUEST, "Invalid Request")
        request_id = message.get("id")
        is_notification = "id" not in message
        try:
            if self._closed:
                raise MCPError(INTERNAL_ERROR, "Server is closed")
            context = self._context(
                message,
                protocol_version=protocol_version,
                session_id=session_id,
                request=request,
                principal=principal,
                session=session,
            )
            if (
                protocol_version in MODERN_PROTOCOL_VERSIONS
                or validate_headers
                or PROTOCOL_VERSION_META_KEY in context.meta
            ):
                self._validate_modern_meta(
                    context, headers if validate_headers else None
                )
                if (
                    validate_headers
                    and context.method == "tools/call"
                    and self.get_tool_input_schema is not None
                ):
                    name = context.params.get("name")
                    arguments = context.params.get("arguments", {})
                    if (
                        isinstance(name, str)
                        and isinstance(arguments, Mapping)
                        and headers is not None
                    ):
                        try:
                            schema = self.get_tool_input_schema(name)
                        except Exception:
                            logger.exception(
                                "Tool schema lookup failed; header validation skipped"
                            )
                        else:
                            _validate_param_headers(schema, arguments, headers)
            if protocol_version in MODERN_PROTOCOL_VERSIONS:
                if is_notification and context.method in _REMOVED_MODERN_NOTIFICATIONS:
                    return None
                if not is_notification and context.method in _REMOVED_MODERN_REQUESTS:
                    raise MCPError(METHOD_NOT_FOUND, "Method not found")
            token = _current_context.set(context)
            try:
                if is_notification:
                    handler = self._notification_handlers.get(context.method)
                    if handler is not None:
                        await handler(context, context.params)
                    return None
                result = await self._dispatch_request(
                    context, allowed_versions=allowed_versions
                )
                return _response(
                    request_id, self._modern_result(context, _result(result))
                )
            finally:
                _current_context.reset(token)
        except MCPError as exc:
            if is_notification:
                return None
            return _error(request_id, exc.code, exc.message, exc.data)
        except asyncio.CancelledError:
            raise
        except Exception:
            logger.exception("Unhandled MCP handler error in %s", message.get("method"))
            if is_notification:
                return None
            return _error(request_id, INTERNAL_ERROR, "Internal error")

    def _modern_result(
        self, context: RequestContext, result: dict[str, Any]
    ) -> dict[str, Any]:
        """Add required modern result fields without overriding handler values."""
        if context.protocol_version not in MODERN_PROTOCOL_VERSIONS:
            return result
        result = dict(result)
        if context.method in _CACHEABLE_METHODS:
            result.setdefault("ttlMs", 0)
            result.setdefault("cacheScope", "private")
        result.setdefault("resultType", "complete")
        meta = result.get("_meta")
        if not isinstance(meta, Mapping):
            meta = {}
        else:
            meta = dict(meta)
        meta.setdefault(SERVER_INFO_META_KEY, self.server_info())
        result["_meta"] = meta
        return result

    def _select_modern_version(self, supported: Any) -> str | None:
        """Select the newest mutually supported modern revision."""
        if not isinstance(supported, (list, tuple)):
            return None
        offered = set(supported)
        return next(
            (
                version
                for version in MODERN_PROTOCOL_VERSIONS
                if version in offered and version in self.supported_versions
            ),
            None,
        )

    def _negotiate_handshake(
        self, requested: Any, allowed_versions: tuple[str, ...] | None = None
    ) -> str:
        """Select a supported handshake revision or the newest fallback."""
        if not isinstance(requested, str):
            raise MCPError(INVALID_PARAMS, "protocolVersion must be a string")
        supported = allowed_versions or self.supported_versions
        if requested in supported and requested in HANDSHAKE_PROTOCOL_VERSIONS:
            return requested
        fallback = next(
            (
                version
                for version in HANDSHAKE_PROTOCOL_VERSIONS
                if version in supported
            ),
            None,
        )
        if fallback is None:
            raise MCPError(
                UNSUPPORTED_PROTOCOL_VERSION,
                "Unsupported protocol version",
                {"supported": list(supported), "requested": requested},
            )
        return fallback

    async def _dispatch_request(
        self,
        context: RequestContext,
        *,
        allowed_versions: tuple[str, ...] | None = None,
    ) -> Any:
        method = context.method
        if method == "ping":
            return {}
        if method == "initialize":
            if context.protocol_version in MODERN_PROTOCOL_VERSIONS:
                raise MCPError(METHOD_NOT_FOUND, "Method not found")
            requested = context.params.get(
                "protocolVersion", HANDSHAKE_PROTOCOL_VERSIONS[0]
            )
            negotiated = self._negotiate_handshake(requested, allowed_versions)
            return self._initialization_result(negotiated)
        if method == "server/discover":
            if context.protocol_version not in MODERN_PROTOCOL_VERSIONS:
                raise MCPError(METHOD_NOT_FOUND, "Method not found")
            return self._discovery_result()
        if method == "subscriptions/listen":
            raise MCPError(
                METHOD_NOT_FOUND,
                "subscriptions/listen requires a streaming HTTP transport",
            )
        if method == "tools/list":
            handler = self._handlers.get(method, self.list_tools)
            if handler is None:
                raise MCPError(METHOD_NOT_FOUND, "Method not found")
            return await handler(context, context.params)
        if method == "tools/call":
            name = context.params.get("name")
            arguments = context.params.get("arguments", {})
            if (
                not isinstance(name, str)
                or not name
                or not isinstance(arguments, Mapping)
            ):
                raise MCPError(
                    INVALID_PARAMS, "tools/call requires name and object arguments"
                )
            if self.call_tool is not None:
                return await self.call_tool(context, name, arguments)
            handler = self._handlers.get(method)
            if handler is None:
                raise MCPError(METHOD_NOT_FOUND, "Method not found")
            return await handler(context, context.params)
        handler = self._handlers.get(method)
        if handler is None:
            raise MCPError(METHOD_NOT_FOUND, "Method not found")
        return await handler(context, context.params)

    async def _handle_session_message(
        self, session: _Session, message: Mapping[str, Any], **kwargs: Any
    ) -> tuple[dict[str, Any] | None, bool]:
        """Dispatch within an owner-checked session and apply legacy cancellation.

        Returns ``(response, cancelled)``.  Cancelled requests settle without a
        response, as required by JSON-RPC and MCP cancellation semantics.
        """
        if "id" not in message and message.get("method") == "notifications/cancelled":
            _cancel_in_flight(session, message)
            return await self.handle_message(message, session=session, **kwargs), False
        if "id" not in message:
            return await self.handle_message(message, session=session, **kwargs), False
        key = _request_key(message.get("id"))
        if key is None:
            return await self.handle_message(message, session=session, **kwargs), False
        if key in session.in_flight:
            return _error(message["id"], INVALID_REQUEST, "Duplicate request id"), False
        entry = _InFlight()
        session.in_flight[key] = entry
        entry.task = asyncio.create_task(
            self.handle_message(message, session=session, **kwargs)
        )
        try:
            response = await entry.task
        except asyncio.CancelledError:
            if entry.cancel_requested:
                return None, True
            target = entry.handler_task or entry.task
            if target is not None:
                _cancel_task_once(target, entry)
                _, pending = await asyncio.wait({target}, timeout=1.0)
            else:
                pending = set()
            for task in pending:
                _detach_task(task)
            raise
        finally:
            if session.in_flight.get(key) is entry:
                session.in_flight.pop(key, None)
            session.last_used = time.monotonic()
        if entry.cancel_requested:
            return None, True
        return response, False

    def create_session(self, protocol_version: str, *, owner: Any = None) -> str:
        """Create a logical handshake-era session and return its random ID."""
        if protocol_version not in HANDSHAKE_PROTOCOL_VERSIONS:
            raise ValueError("sessions are only used by handshake protocol versions")
        if self._closed or len(self._sessions) >= self.max_sessions:
            raise MCPError(INTERNAL_ERROR, "Maximum session count reached")
        session_id = secrets.token_urlsafe(32)
        self._sessions[session_id] = _Session(
            id=session_id,
            protocol_version=protocol_version,
            owner=owner,
            queue=_MessageQueue(maxsize=self.queue_size),
        )
        return session_id

    def get_session(self, session_id: str, *, owner: Any = None) -> _Session | None:
        """Return a live session only when its owner matches the caller."""
        session = self._sessions.get(session_id)
        if session is None or session.owner != owner or session.queue._mcp_closed:
            return None
        session.last_used = time.monotonic()
        return session

    def terminate_session(self, session_id: str, *, owner: Any = None) -> bool:
        """Terminate a session if it exists and belongs to *owner*."""
        session = self._sessions.get(session_id)
        if session is None or session.owner != owner:
            return False
        self._sessions.pop(session_id, None)
        self._cancel_session_work(session)
        _close_queue(session.queue)
        return True

    async def notify_session(
        self, session_id: str, message: Mapping[str, Any], *, owner: Any
    ) -> bool:
        """Deliver a notification only when *owner* matches the session binding."""
        session = self.get_session(session_id, owner=owner)
        if session is None:
            return False
        if session.stdio_delivery is not None:
            offered = session.stdio_delivery(dict(message))
        else:
            offered = _offer(session.queue, dict(message))
        if not offered:
            self.terminate_session(session_id, owner=owner)
        return offered

    @staticmethod
    def _cancel_session_work(
        session: _Session, *, graceful_subscriptions: bool = False
    ) -> None:
        """Cancel request work, optionally letting listen streams close gracefully."""
        for key, entry in list(session.in_flight.items()):
            if graceful_subscriptions and entry.stdio_subscription:
                continue
            entry.cancel_requested = True
            target = entry.handler_task or entry.task
            if target is not None:
                _cancel_task_once(target, entry)
            session.in_flight.pop(key, None)

    def _open_subscription(
        self, request_id: Any, notifications: Any
    ) -> tuple[_MessageQueue, dict[str, Any]]:
        if not isinstance(notifications, Mapping):
            raise MCPError(
                INVALID_PARAMS, "subscriptions/listen requires a notifications object"
            )
        capabilities = self._capabilities(modern=True)
        honored: dict[str, Any] = {}
        filter_capabilities = {
            "toolsListChanged": ("tools", "listChanged"),
            "promptsListChanged": ("prompts", "listChanged"),
            "resourcesListChanged": ("resources", "listChanged"),
        }
        for key, (group, flag) in filter_capabilities.items():
            value = notifications.get(key, False)
            if not isinstance(value, bool):
                raise MCPError(INVALID_PARAMS, f"{key} must be a boolean")
            if value and capabilities.get(group, {}).get(flag) is True:
                honored[key] = True
        uris = notifications.get("resourceSubscriptions", [])
        if not isinstance(uris, list) or not all(isinstance(uri, str) for uri in uris):
            raise MCPError(
                INVALID_PARAMS, "resourceSubscriptions must be a list of strings"
            )
        if uris and capabilities.get("resources", {}).get("subscribe") is True:
            honored["resourceSubscriptions"] = list(uris)
        if self._closed:
            raise MCPError(INTERNAL_ERROR, "Server is closed")
        if len(self._subscriptions) >= self.max_subscriptions:
            raise MCPError(INTERNAL_ERROR, "Subscription limit reached")
        queue: _MessageQueue = _MessageQueue(maxsize=self.queue_size)
        self._subscriptions.add(queue)
        meta = {SUBSCRIPTION_ID_META_KEY: request_id}
        acknowledgment = _notification(
            "notifications/subscriptions/acknowledged",
            {"notifications": honored, "_meta": meta},
        )
        queue.put_first_nowait(acknowledgment)
        return queue, honored

    def _close_subscription(self, queue: _MessageQueue) -> None:
        self._subscriptions.discard(queue)
        _close_queue(queue)

    async def aclose(self) -> None:
        """Close all sessions and subscriptions and wake their listeners."""
        if self._closed:
            return
        self._closed = True
        for queue in list(self._subscriptions):
            self._close_subscription(queue)
        for session in list(self._sessions.values()):
            self._cancel_session_work(session, graceful_subscriptions=True)
            _close_queue(session.queue)
        self._sessions.clear()


def _reject_json_constant(value: str) -> Any:
    """Reject NaN and infinities, which are not JSON values."""
    raise ValueError(f"Invalid JSON constant: {value}")


def _stdio_encode(message: Mapping[str, Any]) -> bytes:
    """Encode one response, containing non-JSON handler values at the boundary."""
    try:
        return (
            json.dumps(message, separators=(",", ":"), allow_nan=False) + "\n"
        ).encode("utf-8")
    except (ValueError, TypeError, RecursionError):
        request_id = message.get("id")
        fallback = _error(request_id, INTERNAL_ERROR, "Response is not valid JSON")
        return (
            json.dumps(fallback, separators=(",", ":"), allow_nan=False) + "\n"
        ).encode("utf-8")


def _consume_detached_exception(task: asyncio.Task[Any]) -> None:
    """Consume eventual failure from a handler detached during transport cleanup."""
    if task.cancelled():
        return
    with contextlib.suppress(Exception):
        task.exception()


def _request_key(request_id: Any) -> tuple[type, Any] | None:
    if isinstance(request_id, bool) or not isinstance(request_id, (str, int)):
        return None
    return type(request_id), request_id


def _cancel_task_once(task: asyncio.Task[Any], state: Any = None) -> bool:
    """Issue at most one cancellation for a task shared by cleanup owners."""
    if task.done():
        return False
    marker = "_mcp_cancellation_sent"
    if getattr(task, marker, False) or (
        state is not None and getattr(state, "cancellation_sent", False)
    ):
        return False
    try:
        setattr(task, marker, True)
    except (AttributeError, TypeError):
        # asyncio.Task normally permits attributes; conservatively avoid a
        # second cancel on implementations that do not.
        return False
    if state is not None:
        state.cancellation_sent = True
    task.cancel()
    return True


def _detach_task(task: asyncio.Task[Any]) -> None:
    """Consume eventual completion/failure without cancelling the task again."""
    if not task.done():
        task.add_done_callback(_consume_detached_exception)


def _cancel_in_flight(session: _Session, message: Mapping[str, Any]) -> None:
    """Cancel only a matching request owned by this logical session."""
    params = message.get("params")
    if not isinstance(params, Mapping):
        return
    key = _request_key(params.get("requestId"))
    if key is None:
        return
    entry = session.in_flight.get(key)
    if entry is None:
        return
    entry.cancel_requested = True
    if (
        entry.stdio_wrapper
        and entry.handler_task is None
        and entry.task is not None
        and not entry.task.done()
    ):
        # A stdio wrapper cancelled before its first execution never reaches its
        # finally block.  Retire only this entry; a done callback handles started
        # wrappers and cannot remove a newer request that reuses the same ID.
        if session.in_flight.get(key) is entry:
            session.in_flight.pop(key, None)
    target = entry.handler_task or entry.task
    if target is not None:
        _cancel_task_once(target, entry)


def _retire_in_flight(
    session: _Session,
    key: tuple[type, Any],
    entry: _InFlight,
    task: asyncio.Task[Any],
) -> None:
    """Remove one entry if it is still current, consuming wrapper failure."""
    if not task.cancelled():
        with contextlib.suppress(Exception):
            task.exception()
    if session.in_flight.get(key) is entry:
        session.in_flight.pop(key, None)


class _StdioConnection:
    """Bounded task, output, cancellation, and cleanup state for one stdio client."""

    def __init__(
        self,
        transport: StdioServer,
        session: _Session,
        session_id: str,
        writer: asyncio.StreamWriter,
        principal: Any,
    ) -> None:
        self.transport = transport
        self.server = transport.server
        self.session = session
        self.session_id = session_id
        self.writer = writer
        self.principal = principal
        self.pending = session.in_flight
        session.stdio_delivery = self.emit_notification
        self.tasks: set[asyncio.Task[Any]] = set()
        self.work_tasks: set[asyncio.Task[Any]] = set()
        self.handler_tasks: set[asyncio.Task[Any]] = set()
        self.writer_task: asyncio.Task[Any] | None = None
        self.output_queue: asyncio.Queue[Any] = asyncio.Queue(
            maxsize=transport.max_pending_writes
        )
        self.output_closed = False
        self.close_started = False
        self.main_task = asyncio.current_task()
        self.writer_failed = False
        self.external_cancellation = False

    def track(self, task: asyncio.Task[Any]) -> asyncio.Task[Any]:
        self.tasks.add(task)

        def done(completed: asyncio.Task[Any]) -> None:
            self.tasks.discard(completed)
            if not completed.cancelled() and completed.exception() is not None:
                logger.error("Stdio task failed", exc_info=completed.exception())

        task.add_done_callback(done)
        return task

    def spawn(self, coroutine: Any, *, work: bool = False) -> asyncio.Task[Any]:
        task = self.track(asyncio.create_task(coroutine))
        if work:
            self.work_tasks.add(task)
            task.add_done_callback(self.work_tasks.discard)
        return task

    def work_slots_available(self) -> bool:
        return len(self.work_tasks) < self.transport.max_concurrent

    def start_writer(self) -> None:
        if self.writer_task is None:
            # One consumer means a slow peer creates at most one blocked write,
            # rather than one task per response.
            self.writer_task = self.spawn(self._writer_loop())

    async def _writer_loop(self) -> None:
        try:
            while True:
                if self.output_closed:
                    if self.writer_failed or self.external_cancellation:
                        return
                    try:
                        message = self.output_queue.get_nowait()
                    except asyncio.QueueEmpty:
                        return
                else:
                    message = await self.output_queue.get()
                if message is _STDIO_OUTPUT_CLOSE:
                    if self.writer_failed or self.external_cancellation:
                        return
                    continue
                await self.write_message(message)
                if self.writer_failed:
                    return
        except asyncio.CancelledError:
            raise
        except Exception:
            self.writer_failed = True
            logger.exception("Stdio writer loop failed")
            if self.main_task is not None:
                self.main_task.cancel()

    async def write_message(self, message: Mapping[str, Any]) -> None:
        try:
            payload = _stdio_encode(message)
            self.writer.write(payload)
            await self.writer.drain()
        except asyncio.CancelledError:
            raise
        except Exception:
            self.writer_failed = True
            logger.exception("Stdio response write failed")
            if self.main_task is not None:
                self.main_task.cancel()

    def emit(self, message: Mapping[str, Any]) -> None:
        """Enqueue without creating unbounded work; overflow closes the client."""
        self.emit_notification(message)

    def emit_notification(self, message: Mapping[str, Any]) -> bool:
        """Offer output to this connection, reporting overflow or termination."""
        if self.output_closed or self.writer_failed:
            return False
        try:
            self.output_queue.put_nowait(message)
        except asyncio.QueueFull:
            self.writer_failed = True
            logger.error("Stdio output queue full; closing the connection")
            if self.main_task is not None:
                self.main_task.cancel()
            return False
        return True

    def _signal_output_closed(self) -> None:
        self.output_closed = True
        try:
            self.output_queue.put_nowait(_STDIO_OUTPUT_CLOSE)
        except asyncio.QueueFull:
            # The writer checks output_closed after every dequeue.  If the queue
            # is full it will drain or be cancelled by the bounded cleanup.
            pass

    async def run_request(
        self, message: Mapping[str, Any], key: tuple[type, Any], entry: _InFlight
    ) -> None:
        if (
            self.transport.modern
            and self.transport._has_modern_meta(message)
            and message.get("method") == "subscriptions/listen"
        ):
            coroutine = self._run_subscription(message)
        else:
            coroutine = self.transport._handle_stdio_message(
                self.session, self.session_id, message, self.principal
            )
        handler_task = asyncio.create_task(coroutine)
        # The protocol entry owns the actual user handler, not just this
        # response wrapper.  Cleanup can therefore cancel/detach the same task
        # through every path without losing the user's cancellation-suppression
        # behavior or issuing a second cancel through a different wrapper.
        entry.handler_task = handler_task
        self.handler_tasks.add(handler_task)
        handler_task.add_done_callback(_consume_detached_exception)
        handler_task.add_done_callback(self.handler_tasks.discard)
        try:
            response = await asyncio.shield(handler_task)
            if response is not None and not entry.cancel_requested:
                self.emit(response)
        except asyncio.CancelledError:
            if not entry.cancel_requested:
                _cancel_task_once(handler_task)
            raise
        finally:
            if handler_task.done():
                entry.handler_task = None

    async def _run_subscription(
        self, message: Mapping[str, Any]
    ) -> dict[str, Any] | None:
        """Serve one modern listen stream on the stdio response channel."""
        params = message.get("params")
        meta = params.get("_meta") if isinstance(params, Mapping) else None
        version = (
            meta.get(PROTOCOL_VERSION_META_KEY) if isinstance(meta, Mapping) else None
        )
        request_id = message.get("id")
        try:
            if not isinstance(version, str):
                raise MCPError(
                    HEADER_MISMATCH, "Modern requests require a protocol version"
                )
            context = self.server._context(
                message,
                protocol_version=version,
                session_id=self.session_id,
                principal=self.principal,
                session=self.session,
            )
            self.server._validate_modern_meta(context)
            notifications = (
                params.get("notifications") if isinstance(params, Mapping) else None
            )
            queue, honored = self.server._open_subscription(request_id, notifications)
        except MCPError as exc:
            return _error(request_id, exc.code, exc.message, exc.data)
        subscription_meta = {SUBSCRIPTION_ID_META_KEY: request_id}
        unsubscribe: Callable[[], None] | None = None
        cleaned = False
        overflowed = False

        def cleanup() -> None:
            nonlocal cleaned, unsubscribe
            if cleaned:
                return
            cleaned = True
            self.server._close_subscription(queue)
            callback, unsubscribe = unsubscribe, None
            if callback is not None:
                with contextlib.suppress(Exception):
                    callback()

        def deliver(event: Any) -> None:
            nonlocal overflowed
            notification = StreamableHTTPServer._subscription_notification(
                event, honored, subscription_meta
            )
            if notification is not None and not _offer(queue, notification):
                overflowed = True
                cleanup()

        if self.server.subscription_bus is not None:
            try:
                unsubscribe = self.server.subscription_bus.subscribe(deliver)
            except Exception:
                cleanup()
                logger.exception("Stdio subscription setup failed")
                return _error(request_id, INTERNAL_ERROR, "Internal error")
        try:
            while True:
                item = await queue.get()
                if item is None:
                    break
                self.emit(item)
            if overflowed:
                self.emit(
                    _notification(
                        "notifications/cancelled",
                        {
                            "requestId": request_id,
                            "reason": "Subscription backlog overflow",
                        },
                    )
                )
                return _error(
                    request_id, INTERNAL_ERROR, "Subscription event backlog overflow"
                )
            result = self.server._modern_result(context, {"_meta": subscription_meta})
            return _response(request_id, result)
        finally:
            cleanup()

    def start_request(self, message: Mapping[str, Any]) -> None:
        request_id = message["id"]
        key = _request_key(request_id)
        if key is None:
            self.emit(_error(request_id, INVALID_REQUEST, "Invalid Request"))
            return
        if key in self.pending:
            self.emit(_error(request_id, INVALID_REQUEST, "Duplicate request id"))
            return
        if not self.work_slots_available():
            self.emit(_error(request_id, INTERNAL_ERROR, "Server is overloaded"))
            return
        entry = _InFlight(
            stdio_wrapper=True,
            stdio_subscription=(
                self.transport.modern
                and self.transport._has_modern_meta(message)
                and message.get("method") == "subscriptions/listen"
            ),
        )
        self.pending[key] = entry
        entry.task = self.spawn(self.run_request(message, key, entry), work=True)
        entry.task.add_done_callback(
            lambda completed: _retire_in_flight(self.session, key, entry, completed)
        )

    async def dispatch(self, message: Any) -> None:
        if not isinstance(message, Mapping) or not _valid_envelope(message):
            request_id = message.get("id") if isinstance(message, Mapping) else None
            if isinstance(request_id, bool) or not isinstance(request_id, (str, int)):
                request_id = None
            self.emit(_error(request_id, INVALID_REQUEST, "Invalid Request"))
            return
        method = message.get("method")
        modern_message = self.transport.modern and self.transport._has_modern_meta(
            message
        )
        if method == "notifications/cancelled" and "id" not in message:
            if self.transport.modern and not modern_message:
                logger.debug("Dropped modern stdio cancellation without protocol _meta")
                return
            if modern_message:
                gate = self.transport._session_gate(self.session, message, True)
                if gate is not True:
                    if gate is not False:
                        self.emit(gate)
                    return
                try:
                    context = self.server._context(
                        message,
                        protocol_version=self.session.protocol_version,
                        session_id=self.session_id,
                        principal=self.principal,
                        session=self.session,
                    )
                    self.server._validate_modern_meta(context)
                except MCPError:
                    return
            # Stdio is one authenticated duplex connection.  Cancellation is
            # therefore scoped to this connection's in-flight table, unlike
            # stateless modern HTTP where independent POSTs share no safe owner.
            _cancel_in_flight(self.session, message)
            return
        gate = self.transport._session_gate(self.session, message, modern_message)
        if gate is False:
            return
        if gate is not True:
            self.emit(gate)
            return
        if method == "initialize" and "id" in message and not modern_message:
            response = await self.transport._handle_stdio_message(
                self.session, self.session_id, message, self.principal
            )
            if response is not None:
                self.emit(response)
            return
        if (
            method == "notifications/initialized"
            and "id" not in message
            and not modern_message
        ):
            self.session.initialized = True
        if "id" in message:
            self.start_request(message)
        elif self.work_slots_available():
            self.spawn(
                self.transport._handle_stdio_message(
                    self.session, self.session_id, message, self.principal
                ),
                work=True,
            )
        else:
            logger.warning("Dropped stdio notification: concurrency limit reached")

    async def process_line(self, line: bytes) -> None:
        if not line.strip():
            return
        try:
            message = json.loads(line, parse_constant=_reject_json_constant)
        except (ValueError, RecursionError):
            self.emit(_error(None, PARSE_ERROR, "Parse error"))
            return
        await self.dispatch(message)

    async def run(self, reader: asyncio.StreamReader) -> None:
        self.start_writer()
        try:
            async for line in self.transport._frames(reader):
                if line is None:
                    self.emit(
                        _error(
                            None,
                            PARSE_ERROR,
                            f"Frame exceeds {self.transport.max_message_size} bytes",
                        )
                    )
                    continue
                await self.process_line(line)
        except asyncio.CancelledError:
            self.external_cancellation = True
            raise
        except (OSError, ValueError):
            logger.exception("Stdio input failed")
            self.emit(_error(None, PARSE_ERROR, "Invalid stdio frame"))
        finally:
            await self._cleanup_from_run()

    async def _cleanup_from_run(self) -> None:
        """Finish bounded cleanup even when the reader task was cancelled."""
        cleanup = asyncio.create_task(self.close())
        cancelled = False
        while True:
            try:
                await asyncio.shield(cleanup)
                break
            except asyncio.CancelledError:
                cancelled = True
                self.external_cancellation = True
                if cleanup.done():
                    break
            except asyncio.CancelledError:
                raise
            except BaseException:
                if cancelled:
                    logger.exception("Stdio cleanup failed during cancellation")
                    raise asyncio.CancelledError
                raise
        if cancelled:
            raise asyncio.CancelledError

    @staticmethod
    async def _cancel_bounded(
        tasks: set[asyncio.Task[Any]], timeout: float
    ) -> set[asyncio.Task[Any]]:
        """Cancel each task once, wait briefly, and return detached survivors."""
        pending = {task for task in tasks if not task.done()}
        for task in pending:
            _cancel_task_once(task)
        if not pending:
            return set()
        _, still_pending = await asyncio.wait(pending, timeout=timeout)
        for task in still_pending:
            _detach_task(task)
        if still_pending:
            logger.warning(
                "Detached %d cancellation-resistant stdio task(s) after %.3fs",
                len(still_pending),
                timeout,
            )
        return still_pending

    async def close(self) -> None:
        if self.close_started:
            return
        self.close_started = True
        failure: BaseException | None = None
        try:
            abort_output = self.external_cancellation or self.writer_failed
            if not abort_output:
                # Let completed handlers hand their responses to the writer
                # before deciding whether any work must be cancelled.
                active_work = set(self.work_tasks) | set(self.handler_tasks)
                if active_work:
                    await asyncio.wait(
                        active_work,
                        timeout=self.transport.eof_grace,
                    )
            work = set(self.handler_tasks)
            work.update(
                entry.task
                for entry in self.pending.values()
                if entry.handler_task is None and entry.task is not None
            )
            work.update(
                task
                for task in self.work_tasks
                if all(task is not entry.task for entry in self.pending.values())
            )
            if abort_output:
                self.output_closed = True
            await self._cancel_bounded(work, self.transport.cleanup_timeout)

            # No late handler may enqueue after this point.  A normal EOF gets
            # one bounded flush; expiring with accepted output still queued is
            # a connection failure, never a successful silent response loss.
            self._signal_output_closed()
            writer_task = self.writer_task
            pending_writer = (
                {writer_task}
                if writer_task is not None and not writer_task.done()
                else set()
            )
            if pending_writer and not self.writer_failed and not abort_output:
                _, pending_writer = await asyncio.wait(
                    pending_writer, timeout=self.transport.cleanup_timeout
                )
            if pending_writer:
                await self._cancel_bounded(
                    pending_writer, self.transport.cleanup_timeout
                )
                if not abort_output and (
                    not self.output_queue.empty()
                    or any(not task.done() for task in pending_writer)
                ):
                    self.writer_failed = True
                    failure = ConnectionError("Stdio response flush did not complete")

            # Detach any remaining connection-owned work without issuing a
            # second cancellation.  In particular, terminate_session() below
            # uses the same one-shot helper for session.in_flight entries.
            remaining = {
                task
                for task in self.tasks
                if task is not asyncio.current_task()
                and task not in self.handler_tasks
                and not task.done()
            }
            for task in remaining:
                _detach_task(task)
        except BaseException as exc:
            failure = exc
        finally:
            self.output_closed = True
            self.session.stdio_delivery = None
            self.server.terminate_session(self.session_id, owner=self.principal)
            await self._close_writer()
        if failure is not None:
            raise failure

    async def _close_writer(self) -> None:
        """Close the writer and consume bounded wait_closed completion."""
        with contextlib.suppress(Exception):
            self.writer.close()
        try:
            wait_closed = asyncio.ensure_future(self.writer.wait_closed())
        except Exception:
            return
        try:
            _, pending = await asyncio.wait(
                {wait_closed}, timeout=self.transport.cleanup_timeout
            )
            for task in pending:
                _cancel_task_once(task)
            if pending:
                _, pending = await asyncio.wait(
                    pending, timeout=self.transport.cleanup_timeout
                )
        finally:
            # Pipe transports may not implement wait_closed.  Consume completed
            # failures and eventual detached failures without blocking forever.
            if not wait_closed.done():
                _cancel_task_once(wait_closed)
            if wait_closed.done():
                _consume_detached_exception(wait_closed)
            else:
                _detach_task(wait_closed)


class StdioServer:
    """Serve concurrent MCP requests over newline-delimited JSON-RPC streams.

    Args:
        server: Protocol dispatcher.
        modern: Accept ``server/discover`` and modern per-request ``_meta``.
        max_message_size: Maximum input frame size in bytes, excluding newline.
        max_concurrent: Maximum request/notification handlers running at once.
        max_pending_writes: Maximum responses waiting for the single writer.
        eof_grace: Seconds finite pipelined work may finish after input EOF.
        cleanup_timeout: Bound for each post-cancellation cleanup phase.

    Legacy cancellation is correlated only within this stdio connection.  A
    cancelled request task is interrupted and its eventual response suppressed.
    Modern and legacy cancellation notifications are correlated only within
    this authenticated stdio connection.  Modern stateless HTTP deliberately
    uses the opposite policy: it validates and acknowledges notifications but
    does not execute cross-request cancellation; its clients close the request
    stream instead.
    """

    def __init__(
        self,
        server: MCPServer,
        *,
        modern: bool = False,
        max_message_size: int = 1024 * 1024,
        max_concurrent: int = 128,
        max_pending_writes: int = 256,
        eof_grace: float = 1.0,
        cleanup_timeout: float = 1.0,
    ) -> None:
        if (
            max_message_size <= 0
            or max_concurrent <= 0
            or max_pending_writes <= 0
            or eof_grace < 0
            or cleanup_timeout < 0
        ):
            raise ValueError("frame, concurrency, and cleanup limits are invalid")
        self.server = server
        self.modern = modern
        self.max_message_size = max_message_size
        self.max_concurrent = max_concurrent
        self.max_pending_writes = max_pending_writes
        self.eof_grace = eof_grace
        self.cleanup_timeout = cleanup_timeout
        self._last_connection: _StdioConnection | None = None

    async def _frames(
        self, reader: asyncio.StreamReader
    ) -> AsyncIterator[bytes | None]:
        """Yield bounded lines; yield ``None`` once for each oversized frame."""
        buffer = bytearray()
        discarding = False
        while True:
            chunk = await reader.read(64 * 1024)
            if not chunk:
                break
            buffer.extend(chunk)
            while True:
                end = buffer.find(b"\n")
                if end < 0:
                    if len(buffer) > self.max_message_size:
                        buffer.clear()
                        if not discarding:
                            yield None
                        discarding = True
                    break
                line = bytes(buffer[:end])
                del buffer[: end + 1]
                if discarding:
                    discarding = False
                    continue
                if len(line) > self.max_message_size:
                    yield None
                    continue
                yield line
        if buffer and not discarding:
            if len(buffer) > self.max_message_size:
                yield None
            else:
                yield bytes(buffer)

    async def serve(
        self,
        reader: asyncio.StreamReader,
        writer: asyncio.StreamWriter,
        *,
        protocol_version: str = HANDSHAKE_PROTOCOL_VERSIONS[0],
        principal: Any = None,
    ) -> None:
        """Read frames until EOF, dispatch concurrently, and serialize writes."""
        initial_version = LATEST_PROTOCOL_VERSION if self.modern else protocol_version
        if initial_version not in SUPPORTED_PROTOCOL_VERSIONS:
            raise ValueError("unsupported stdio protocol version")
        if not self.modern and initial_version not in HANDSHAKE_PROTOCOL_VERSIONS:
            raise ValueError("handshake stdio requires a handshake protocol version")
        session_id = self.server.create_session(
            (
                initial_version
                if initial_version in HANDSHAKE_PROTOCOL_VERSIONS
                else HANDSHAKE_PROTOCOL_VERSIONS[0]
            ),
            owner=principal,
        )
        session = self.server.get_session(session_id, owner=principal)
        assert session is not None
        session.protocol_version = initial_version
        session.initialized = self.modern
        connection = _StdioConnection(self, session, session_id, writer, principal)
        self._last_connection = connection
        await connection.run(reader)

    def _session_gate(
        self, session: _Session, message: Mapping[str, Any], modern_message: bool
    ) -> dict[str, Any] | bool:
        """Return an error, ``True`` to dispatch, or ``False`` to drop."""
        method = message.get("method")
        request_id = message.get("id")
        if modern_message:
            return True
        if self.modern and session.protocol_version in MODERN_PROTOCOL_VERSIONS:
            if "id" not in message:
                logger.debug("Dropped modern stdio notification without protocol _meta")
                return False
            return _error(
                request_id,
                INVALID_PARAMS,
                "Modern stdio requests require protocol _meta",
            )
        initialized_notification = (
            method == "notifications/initialized" and "id" not in message
        )
        if method == "initialize" and "id" in message:
            return True
        if initialized_notification:
            return session.initialize_received
        if not session.initialized:
            if "id" not in message:
                return False
            return _error(request_id, INVALID_REQUEST, "Session is not initialized")
        return True

    async def _handle_stdio_message(
        self,
        session: _Session,
        session_id: str,
        message: Any,
        principal: Any,
    ) -> dict[str, Any] | None:
        method = message.get("method") if isinstance(message, Mapping) else None
        modern_message = self.modern and self._has_modern_meta(message)
        if modern_message:
            params = message.get("params")
            meta = params.get("_meta") if isinstance(params, Mapping) else None
            version = (
                meta.get(PROTOCOL_VERSION_META_KEY)
                if isinstance(meta, Mapping)
                else None
            )
            if not isinstance(version, str):
                if isinstance(message, Mapping) and "id" not in message:
                    return None
                return _error(
                    message.get("id") if isinstance(message, Mapping) else None,
                    HEADER_MISMATCH,
                    "Modern requests require a protocol version",
                )
            response = await self.server.handle_message(
                message,
                protocol_version=version,
                session_id=session_id,
                principal=principal,
                session=session,
            )
            if method == "server/discover" and response and "result" in response:
                selected = self.server._select_modern_version(
                    response["result"].get("supportedVersions")
                )
                if selected is not None:
                    session.protocol_version = selected
            return response
        response = await self.server.handle_message(
            message,
            protocol_version=session.protocol_version,
            session_id=session_id,
            principal=principal,
            session=session,
        )
        self._update_session(session, message, response)
        return response

    @staticmethod
    def _has_modern_meta(message: Any) -> bool:
        if not isinstance(message, Mapping):
            return False
        params = message.get("params")
        if not isinstance(params, Mapping):
            return False
        meta = params.get("_meta")
        return isinstance(meta, Mapping) and PROTOCOL_VERSION_META_KEY in meta

    @staticmethod
    def _update_session(session: _Session, message: Any, response: Any) -> None:
        if not isinstance(message, Mapping):
            return
        method = message.get("method")
        if (
            method == "initialize"
            and "id" in message
            and isinstance(response, Mapping)
            and "result" in response
        ):
            session.protocol_version = response["result"]["protocolVersion"]
            session.initialize_received = True
        elif (
            method == "notifications/initialized"
            and "id" not in message
            and session.initialize_received
        ):
            session.initialized = True


# HTTP imports use the same flat/nested sibling discovery as the MCP client.
def _preload_sibling(name: str) -> None:
    """Make sibling module *name* importable without touching ``sys.path``.

    Does nothing when *name* is already imported or importable.  Otherwise
    it loads the package-relative, flat or nested copy next to this file and
    registers it in ``sys.modules``.  A missing sibling is left to the caller's
    import statement, which also lets bundles rewrite that statement.
    """
    if name in sys.modules:
        return
    if __package__:
        try:
            module = importlib.import_module(f"{__package__}.{name}")
        except ModuleNotFoundError as exc:
            if exc.name != f"{__package__}.{name}":
                raise
        else:
            sys.modules[name] = module
            return
    try:
        found = importlib.util.find_spec(name)
    except (ImportError, ValueError):
        found = None
    if found is not None and found.origin is not None:
        return
    base = os.path.dirname(os.path.abspath(__file__))
    for path in (
        os.path.join(base, f"{name}.py"),
        os.path.normpath(os.path.join(base, "..", name, f"{name}.py")),
    ):
        if not os.path.isfile(path):
            continue
        spec = importlib.util.spec_from_file_location(name, path)
        if spec is None or spec.loader is None:
            continue
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        try:
            spec.loader.exec_module(module)
        except BaseException:
            sys.modules.pop(name, None)
            raise
        return


for _name in ("httpserver", "sse", "jsonrpc"):
    _preload_sibling(_name)

from httpserver import JSONResponse, Response, StreamingResponse  # noqa: E402
from jsonrpc import JSONRPCError, JSONRPCResponse  # noqa: E402
from sse import encode_event  # noqa: E402

_INVALID_JSON = object()


def _http_json(
    payload: Mapping[str, Any],
    status: int = 200,
    headers: Mapping[str, str] | None = None,
) -> Any:
    try:
        return JSONResponse(
            dict(payload), status_code=status, headers=dict(headers or {})
        )
    except (ValueError, TypeError, RecursionError):
        fallback = _error(
            payload.get("id"), INTERNAL_ERROR, "Response is not valid JSON"
        )
        return JSONResponse(fallback, status_code=500, headers=dict(headers or {}))


def _http_error(
    request_id: Any,
    code: int,
    message: str,
    status: int | None = None,
    data: Any = None,
) -> Any:
    return _http_json(
        _error(request_id, code, message, data),
        _ERROR_HTTP_STATUS.get(code, 200) if status is None else status,
    )


def _response_http_status(response: Mapping[str, Any]) -> int:
    error = response.get("error")
    if isinstance(error, Mapping) and isinstance(error.get("code"), int):
        return _ERROR_HTTP_STATUS.get(error["code"], 200)
    return 200


_MEDIA_RANGE = re.compile(
    r"^(?P<kind>[!#$%&'*+.^_`|~0-9A-Za-z*-]+)/"
    r"(?P<subtype>[!#$%&'*+.^_`|~0-9A-Za-z*-]+)$"
)


def _accept_values(headers: Mapping[str, str]) -> list[str]:
    """Return every Accept field line in wire order when the mapping exposes it."""
    get_all = getattr(headers, "get_all", None)
    if get_all is not None:
        values = list(get_all("accept"))
        if values:
            return values
    items_multi = getattr(headers, "items_multi", None)
    if items_multi is not None:
        values = [value for name, value in items_multi() if name.lower() == "accept"]
        if values:
            return values
    value = headers.get("accept")
    return [value] if value is not None else []


_QVALUE = re.compile(r"(?:0(?:\.[0-9]{0,3})?|1(?:\.0{0,3})?)")


def _accept_quality(headers: Mapping[str, str], content_type: str) -> float:
    """Return the quality for *content_type*, honoring q=0 and specificity."""
    target = content_type.split(";", 1)[0].strip().lower()
    target_kind, _, target_subtype = target.partition("/")
    matches: list[tuple[int, float]] = []
    ranges: dict[tuple[str, str], float] = {}
    items = (item for value in _accept_values(headers) for item in value.split(","))
    for item in items:
        parts = [part.strip() for part in item.split(";")]
        match = _MEDIA_RANGE.fullmatch(parts[0].lower())
        if match is None:
            return 0.0
        kind = match.group("kind")
        subtype = match.group("subtype")
        if kind == "*" and subtype != "*":
            return 0.0
        quality = 1.0
        seen_q = False
        for parameter in parts[1:]:
            name, separator, value = parameter.partition("=")
            if not separator:
                continue
            if name.strip().lower() != "q":
                continue
            if seen_q:
                return 0.0
            seen_q = True
            text = value.strip()
            if _QVALUE.fullmatch(text) is None:
                return 0.0
            quality = float(text)
        range_key = (kind, subtype)
        if range_key in ranges and ranges[range_key] != quality:
            return 0.0
        ranges[range_key] = quality
        if kind == "*" and subtype == "*":
            specificity = 0
        elif subtype == "*" and kind == target_kind:
            specificity = 1
        elif kind == target_kind and subtype == target_subtype:
            specificity = 2
        else:
            continue
        matches.append((specificity, quality))
    if not matches:
        return 0.0
    specificity = max(item[0] for item in matches)
    return max(
        quality
        for item_specificity, quality in matches
        if item_specificity == specificity
    )


def _accepts(headers: Mapping[str, str], content_type: str) -> bool:
    return _accept_quality(headers, content_type) > 0.0


def _duplicate_mcp_header(request: Any) -> str | None:
    """Return a repeated MCP routing/parameter header visible on the wire."""
    items_multi = getattr(request.headers, "items_multi", None)
    if items_multi is not None:
        pairs = tuple(items_multi())
    else:
        raw = tuple(getattr(request, "raw_headers", ()))
        pairs = raw or tuple(request.headers.items())
    seen: set[str] = set()
    for name, _ in pairs:
        key = name.lower()
        if key not in {
            MCP_SESSION_ID_HEADER,
            MCP_PROTOCOL_VERSION_HEADER,
            MCP_METHOD_HEADER,
            MCP_NAME_HEADER,
        } and not key.startswith("mcp-param-"):
            continue
        if key in seen:
            return key
        seen.add(key)
    return None


def _duplicate_header_error(request: Any) -> Any | None:
    duplicated = _duplicate_mcp_header(request)
    if duplicated is None:
        return None
    return _http_error(
        None, HEADER_MISMATCH, f"{duplicated} header appears more than once"
    )


def _close_queue(queue: _MessageQueue, *, discard_pending: bool = False) -> None:
    """Close a queue, draining normally or dropping backlog after overflow."""
    if queue._mcp_closed:
        return
    queue._mcp_closed = True
    if discard_pending:
        queue.discard_pending()
    with contextlib.suppress(asyncio.QueueFull):
        queue.put_nowait(None)


def _offer(queue: _MessageQueue, message: Any) -> bool:
    if queue._mcp_closed:
        return False
    try:
        queue.put_nowait(message)
        return True
    except asyncio.QueueFull:
        _close_queue(queue, discard_pending=True)
        return False


def _event(message: Mapping[str, Any]) -> str:
    try:
        payload = json.dumps(message, separators=(",", ":"), allow_nan=False)
    except (ValueError, TypeError, RecursionError):
        payload = json.dumps(
            _error(message.get("id"), INTERNAL_ERROR, "Response is not valid JSON"),
            separators=(",", ":"),
            allow_nan=False,
        )
    return encode_event(payload, event="message")


def _principal(request: Any) -> Any:
    return getattr(request.state, "principal", None)


class StreamableHTTPServer:
    """Bind an :class:`MCPServer` to a native ``httpserver.App``.

    Args:
        server: Protocol dispatcher.
        path: Public MCP endpoint path.
        json_response: Prefer one JSON response instead of SSE for ordinary calls.
        session_idle_timeout: Seconds before an idle handshake session expires.
        max_sessions: Maximum concurrent handshake sessions.
        session_owner: Optional callable extracting an owner from a request.
        validate_host: Optional host validation hook returning ``True`` when accepted.
        validate_origin: Optional origin validation hook; true means accepted.
    """

    def __init__(
        self,
        server: MCPServer,
        *,
        path: str = "/mcp",
        json_response: bool = False,
        session_idle_timeout: float = 1800.0,
        max_sessions: int = 10000,
        session_owner: Callable[[Any], Any] | None = None,
        validate_host: Callable[[Any], bool] | None = None,
        validate_origin: Callable[[Any], bool] | None = None,
    ) -> None:
        if not path.startswith("/"):
            raise ValueError("path must start with '/'")
        if session_idle_timeout <= 0 or max_sessions <= 0:
            raise ValueError("session timeout and limit must be positive")
        self.server = server
        self.path = path.rstrip("/") or "/"
        self.json_response = json_response
        self.session_idle_timeout = session_idle_timeout
        self.max_sessions = max_sessions
        self.session_owner = session_owner or (lambda request: None)
        self.validate_host = validate_host
        self.validate_origin = validate_origin
        self._http_sessions: dict[str, _Session] = {}
        self._subscription_queues: set[_MessageQueue] = set()
        self._subscription_cleanups: dict[_MessageQueue, Callable[[], None]] = {}
        self._shutdown = False

    def register(self, app: Any) -> None:
        """Register endpoint and lifecycle hooks on *app*."""
        app.route(self.path, methods=["GET", "DELETE"])(self.handle)
        app.route(
            self.path,
            methods=["POST"],
            disconnect_on_eof=True,
            disconnect_check_interval=0.05,
        )(self.handle)
        app.on_startup(self.startup)
        app.on_shutdown(self.shutdown)

    async def startup(self) -> None:
        """Initialize the HTTP transport; no background worker is required."""
        return None

    async def shutdown(self) -> None:
        """Close all HTTP sessions and streams; repeated calls are no-ops."""
        if self._shutdown:
            return
        self._shutdown = True
        for session in list(self._http_sessions.values()):
            self.server._cancel_session_work(session)
            _close_queue(session.queue)
        self._http_sessions.clear()
        for cleanup in list(self._subscription_cleanups.values()):
            cleanup()
        for queue in list(self._subscription_queues):
            _close_queue(queue)
        self._subscription_queues.clear()
        self._subscription_cleanups.clear()
        await self.server.aclose()

    def _owner(self, request: Any) -> Any:
        return self.session_owner(request)

    async def notify_session(
        self, session_id: str, message: Mapping[str, Any], *, owner: Any = None
    ) -> bool:
        """Queue a server notification for a live HTTP session.

        Args:
            session_id: Secure identifier returned during initialization.
            message: JSON-RPC notification to send on the standing GET stream.
            owner: Owner value that must match the session binding.

        Returns:
            ``True`` when queued, or ``False`` for an unknown owner, expired
            session, closed stream, or full bounded queue.
        """
        self._expire_sessions()
        session = self._http_sessions.get(session_id)
        if session is None or session.owner != owner:
            return False
        session.last_used = time.monotonic()
        offered = _offer(session.queue, dict(message))
        if not offered:
            self._http_sessions.pop(session_id, None)
            self.server._cancel_session_work(session)
        return offered

    def _expire_sessions(self) -> None:
        now = time.monotonic()
        expired = [
            key
            for key, session in self._http_sessions.items()
            if not session.listeners
            and not session.in_flight
            and now - session.last_used > self.session_idle_timeout
        ]
        for key in expired:
            session = self._http_sessions.pop(key)
            self.server._cancel_session_work(session)
            _close_queue(session.queue)

    def _new_session(self, version: str, owner: Any) -> _Session:
        self._expire_sessions()
        if len(self._http_sessions) >= self.max_sessions:
            raise MCPError(INTERNAL_ERROR, "Maximum session count reached")
        session = _Session(
            id=secrets.token_urlsafe(32),
            protocol_version=version,
            owner=owner,
            queue=_MessageQueue(maxsize=self.server.queue_size),
        )
        self._http_sessions[session.id] = session
        return session

    def _get_session(self, request: Any) -> _Session | None:
        self._expire_sessions()
        session_id = request.headers.get(MCP_SESSION_ID_HEADER, "")
        session = self._http_sessions.get(session_id)
        if (
            session is None
            or session.owner != self._owner(request)
            or session.queue._mcp_closed
        ):
            return None
        session.last_used = time.monotonic()
        return session

    def _security_error(self, request: Any) -> Any | None:
        if self.validate_host is not None and not self.validate_host(request):
            return Response(status_code=421, content_type="text/plain")
        if (
            self.validate_origin is not None
            and request.headers.get("origin")
            and not self.validate_origin(request)
        ):
            return Response(status_code=403, content_type="text/plain")
        return None

    async def handle(self, request: Any) -> Any:
        """Handle one Streamable HTTP request."""
        if self._shutdown:
            return Response(status_code=503)
        security_error = self._security_error(request)
        if security_error is not None:
            return security_error
        duplicate_error = _duplicate_header_error(request)
        if duplicate_error is not None:
            return duplicate_error
        version = request.headers.get(MCP_PROTOCOL_VERSION_HEADER, "")
        params = None
        decoded: Any = None
        if request.method == "POST":
            try:
                decoded = json.loads(request.body, parse_constant=_reject_json_constant)
            except (ValueError, RecursionError):
                decoded = _INVALID_JSON
            if isinstance(decoded, Mapping):
                params = decoded.get("params")
        meta = params.get("_meta") if isinstance(params, Mapping) else None
        modern = (bool(version) and version not in HANDSHAKE_PROTOCOL_VERSIONS) or (
            isinstance(meta, Mapping) and PROTOCOL_VERSION_META_KEY in meta
        )
        if modern:
            if request.method != "POST":
                return Response(status_code=405, headers={"Allow": "POST"})
            return await self._handle_modern(request, decoded)
        return await self._handle_handshake(request, decoded)

    async def _handle_modern(self, request: Any, decoded: Any) -> Any:
        is_subscription = (
            isinstance(decoded, Mapping)
            and decoded.get("method") == "subscriptions/listen"
        )
        if not is_subscription and not _accepts(request.headers, "application/json"):
            return Response(status_code=406)
        if not _accepts(request.headers, "text/event-stream") and (
            is_subscription or not self.json_response
        ):
            return Response(status_code=406)
        if (
            request.headers.get("content-type", "").split(";", 1)[0].strip().lower()
            != "application/json"
        ):
            return Response(status_code=415)
        if decoded is _INVALID_JSON:
            return _http_error(None, PARSE_ERROR, "Parse error")
        if not isinstance(decoded, Mapping):
            return _http_error(None, INVALID_REQUEST, "Invalid Request")
        if is_subscription:
            if (
                not _valid_envelope(decoded)
                or "id" not in decoded
                or decoded["id"] is None
            ):
                return _http_error(
                    decoded.get("id"),
                    INVALID_REQUEST,
                    "subscriptions/listen requires a request id",
                )
            return await self._handle_subscription(request, decoded)
        if "id" not in decoded:
            if not _valid_envelope(decoded):
                return _http_error(None, INVALID_REQUEST, "Invalid Request")
            try:
                context = self.server._context(
                    decoded,
                    protocol_version=request.headers.get(
                        MCP_PROTOCOL_VERSION_HEADER, ""
                    ),
                    request=request,
                    principal=_principal(request),
                )
                self.server._validate_modern_meta(context, request.headers)
            except MCPError as exc:
                return _http_error(None, exc.code, exc.message, data=exc.data)
            # The modern HTTP protocol has no safe cross-request notification
            # scope.  Validate and acknowledge, but never execute user handlers
            # or cancellation by a client-chosen request id.  Clients cancel an
            # in-flight request by closing its response stream.
            return Response(status_code=202)
        if not _valid_envelope(decoded):
            return _http_error(None, INVALID_REQUEST, "Invalid Request")
        response = await self.server.handle_message(
            decoded,
            protocol_version=request.headers.get(MCP_PROTOCOL_VERSION_HEADER, ""),
            request=request,
            principal=_principal(request),
            headers=request.headers,
            validate_headers=True,
        )
        assert response is not None
        if self.json_response or "error" in response:
            return _http_json(response, _response_http_status(response))
        return self._single_sse_response(response)

    def _single_sse_response(self, response: Mapping[str, Any]) -> Any:
        async def generate() -> AsyncIterator[str]:
            yield _event(response)

        return StreamingResponse(
            generate(),
            content_type="text/event-stream",
            headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
            disconnect_check_interval=0.1,
            disconnect_on_eof=True,
        )

    async def _handle_subscription(
        self, request: Any, message: Mapping[str, Any]
    ) -> Any:
        params = message.get("params")
        notifications = (
            params.get("notifications") if isinstance(params, Mapping) else None
        )
        try:
            context = self.server._context(
                message,
                protocol_version=request.headers.get(MCP_PROTOCOL_VERSION_HEADER, ""),
                request=request,
                principal=_principal(request),
            )
            self.server._validate_modern_meta(context, request.headers)
            queue, honored = self.server._open_subscription(
                message.get("id"), notifications
            )
        except MCPError as exc:
            return _http_error(message.get("id"), exc.code, exc.message, data=exc.data)
        self._subscription_queues.add(queue)
        request_id = message.get("id")
        meta = {SUBSCRIPTION_ID_META_KEY: request_id}
        unsubscribe: Callable[[], None] | None = None
        cleaned = False
        overflowed = False

        def cleanup() -> None:
            nonlocal cleaned, unsubscribe
            if cleaned:
                return
            cleaned = True
            self._subscription_queues.discard(queue)
            self._subscription_cleanups.pop(queue, None)
            self.server._close_subscription(queue)
            callback, unsubscribe = unsubscribe, None
            if callback is not None:
                with contextlib.suppress(Exception):
                    callback()

        def deliver(event: Any) -> None:
            nonlocal overflowed
            notification = self._subscription_notification(event, honored, meta)
            if notification is not None and not _offer(queue, notification):
                overflowed = True
                cleanup()

        if self.server.subscription_bus is not None:
            try:
                unsubscribe = self.server.subscription_bus.subscribe(deliver)
            except Exception:
                cleanup()
                raise
        self._subscription_cleanups[queue] = cleanup

        async def generate() -> AsyncIterator[str]:
            try:
                while True:
                    item = await queue.get()
                    if item is None:
                        break
                    yield _event(item)
                # Overflow is an abrupt loss of a non-resumable stream; never
                # send a successful final result after its event backlog was cut.
                if not overflowed:
                    final_result = self.server._modern_result(context, {"_meta": meta})
                    yield _event(_response(request_id, final_result))
            finally:
                cleanup()

        return StreamingResponse(
            generate(),
            content_type="text/event-stream",
            headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
            background=cleanup,
            disconnect_check_interval=0.1,
            disconnect_on_eof=True,
        )

    @staticmethod
    def _subscription_notification(
        event: Any, honored: Mapping[str, Any], meta: Mapping[str, Any]
    ) -> dict[str, Any] | None:
        if isinstance(event, Mapping):
            method = event.get("method")
            params = event.get("params", {})
        else:
            method = getattr(event, "method", None)
            params = getattr(event, "params", {})
        methods = {
            "notifications/tools/list_changed": "toolsListChanged",
            "notifications/prompts/list_changed": "promptsListChanged",
            "notifications/resources/list_changed": "resourcesListChanged",
        }
        if method in methods:
            if not honored.get(methods[method]):
                return None
        elif method == "notifications/resources/updated":
            uri = params.get("uri") if isinstance(params, Mapping) else None
            if uri not in honored.get("resourceSubscriptions", []):
                return None
        else:
            return None
        params = dict(params) if isinstance(params, Mapping) else {}
        existing_meta = params.get("_meta", {})
        params["_meta"] = {
            **(existing_meta if isinstance(existing_meta, Mapping) else {}),
            **meta,
        }
        return _notification(method, params)

    async def _handle_handshake(self, request: Any, decoded: Any) -> Any:
        if request.method == "POST":
            return await self._handle_post(request, decoded)
        session = self._get_session(request)
        if session is None:
            return _http_error(None, INVALID_REQUEST, "Missing or unknown session", 404)
        version = request.headers.get(MCP_PROTOCOL_VERSION_HEADER)
        if version and version != session.protocol_version:
            return _http_error(
                None,
                HEADER_MISMATCH,
                "MCP-Protocol-Version does not match the session",
            )
        if request.method == "DELETE":
            self._http_sessions.pop(session.id, None)
            self.server._cancel_session_work(session)
            _close_queue(session.queue)
            return Response(status_code=200)
        if not session.initialized:
            return _http_error(None, INVALID_REQUEST, "Session is not initialized")
        if not _accepts(request.headers, "text/event-stream"):
            return Response(status_code=406)
        if session.listeners:
            return Response(status_code=409)
        session.listeners += 1
        cleaned = False

        def cleanup() -> None:
            nonlocal cleaned
            if not cleaned:
                cleaned = True
                session.listeners -= 1

        async def generate() -> AsyncIterator[str]:
            try:
                while True:
                    message = await session.queue.get()
                    if message is None:
                        break
                    yield _event(message)
            finally:
                cleanup()

        return StreamingResponse(
            generate(),
            content_type="text/event-stream",
            headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
            background=cleanup,
            disconnect_check_interval=0.1,
            disconnect_on_eof=True,
        )

    @staticmethod
    def _session_version_mismatch(
        request: Any, session: _Session, request_id: Any
    ) -> Any | None:
        version = request.headers.get(MCP_PROTOCOL_VERSION_HEADER)
        if version and version != session.protocol_version:
            return _http_error(
                request_id,
                HEADER_MISMATCH,
                "MCP-Protocol-Version does not match the session",
            )
        return None

    @staticmethod
    def _post_envelope_error(decoded: Any) -> Any | None:
        if decoded is _INVALID_JSON:
            return _http_error(None, PARSE_ERROR, "Parse error")
        if not isinstance(decoded, Mapping) or not _valid_envelope(decoded):
            return _http_error(None, INVALID_REQUEST, "Invalid Request")
        return None

    def _create_initialized_session(
        self, request: Any, decoded: Mapping[str, Any]
    ) -> Any:
        """Return a new session or an error response for initialize."""
        if self._get_session(request) is not None:
            return _http_error(
                decoded.get("id"), INVALID_REQUEST, "Session already initialized"
            )
        params = decoded.get("params") or {}
        if not isinstance(params, Mapping):
            return _http_error(
                decoded.get("id"), INVALID_PARAMS, "Request params must be an object"
            )
        requested = params.get("protocolVersion", HANDSHAKE_PROTOCOL_VERSIONS[0])
        try:
            negotiated = self.server._negotiate_handshake(requested)
            return self._new_session(negotiated, self._owner(request))
        except MCPError as exc:
            return _http_error(decoded.get("id"), exc.code, exc.message, data=exc.data)

    def _post_session(
        self, request: Any, decoded: Mapping[str, Any]
    ) -> tuple[_Session | None, bool, Any | None]:
        """Return ``(session, creating, error)`` for one handshake POST."""
        method = decoded.get("method")
        if method == "initialize" and "id" in decoded:
            result = self._create_initialized_session(request, decoded)
            if not isinstance(result, _Session):
                return None, False, result
            return result, True, None
        session = self._get_session(request)
        if session is None:
            return (
                None,
                False,
                _http_error(
                    decoded.get("id"),
                    INVALID_REQUEST,
                    "Missing or unknown session",
                    404,
                ),
            )
        mismatch = self._session_version_mismatch(request, session, decoded.get("id"))
        return session, False, mismatch

    def _post_gate_error(
        self, session: _Session, decoded: Mapping[str, Any], creating: bool
    ) -> Any | None:
        method = decoded.get("method")
        request_id = decoded.get("id")
        is_notification = "id" not in decoded
        if is_notification and method == "notifications/cancelled":
            return None
        initialized_notification = (
            is_notification and method == "notifications/initialized"
        )
        if initialized_notification:
            if not session.initialize_received:
                logger.debug("Dropped initialized notification before initialize")
                return Response(status_code=202)
            return None
        if method == "initialize" and not is_notification:
            return None
        if not session.initialized:
            if creating:
                self._http_sessions.pop(session.id, None)
                _close_queue(session.queue)
            if is_notification:
                logger.debug("Dropped %s notification before initialization", method)
                return Response(status_code=202)
            return _http_error(
                request_id, INVALID_REQUEST, "Session is not initialized"
            )
        return None

    def _finish_initialize(self, session: _Session, response: Any) -> Any | None:
        if isinstance(response, Mapping) and "result" in response:
            session.protocol_version = response["result"]["protocolVersion"]
            session.initialize_received = True
            return None
        self._http_sessions.pop(session.id, None)
        _close_queue(session.queue)
        if response:
            return _http_json(response, _response_http_status(response))
        return Response(status_code=500)

    def _post_response(self, session: _Session, response: Mapping[str, Any]) -> Any:
        headers = {MCP_SESSION_ID_HEADER: session.id}
        if self.json_response or "error" in response:
            return _http_json(response, _response_http_status(response), headers)
        return self._single_sse_response_with_headers(response, headers)

    @staticmethod
    def _post_media_error(request: Any) -> Any | None:
        if not _accepts(request.headers, "application/json") or not _accepts(
            request.headers, "text/event-stream"
        ):
            return Response(status_code=406)
        content_type = (
            request.headers.get("content-type", "").split(";", 1)[0].strip().lower()
        )
        if content_type != "application/json":
            return Response(status_code=415)
        return None

    def _update_handshake_state(
        self, session: _Session, message: Mapping[str, Any], response: Any
    ) -> Any | None:
        method = message.get("method")
        if method == "initialize" and "id" in message:
            return self._finish_initialize(session, response)
        if (
            method == "notifications/initialized"
            and "id" not in message
            and session.initialize_received
        ):
            session.initialized = True
        return None

    async def _dispatch_handshake_post(
        self, request: Any, session: _Session, decoded: Mapping[str, Any]
    ) -> Any:
        response, cancelled = await self.server._handle_session_message(
            session,
            decoded,
            protocol_version=session.protocol_version,
            session_id=session.id,
            request=request,
            principal=_principal(request),
        )
        if cancelled:
            return Response(status_code=202)
        state_error = self._update_handshake_state(session, decoded, response)
        if state_error is not None:
            return state_error
        if response is None:
            return Response(status_code=202)
        return self._post_response(session, response)

    async def _handle_post(self, request: Any, decoded: Any) -> Any:
        media_error = self._post_media_error(request)
        if media_error is not None:
            return media_error
        envelope_error = self._post_envelope_error(decoded)
        if envelope_error is not None:
            return envelope_error
        session, creating, session_error = self._post_session(request, decoded)
        if session_error is not None:
            return session_error
        assert session is not None
        gate_error = self._post_gate_error(session, decoded, creating)
        if gate_error is not None:
            return gate_error
        return await self._dispatch_handshake_post(request, session, decoded)

    def _single_sse_response_with_headers(
        self, response: Mapping[str, Any], headers: Mapping[str, str]
    ) -> Any:
        async def generate() -> AsyncIterator[str]:
            yield _event(response)

        return StreamingResponse(
            generate(),
            status_code=_response_http_status(response),
            content_type="text/event-stream",
            headers={**headers, "Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
            disconnect_check_interval=0.1,
            disconnect_on_eof=True,
        )


class LegacySSEServer:
    """Bind the deprecated 2024-11-05 HTTP+SSE transport to ``httpserver``.

    Args:
        server: Protocol dispatcher.
        path: Public SSE endpoint path.
        session_owner: Optional callable extracting an owner from a request.
        max_sessions: Maximum concurrent legacy streams.
        validate_host: Optional host validation hook.
        validate_origin: Optional origin validation hook.
    """

    def __init__(
        self,
        server: MCPServer,
        *,
        path: str = "/sse",
        session_owner: Callable[[Any], Any] | None = None,
        max_sessions: int = 1000,
        validate_host: Callable[[Any], bool] | None = None,
        validate_origin: Callable[[Any], bool] | None = None,
    ) -> None:
        if not path.startswith("/") or max_sessions <= 0:
            raise ValueError(
                "path must start with '/' and max_sessions must be positive"
            )
        self.server = server
        self.path = path.rstrip("/") or "/sse"
        self.messages_path = f"{self.path}/messages/"
        self.session_owner = session_owner or (lambda request: None)
        self.max_sessions = max_sessions
        self.validate_host = validate_host
        self.validate_origin = validate_origin
        self._sessions: dict[str, _Session] = {}
        self._shutdown = False

    def register(self, app: Any) -> None:
        """Register SSE and message routes plus shutdown cleanup."""
        app.get(self.path)(self.handle_sse)
        app.route(self.messages_path, methods=["DELETE"])(self.handle_message)
        app.route(
            self.messages_path,
            methods=["POST"],
            disconnect_on_eof=True,
            disconnect_check_interval=0.05,
        )(self.handle_message)
        app.on_shutdown(self.shutdown)

    async def shutdown(self) -> None:
        """Close every legacy event stream; repeated calls are no-ops."""
        if self._shutdown:
            return
        self._shutdown = True
        for session in list(self._sessions.values()):
            self.server._cancel_session_work(session)
            _close_queue(session.queue)
        self._sessions.clear()

    async def notify_session(
        self, session_id: str, message: Mapping[str, Any], *, owner: Any = None
    ) -> bool:
        """Queue a notification for a legacy SSE session with owner checking."""
        session = self._sessions.get(session_id)
        if self._shutdown or session is None or session.owner != owner:
            return False
        session.last_used = time.monotonic()
        offered = _offer(session.queue, dict(message))
        if not offered:
            self._sessions.pop(session_id, None)
            self.server._cancel_session_work(session)
        return offered

    def _security_error(self, request: Any) -> Any | None:
        if self.validate_host is not None and not self.validate_host(request):
            return Response(status_code=421)
        if (
            self.validate_origin is not None
            and request.headers.get("origin")
            and not self.validate_origin(request)
        ):
            return Response(status_code=403)
        return None

    async def handle_sse(self, request: Any) -> Any:
        """Open an event stream and advertise its message endpoint."""
        if self._shutdown:
            return Response(status_code=503)
        security_error = self._security_error(request)
        if security_error is not None:
            return security_error
        duplicate_error = _duplicate_header_error(request)
        if duplicate_error is not None:
            return duplicate_error
        if not _accepts(request.headers, "text/event-stream"):
            return Response(status_code=406)
        if len(self._sessions) >= self.max_sessions:
            return Response(status_code=503)
        session = _Session(
            id=secrets.token_urlsafe(32),
            protocol_version=LEGACY_PROTOCOL_VERSION,
            initialized=False,
            owner=self.session_owner(request),
            queue=_MessageQueue(maxsize=self.server.queue_size),
        )
        self._sessions[session.id] = session
        endpoint = f"{self.messages_path}?session_id={session.id}"

        def cleanup() -> None:
            self._sessions.pop(session.id, None)
            self.server._cancel_session_work(session)
            _close_queue(session.queue)

        async def generate() -> AsyncIterator[str]:
            try:
                yield encode_event(endpoint, event="endpoint")
                while True:
                    message = await session.queue.get()
                    if message is None:
                        break
                    yield _event(message)
            finally:
                cleanup()

        return StreamingResponse(
            generate(),
            content_type="text/event-stream",
            headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
            background=cleanup,
            disconnect_check_interval=0.1,
            disconnect_on_eof=True,
        )

    def _message_session(self, request: Any) -> tuple[_Session | None, Any]:
        session_id = request.query_params.get("session_id", [""])[0]
        session = self._sessions.get(session_id)
        if (
            session is None
            or session.owner != self.session_owner(request)
            or session.queue._mcp_closed
        ):
            return None, _http_error(None, INVALID_REQUEST, "Unknown session", 404)
        return session, None

    @staticmethod
    def _decode_message(request: Any) -> tuple[Mapping[str, Any] | None, Any]:
        if (
            request.headers.get("content-type", "").split(";", 1)[0].strip().lower()
            != "application/json"
        ):
            return None, Response(status_code=415)
        try:
            message = json.loads(request.body, parse_constant=_reject_json_constant)
        except (ValueError, RecursionError):
            return None, _http_error(None, PARSE_ERROR, "Parse error")
        if not isinstance(message, Mapping) or not _valid_envelope(message):
            return None, _http_error(None, INVALID_REQUEST, "Invalid Request")
        return message, None

    @staticmethod
    def _legacy_gate(session: _Session, message: Mapping[str, Any]) -> bool:
        """Return whether an id-less notification is safe to dispatch."""
        if "id" in message:
            return True
        method = message.get("method")
        if method == "notifications/cancelled":
            return True
        if method == "notifications/initialized":
            return session.initialize_received
        return session.initialized

    async def handle_message(self, request: Any) -> Any:
        """Accept one owner-checked client message for an existing SSE stream."""
        if self._shutdown:
            return Response(status_code=503)
        security_error = self._security_error(request)
        if security_error is not None:
            return security_error
        duplicate_error = _duplicate_header_error(request)
        if duplicate_error is not None:
            return duplicate_error
        session, session_error = self._message_session(request)
        if session_error is not None:
            return session_error
        assert session is not None
        if request.method == "DELETE":
            self._sessions.pop(session.id, None)
            self.server._cancel_session_work(session)
            _close_queue(session.queue)
            return Response(status_code=200)
        message, decode_error = self._decode_message(request)
        if decode_error is not None:
            return decode_error
        assert message is not None
        method = message.get("method")
        is_notification = "id" not in message
        if not self._legacy_gate(session, message):
            return Response(status_code=202)
        if not session.initialized and method != "initialize" and not is_notification:
            response = _error(
                message.get("id"), INVALID_REQUEST, "Session is not initialized"
            )
            if not _offer(session.queue, response):
                return Response(status_code=503)
            return Response(status_code=202)
        response, cancelled = await self.server._handle_session_message(
            session,
            message,
            protocol_version=session.protocol_version,
            session_id=session.id,
            request=request,
            principal=_principal(request),
            allowed_versions=(LEGACY_PROTOCOL_VERSION,),
        )
        if cancelled:
            return Response(status_code=202)
        if method == "initialize" and not is_notification and response:
            if "result" in response:
                session.protocol_version = response["result"]["protocolVersion"]
                session.initialize_received = True
        elif (
            method == "notifications/initialized"
            and is_notification
            and session.initialize_received
        ):
            session.initialized = True
        if response is not None and not _offer(session.queue, response):
            return Response(status_code=503)
        return Response(status_code=202)


__all__ = [
    "LATEST_PROTOCOL_VERSION",
    "MODERN_PROTOCOL_VERSIONS",
    "HANDSHAKE_PROTOCOL_VERSIONS",
    "SUPPORTED_PROTOCOL_VERSIONS",
    "LEGACY_PROTOCOL_VERSION",
    "PROTOCOL_VERSION_META_KEY",
    "CLIENT_INFO_META_KEY",
    "CLIENT_CAPABILITIES_META_KEY",
    "SERVER_INFO_META_KEY",
    "SUBSCRIPTION_ID_META_KEY",
    "MCP_SESSION_ID_HEADER",
    "MCP_PROTOCOL_VERSION_HEADER",
    "MCP_METHOD_HEADER",
    "MCP_NAME_HEADER",
    "PARSE_ERROR",
    "INVALID_REQUEST",
    "METHOD_NOT_FOUND",
    "INVALID_PARAMS",
    "INTERNAL_ERROR",
    "HEADER_MISMATCH",
    "MISSING_REQUIRED_CLIENT_CAPABILITY",
    "UNSUPPORTED_PROTOCOL_VERSION",
    "MCPError",
    "RequestContext",
    "MCPServer",
    "InMemorySubscriptionBus",
    "StdioServer",
    "StreamableHTTPServer",
    "LegacySSEServer",
    "get_request_context",
]
