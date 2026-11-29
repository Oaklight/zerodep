"""Benchmarks: MCP stdio transport against a local server and the official SDK.

Every case uses a real child process and newline-delimited JSON-RPC.  The
zerodep cases run without the official SDK; the comparison cases skip when
``mcp`` is not importable.
"""

from __future__ import annotations

import asyncio
import concurrent.futures
import contextlib
import importlib.util
import itertools
import json
import os
import sys
import threading
import time
from collections.abc import AsyncIterator, Callable, Coroutine
from pathlib import Path
from typing import Any

import pytest

# Every case takes the ``benchmark`` fixture.  Without the plugin they would
# be errors rather than skips.
pytest.importorskip("pytest_benchmark")

_THIS_DIR = Path(__file__).resolve().parent
_REPO_ROOT = _THIS_DIR.parent


def _load_zerodep() -> Any:
    """Load ``mcp/mcp.py`` under a private name."""
    spec = importlib.util.spec_from_file_location(
        "zerodep_mcp_stdio_bench", _THIS_DIR / "mcp.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


mcp_zd = _load_zerodep()

_SDK: dict[str, Any] | None = None


def _sdk() -> dict[str, Any]:
    """Import the official SDK with this directory removed from ``sys.path``.

    The local ``mcp`` directory shadows the installed package, so the import
    runs with the repository paths stripped and the previous ``mcp.*`` modules
    restored afterwards.  ``pytest.importorskip`` turns a missing package into
    a clean skip for the comparison cases only.
    """
    global _SDK
    if _SDK is not None:
        return _SDK
    saved_path = sys.path[:]
    saved_modules = {
        name: module
        for name, module in sys.modules.items()
        if name == "mcp" or name.startswith("mcp.")
    }
    blocked = {str(_THIS_DIR), str(_REPO_ROOT), os.getcwd()}
    sys.path = [
        path for path in sys.path if os.path.abspath(path or os.getcwd()) not in blocked
    ]
    for name in list(sys.modules):
        if name == "mcp" or name.startswith("mcp."):
            sys.modules.pop(name, None)
    try:
        pytest.importorskip("mcp", reason="official mcp SDK is not installed")
        import mcp.types as types
        from mcp.client.stdio import StdioServerParameters, stdio_client

        from mcp import ClientSession

        _SDK = {
            "types": types,
            "ClientSession": ClientSession,
            "StdioServerParameters": StdioServerParameters,
            "stdio_client": stdio_client,
        }
        return _SDK
    finally:
        sys.path = saved_path
        for name in list(sys.modules):
            if name == "mcp" or name.startswith("mcp."):
                sys.modules.pop(name, None)
        sys.modules.update(saved_modules)


# ── Fake stdio server ──


_ECHO_SERVER = r"""
import json
import sys

STDIN = sys.stdin.buffer
STDOUT = sys.stdout.buffer
TOOLS = [
    {
        "name": "echo",
        "description": "Echo text",
        "inputSchema": {
            "type": "object",
            "properties": {"text": {"type": "string"}},
            "required": ["text"],
        },
    }
]


def send(payload):
    STDOUT.write(
        (json.dumps(payload, separators=(",", ":")) + "\n").encode("utf-8")
    )
    STDOUT.flush()


def result(message, payload):
    return {"jsonrpc": "2.0", "id": message.get("id"), "result": payload}


def handle(message):
    method = message.get("method")
    if method == "server/discover":
        send(
            result(
                message,
                {
                    "supportedVersions": ["2026-07-28"],
                    "capabilities": {"tools": {"listChanged": True}},
                    "resultType": "complete",
                    "_meta": {
                        "io.modelcontextprotocol/serverInfo": {
                            "name": "bench-stdio",
                            "version": "1.0.0",
                        }
                    },
                },
            )
        )
        return
    if method == "initialize":
        params = message.get("params") or {}
        send(
            result(
                message,
                {
                    "protocolVersion": params.get("protocolVersion")
                    or "2025-11-25",
                    "capabilities": {"tools": {"listChanged": True}},
                    "serverInfo": {"name": "bench-stdio", "version": "1.0.0"},
                },
            )
        )
        return
    if method == "notifications/initialized":
        return
    if method == "tools/list":
        send(result(message, {"tools": TOOLS}))
        return
    if method == "tools/call":
        params = message.get("params") or {}
        arguments = params.get("arguments") or {}
        send(
            result(
                message,
                {
                    "content": [
                        {"type": "text", "text": str(arguments.get("text", ""))}
                    ],
                    "isError": False,
                },
            )
        )
        return
    if method == "debug/ping":
        send(result(message, {"ok": True, "id": message.get("id")}))
        return
    send(
        {
            "jsonrpc": "2.0",
            "id": message.get("id"),
            "error": {"code": -32601, "message": "method not found"},
        }
    )


while True:
    line = STDIN.readline()
    if not line:
        break
    try:
        message = json.loads(line)
    except ValueError:
        continue
    if isinstance(message, dict):
        handle(message)
"""


@pytest.fixture(scope="module")
def echo_server(tmp_path_factory: Any) -> str:
    """Write the fake stdio server once for the module."""
    path = tmp_path_factory.mktemp("mcp-stdio-bench") / "echo_server.py"
    path.write_text(_ECHO_SERVER, encoding="utf-8")
    return str(path)


# ── Async bridge ──


class _LoopThread:
    """Run one asyncio loop in a background thread for the whole benchmark."""

    def __init__(self) -> None:
        self._loop = asyncio.new_event_loop()
        self._running = threading.Event()
        self._thread = threading.Thread(
            target=self._run, name="mcp-stdio-bench-loop", daemon=True
        )
        self._thread.start()
        self._running.wait(10)

    def _run(self) -> None:
        asyncio.set_event_loop(self._loop)
        self._running.set()
        self._loop.run_forever()

    def submit(self, coro: Coroutine[Any, Any, Any]) -> concurrent.futures.Future:
        return asyncio.run_coroutine_threadsafe(coro, self._loop)

    def call(self, coro: Coroutine[Any, Any, Any], timeout: float = 120) -> Any:
        return self.submit(coro).result(timeout=timeout)

    def call_soon(self, callback: Callable[..., Any], *args: Any) -> None:
        self._loop.call_soon_threadsafe(callback, *args)

    def close(self) -> None:
        self._loop.call_soon_threadsafe(self._loop.stop)
        self._thread.join(timeout=10)
        if not self._loop.is_closed():
            self._loop.close()


class _SessionWorker:
    """Keep one async session open in a driver task.

    The session is entered and exited by the same task, which keeps anyio
    cancel scopes owned by the SDK happy.
    """

    def __init__(
        self,
        loop_thread: _LoopThread,
        session_cm: Any,
    ) -> None:
        self._loop_thread = loop_thread
        self._queue: asyncio.Queue | None = None
        self._ready = threading.Event()
        self._failure: BaseException | None = None
        self._driver = loop_thread.submit(self._run(session_cm))
        if not self._ready.wait(30):
            raise RuntimeError("the benchmark session did not start")
        if self._failure is not None:
            raise self._failure

    async def _run(self, session_cm: Any) -> None:
        self._queue = asyncio.Queue()
        try:
            async with session_cm as session:
                self._ready.set()
                while True:
                    item = await self._queue.get()
                    if item is None:
                        break
                    function, future = item
                    try:
                        future.set_result(await function(session))
                    except BaseException as exc:
                        future.set_exception(exc)
        except BaseException as exc:
            self._failure = exc
            self._ready.set()

    def call(self, function: Callable[[Any], Coroutine], timeout: float = 120):
        future: concurrent.futures.Future = concurrent.futures.Future()
        assert self._queue is not None
        self._loop_thread.call_soon(self._queue.put_nowait, (function, future))
        return future.result(timeout=timeout)

    def close(self) -> None:
        if self._queue is not None:
            self._loop_thread.call_soon(self._queue.put_nowait, None)
        try:
            self._driver.result(timeout=120)
        except Exception:
            pass


@contextlib.asynccontextmanager
async def _zd_session(script: str) -> AsyncIterator[Any]:
    client = mcp_zd.MCPClient.from_stdio(sys.executable, [script], timeout=10.0)
    async with client:
        yield client


@contextlib.asynccontextmanager
async def _zd_transport(script: str) -> AsyncIterator[Any]:
    transport = mcp_zd.StdioTransport(sys.executable, [script], timeout=10.0)
    await transport.start()
    try:
        yield transport
    finally:
        await transport.close()


@contextlib.asynccontextmanager
async def _sdk_session(sdk: dict[str, Any], script: str) -> AsyncIterator[Any]:
    params = sdk["StdioServerParameters"](command=sys.executable, args=[script])
    async with sdk["stdio_client"](params) as (read, write):
        async with sdk["ClientSession"](read, write) as session:
            await session.initialize()
            yield session


async def _list_once(session: Any) -> Any:
    return await session.list_tools()


async def _list_burst(session: Any, count: int) -> None:
    await asyncio.gather(*(session.list_tools() for _ in range(count)))


_PING_IDS = itertools.count(1)


async def _ping(transport: Any) -> Any:
    return await transport.request(
        {"jsonrpc": "2.0", "id": next(_PING_IDS), "method": "debug/ping"}
    )


async def _cold_start_zd(script: str) -> None:
    client = mcp_zd.MCPClient.from_stdio(sys.executable, [script], timeout=10.0)
    async with client:
        await client.list_tools()


async def _cold_start_sdk(sdk: dict[str, Any], script: str) -> None:
    params = sdk["StdioServerParameters"](command=sys.executable, args=[script])
    async with sdk["stdio_client"](params) as (read, write):
        async with sdk["ClientSession"](read, write) as session:
            await session.initialize()
            await session.list_tools()


def _cold_start_zd_sync(script: str) -> None:
    asyncio.run(_cold_start_zd(script))


def _cold_start_sdk_sync(sdk: dict[str, Any], script: str) -> None:
    asyncio.run(_cold_start_sdk(sdk, script))


# ── Realistic tools/list payload ──


TOOL = {
    "name": "get_weather",
    "title": "Weather Information Provider",
    "description": "Get current weather information for a location",
    "inputSchema": {
        "type": "object",
        "properties": {
            "location": {"type": "string", "description": "City name or zip code"}
        },
        "required": ["location"],
    },
    "outputSchema": {"type": "object"},
    "annotations": {"readOnlyHint": True},
    "icons": [{"src": "https://example.test/weather.png", "mimeType": "image/png"}],
    "execution": {"taskSupport": "optional"},
}

TOOL_LIST = {
    "tools": [
        {**TOOL, "name": f"tool-{index}", "title": f"Tool {index}"}
        for index in range(50)
    ],
    "nextCursor": "next-page",
}

TOOL_LIST_WIRE = json.dumps(TOOL_LIST)


# ── Round trip and throughput ──


def test_bench_stdio_round_trip_zerodep(benchmark: Any, echo_server: str) -> None:
    """One tools/list round trip through ``StdioTransport``."""
    loop_thread = _LoopThread()
    worker = _SessionWorker(loop_thread, _zd_session(echo_server))
    try:
        benchmark(lambda: worker.call(lambda client: _list_once(client)))
    finally:
        worker.close()
        loop_thread.close()


def test_bench_stdio_transport_ping_zerodep(benchmark: Any, echo_server: str) -> None:
    """One raw request/response through ``StdioTransport``."""
    loop_thread = _LoopThread()
    worker = _SessionWorker(loop_thread, _zd_transport(echo_server))
    try:
        benchmark(lambda: worker.call(lambda transport: _ping(transport)))
    finally:
        worker.close()
        loop_thread.close()


def test_bench_stdio_throughput_zerodep(benchmark: Any, echo_server: str) -> None:
    """Eight concurrent tools/list requests per measured round trip."""
    loop_thread = _LoopThread()
    worker = _SessionWorker(loop_thread, _zd_session(echo_server))
    try:
        benchmark(lambda: worker.call(lambda client: _list_burst(client, 8)))
    finally:
        worker.close()
        loop_thread.close()


def test_bench_stdio_round_trip_sdk(benchmark: Any, echo_server: str) -> None:
    """One tools/list round trip through the official SDK stdio session."""
    sdk = _sdk()
    loop_thread = _LoopThread()
    worker = _SessionWorker(loop_thread, _sdk_session(sdk, echo_server))
    try:
        benchmark(lambda: worker.call(lambda session: _list_once(session)))
    finally:
        worker.close()
        loop_thread.close()


def test_bench_stdio_start_initialize_shutdown_zerodep(
    benchmark: Any, echo_server: str
) -> None:
    """Spawn, initialize, list tools and shut down with zerodep."""
    benchmark.pedantic(lambda: _cold_start_zd_sync(echo_server), rounds=5, iterations=1)


def test_bench_stdio_start_initialize_shutdown_sdk(
    benchmark: Any, echo_server: str
) -> None:
    """Spawn, initialize, list tools and shut down with the SDK."""
    sdk = _sdk()
    benchmark.pedantic(
        lambda: _cold_start_sdk_sync(sdk, echo_server), rounds=5, iterations=1
    )


# ── Encode and parse ──


def test_bench_tools_list_encode_parse_zerodep(benchmark: Any) -> None:
    """Decode, validate and re-encode a 50-tool list with zerodep."""

    def round_trip() -> str:
        raw = json.loads(TOOL_LIST_WIRE)
        parsed = mcp_zd.ListToolsResult.from_dict(raw)
        return json.dumps(parsed.to_dict(), separators=(",", ":"))

    benchmark(round_trip)


def test_bench_tools_list_encode_parse_sdk(benchmark: Any) -> None:
    """Decode, validate and re-encode a 50-tool list with the SDK."""
    types = _sdk()["types"]

    def round_trip() -> str:
        raw = json.loads(TOOL_LIST_WIRE)
        parsed = types.ListToolsResult.model_validate(raw)
        return json.dumps(
            parsed.model_dump(by_alias=True, mode="json"), separators=(",", ":")
        )

    benchmark(round_trip)


# ── Direct comparison ──


def test_stdio_round_trip_ratio_vs_sdk(echo_server: str) -> None:
    """Zerodep stays within a generous factor of the SDK round trip."""
    sdk = _sdk()
    loop_thread = _LoopThread()
    zd_worker = _SessionWorker(loop_thread, _zd_session(echo_server))
    sdk_worker = _SessionWorker(loop_thread, _sdk_session(sdk, echo_server))

    def measure(worker: _SessionWorker, count: int) -> float:
        for _ in range(5):
            worker.call(lambda session: _list_once(session))
        started = time.perf_counter()
        for _ in range(count):
            worker.call(lambda session: _list_once(session))
        return time.perf_counter() - started

    try:
        zerodep_elapsed = measure(zd_worker, 40)
        sdk_elapsed = measure(sdk_worker, 40)
    finally:
        zd_worker.close()
        sdk_worker.close()
        loop_thread.close()

    assert zerodep_elapsed > 0
    assert sdk_elapsed > 0
    assert zerodep_elapsed <= sdk_elapsed * 8, (
        f"stdio round trip {zerodep_elapsed:.4f}s vs SDK {sdk_elapsed:.4f}s"
    )
