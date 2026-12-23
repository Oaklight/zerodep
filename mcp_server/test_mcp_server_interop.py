"""Interoperability tests with the sibling and official MCP clients."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

_HERE = Path(__file__).resolve().parent
_ROOT = _HERE.parent
sys.path.insert(0, str(_HERE))

from test_mcp_server_transports import RunningApp, make_server  # noqa: E402

from mcp_server import LegacySSEServer, StreamableHTTPServer  # noqa: E402


def _load_sibling_client():
    """Load the sibling client without polluting the official SDK module name."""
    spec = importlib.util.spec_from_file_location(
        "zerodep_mcp_server_interop_client", _ROOT / "mcp" / "mcp.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    saved_path = sys.path[:]
    saved_modules = {
        name: value
        for name, value in sys.modules.items()
        if name == "mcp" or name.startswith("mcp.")
    }
    sys.path = [
        entry for entry in sys.path if Path(entry or ".").resolve() != _ROOT / "mcp"
    ]
    for name in list(sys.modules):
        if name == "mcp" or name.startswith("mcp."):
            del sys.modules[name]
    try:
        spec.loader.exec_module(module)
    finally:
        sys.path[:] = saved_path
        for name in list(sys.modules):
            if name == "mcp" or name.startswith("mcp."):
                del sys.modules[name]
        sys.modules.update(saved_modules)
    return module


@pytest.mark.asyncio
@pytest.mark.parametrize("version", ["2026-07-28", "2025-11-25"])
async def test_sibling_client_streamable_http(version):
    mcp = _load_sibling_client()
    transport = StreamableHTTPServer(make_server(), json_response=True)
    with RunningApp(transport) as running:
        url = f"http://127.0.0.1:{running.port}/mcp"
        async with mcp.MCPClient(
            url, protocol_version=version, timeout=3, io_timeout=3
        ) as client:
            await client.initialize()
            assert client.protocol_version == version
            tools = await client.list_tools()
            assert [tool.name for tool in tools] == ["add"]
            result = await client.call_tool("add", {"a": 2, "b": 5})
            assert result.structured_content["value"] == 7
            assert not result.is_error


@pytest.mark.asyncio
async def test_sibling_client_legacy_sse():
    mcp = _load_sibling_client()
    transport = LegacySSEServer(make_server())
    with RunningApp(transport) as running:
        url = f"http://127.0.0.1:{running.port}/sse"
        async with mcp.MCPClient.from_sse(url, timeout=3, io_timeout=3) as client:
            initialized = await client.initialize()
            assert initialized.protocol_version == "2024-11-05"
            tools = await client.list_tools()
            assert [tool.name for tool in tools] == ["add"]
            result = await client.call_tool("add", {"a": 3, "b": 5})
            assert result.structured_content["value"] == 8


def _official_env():
    """Preserve external SDK paths while removing repository import paths."""
    import os

    env = dict(os.environ)
    entries = []
    for entry in env.get("PYTHONPATH", "").split(os.pathsep):
        candidate = Path(entry or os.curdir).resolve()
        if candidate == _ROOT or _ROOT in candidate.parents:
            continue
        if entry:
            entries.append(entry)
    env["PYTHONPATH"] = os.pathsep.join(entries)
    return env


def _require_official_sdk():
    """Skip only when a clean interpreter cannot import the official SDK."""
    import subprocess

    probe = subprocess.run(
        [
            sys.executable,
            "-c",
            "from mcp import ClientSession; "
            "from mcp.client.session import ClientSession",
        ],
        capture_output=True,
        text=True,
        env=_official_env(),
        cwd=_ROOT,
        check=False,
    )
    if probe.returncode != 0:
        pytest.skip("official SDK is optional")


def _official_probe(source, *args):
    """Run an official SDK probe without the sibling mcp.py shadowing it."""
    import subprocess

    _require_official_sdk()
    process = subprocess.run(
        [
            sys.executable,
            "-c",
            source,
            str(_HERE),
            *args,
        ],
        capture_output=True,
        text=True,
        timeout=20,
        env=_official_env(),
        cwd=_ROOT,
        check=False,
    )
    assert process.returncode == 0, process.stderr


def test_official_sdk_pythonpath_only_discovery_is_not_skipped(monkeypatch, tmp_path):
    """Preserve non-repository SDK paths when user site is disabled."""
    import os
    import subprocess

    _require_official_sdk()
    sdk_root = Path(
        subprocess.check_output(
            [
                sys.executable,
                "-c",
                "import mcp, pathlib; print(pathlib.Path(mcp.__file__).parent.parent)",
            ],
            text=True,
            env=_official_env(),
        ).strip()
    )
    monkeypatch.setenv("PYTHONNOUSERSITE", "1")
    monkeypatch.setenv(
        "PYTHONPATH",
        os.pathsep.join([str(sdk_root), str(_ROOT / "mcp"), str(tmp_path)]),
    )
    env = _official_env()
    assert str(sdk_root) in env["PYTHONPATH"].split(os.pathsep)
    assert str(_ROOT / "mcp") not in env["PYTHONPATH"].split(os.pathsep)
    assert str(tmp_path) in env["PYTHONPATH"].split(os.pathsep)
    _official_probe(
        """
