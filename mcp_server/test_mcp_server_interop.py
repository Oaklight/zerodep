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


def _require_official_sdk():
    """Skip only when a clean interpreter cannot import the official SDK."""
    import os
    import subprocess

    env = dict(os.environ)
    env["PYTHONPATH"] = ""
    probe = subprocess.run(
        [
            sys.executable,
            "-I",
            "-c",
            "from mcp import ClientSession; "
            "from mcp.client.session import ClientSession",
        ],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    if probe.returncode != 0:
        pytest.skip("official SDK is optional")


def _official_probe(source, *args):
    """Run an official SDK probe without the sibling mcp.py shadowing it."""
    import os
    import subprocess

    _require_official_sdk()
    env = dict(os.environ)
    env["PYTHONPATH"] = ""
    process = subprocess.run(
        [
            sys.executable,
            "-I",
            "-c",
            source,
            str(_HERE),
            *args,
        ],
        capture_output=True,
        text=True,
        timeout=20,
        env=env,
        check=False,
    )
    assert process.returncode == 0, process.stderr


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
from mcp_server import MCPServer, StdioServer
async def list_tools(ctx, params):
    return {"tools": [{"name": "echo", "inputSchema": {"type": "object"}}]}
async def call_tool(ctx, name, arguments):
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
        "official-stdio", version="1", list_tools=list_tools, call_tool=call_tool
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
async def main():
    for modern in (False, True):
        params = StdioServerParameters(
            command=sys.executable,
            args=[
                "-I", "-c", sys.argv[2], sys.argv[1],
                "modern" if modern else "handshake",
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
asyncio.run(main())
"""
    _official_probe(probe, driver)