import mcp
from pathlib import Path
assert Path(mcp.__file__).is_file()
from mcp import ClientSession
"""
    )


def test_official_sdk_streamable_http_modern_and_handshake():
    _require_official_sdk()
    _official_probe(
        """
import asyncio, sys
sys.path.insert(0, sys.argv[1])
from test_mcp_server_transports import RunningApp, make_server
from mcp_server import StreamableHTTPServer
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
async def main():
    for modern in (True, False):
        transport = StreamableHTTPServer(make_server(), json_response=True)
        with RunningApp(transport) as running:
            url = f"http://127.0.0.1:{running.port}/mcp"
            async with streamable_http_client(url) as (read, write):
                async with ClientSession(read, write) as session:
                    if modern:
                        await session.discover()
                        assert session.protocol_version == "2026-07-28"
                    else:
                        result = await session.initialize()
                        assert result.protocol_version == "2025-11-25"
                    tools = await session.list_tools()
                    assert [tool.name for tool in tools.tools] == ["add"]
                    result = await session.call_tool("add", {"a": 4, "b": 6})
                    assert result.structured_content["value"] == 10
asyncio.run(main())
"""
    )


def test_official_sdk_legacy_sse():
    _require_official_sdk()
    _official_probe(
        """
import asyncio, sys
sys.path.insert(0, sys.argv[1])
from test_mcp_server_transports import RunningApp, make_server
from mcp_server import LegacySSEServer
from mcp import ClientSession
from mcp.client.sse import sse_client
async def main():
    transport = LegacySSEServer(make_server())
    with RunningApp(transport) as running:
        url = f"http://127.0.0.1:{running.port}/sse"
        async with sse_client(url) as (read, write):
            async with ClientSession(read, write) as session:
                result = await session.initialize()
                assert result.protocol_version == "2024-11-05"
                tools = await session.list_tools()
                assert [tool.name for tool in tools.tools] == ["add"]
                result = await session.call_tool("add", {"a": 5, "b": 6})
                assert result.structured_content["value"] == 11
asyncio.run(main())
"""
    )


def test_official_sdk_modern_subscription():
    _require_official_sdk()
    _official_probe(
        """
import asyncio, sys
sys.path.insert(0, sys.argv[1])
from test_mcp_server_transports import RunningApp, make_server
from mcp_server import StreamableHTTPServer, InMemorySubscriptionBus
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
from mcp.client.subscriptions import listen
async def main():
    bus = InMemorySubscriptionBus()
    transport = StreamableHTTPServer(make_server(subscription_bus=bus))
    with RunningApp(transport) as running:
        url = f"http://127.0.0.1:{running.port}/mcp"
        async with streamable_http_client(url) as (read, write):
            async with ClientSession(read, write, read_timeout_seconds=3) as session:
                await session.discover()
                async with listen(session, tools_list_changed=True) as subscription:
                    await bus.publish(
                        {"jsonrpc": "2.0", "method": "notifications/tools/list_changed"}
                    )
                    event = await asyncio.wait_for(anext(subscription), timeout=3)
                    assert type(event).__name__ == "ToolsListChanged"
asyncio.run(main())
"""
    )


def test_official_sdk_stdio_handshake_and_modern():
    _require_official_sdk()
    driver = """
import asyncio, sys
sys.path.insert(0, sys.argv[1])
from mcp_server import MCPServer, StdioServer, InMemorySubscriptionBus
bus = InMemorySubscriptionBus()
async def list_tools(ctx, params):
    return {"tools": [{"name": "echo", "inputSchema": {"type": "object"}}]}
async def call_tool(ctx, name, arguments):
    if arguments["text"] == "publish":
        await bus.publish(
            {"jsonrpc": "2.0", "method": "notifications/tools/list_changed"}
        )
    return {"content": [{"type": "text", "text": arguments["text"]}], "isError": False}
async def main():
    loop = asyncio.get_running_loop()
    reader = asyncio.StreamReader()
    reader_feed = reader.feed_data
    writer_transport, writer_protocol = await loop.connect_write_pipe(
        asyncio.streams.FlowControlMixin, sys.stdout.buffer
    )
    writer = asyncio.StreamWriter(writer_transport, writer_protocol, None, loop)
    server = MCPServer(
        "official-stdio", version="1", list_tools=list_tools, call_tool=call_tool,
        subscription_bus=bus,
        queue_size=int(sys.argv[3]) if len(sys.argv) > 3 else 256,
    )
    transport = StdioServer(server, modern=sys.argv[2] == "modern")
    task = asyncio.create_task(transport.serve(reader, writer))
    while True:
        line = await loop.run_in_executor(None, sys.stdin.buffer.readline)
        if not line:
            reader.feed_eof()
            break
        reader_feed(line)
    await task
asyncio.run(main())
"""
    probe = """
import asyncio, sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.client.subscriptions import listen
async def main():
    overflow = len(sys.argv) > 3 and sys.argv[3] == "overflow"
    for modern in ((True,) if overflow else (False, True)):
        params = StdioServerParameters(
            command=sys.executable,
            args=[
                "-I", "-c", sys.argv[2], sys.argv[1],
                "modern" if modern else "handshake",
                *(["1"] if overflow else []),
            ],
        )
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write, read_timeout_seconds=3) as session:
                if modern:
                    await session.discover()
                    assert session.protocol_version == "2026-07-28"
                else:
                    result = await session.initialize()
                    assert result.protocol_version == "2025-11-25"
                tools = await session.list_tools()
                assert [tool.name for tool in tools.tools] == ["echo"]
                result = await session.call_tool("echo", {"text": "hello"})
                assert result.content[0].text == "hello"
                if modern:
                    from mcp.client.subscriptions import SubscriptionLost
                    async with listen(session, tools_list_changed=True) as subscription:
                        if overflow:
                            await session.call_tool("echo", {"text": "publish"})
                            await session.call_tool("echo", {"text": "publish"})
                            try:
                                await asyncio.wait_for(anext(subscription), timeout=3)
                            except SubscriptionLost:
                                pass
                            else:
                                raise AssertionError(
                                    "overflow did not terminate subscription"
                                )
                        else:
                            await session.call_tool("echo", {"text": "publish"})
                            event = await asyncio.wait_for(
                                anext(subscription), timeout=3
                            )
                            assert type(event).__name__ == "ToolsListChanged"
                    tools = await session.list_tools()
                    assert [tool.name for tool in tools.tools] == ["echo"]
asyncio.run(main())
"""
    _official_probe(probe, driver)


def test_official_sdk_stdio_subscription_overflow_terminates_promptly():
    _require_official_sdk()
    driver = """
import asyncio, sys
sys.path.insert(0, sys.argv[1])
from mcp_server import MCPServer, StdioServer, InMemorySubscriptionBus
bus = InMemorySubscriptionBus()
async def list_tools(ctx, params):
    return {"tools": [{"name": "echo", "inputSchema": {"type": "object"}}]}
async def call_tool(ctx, name, arguments):
    for listener in list(bus._listeners.values()):
        listener({"jsonrpc": "2.0", "method": "notifications/tools/list_changed"})
        listener({"jsonrpc": "2.0", "method": "notifications/tools/list_changed"})
    return {"content": [{"type": "text", "text": "published"}], "isError": False}
async def main():
    loop = asyncio.get_running_loop()
    reader = asyncio.StreamReader()
    writer_transport, writer_protocol = await loop.connect_write_pipe(
        asyncio.streams.FlowControlMixin, sys.stdout.buffer
    )
    writer = asyncio.StreamWriter(writer_transport, writer_protocol, None, loop)
    server = MCPServer(
        "official-overflow", list_tools=list_tools, call_tool=call_tool,
        subscription_bus=bus, queue_size=1,
    )
    task = asyncio.create_task(StdioServer(server, modern=True).serve(reader, writer))
    while True:
        line = await loop.run_in_executor(None, sys.stdin.buffer.readline)
        if not line:
            reader.feed_eof()
            break
        reader.feed_data(line)
    await task
asyncio.run(main())
"""
    probe = """
import asyncio, sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.client.subscriptions import listen, SubscriptionLost
async def main():
    params = StdioServerParameters(
        command=sys.executable, args=["-I", "-c", sys.argv[2], sys.argv[1]]
    )
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write, read_timeout_seconds=3) as session:
            await session.discover()
            async with listen(session, tools_list_changed=True) as subscription:
                await session.call_tool("echo", {})
                try:
                    await asyncio.wait_for(anext(subscription), timeout=3)
                except SubscriptionLost:
                    pass
                else:
                    raise AssertionError("overflow left subscription blocked")
            tools = await session.list_tools()
            assert [tool.name for tool in tools.tools] == ["echo"]
asyncio.run(main())
"""
    _official_probe(probe, driver)
