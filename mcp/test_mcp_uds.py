"""MCPClient over a Unix domain socket (``uds=``).

A tiny asyncio HTTP server on a socket path answers the legacy
``initialize`` handshake, ``tools/list`` and ``tools/call``.  The URL host
cannot resolve, so success proves the request went through the socket.
"""

from __future__ import annotations

import asyncio
import importlib.util
import json
import shutil
import sys
import tempfile
from pathlib import Path

import pytest

_THIS_DIR = Path(__file__).resolve().parent


def _load_zerodep_mcp():
    spec = importlib.util.spec_from_file_location(
        "zerodep_mcp_uds", _THIS_DIR / "mcp.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


zd = _load_zerodep_mcp()

pytestmark = [
    pytest.mark.skipif(
        sys.platform == "win32", reason="Unix domain sockets are POSIX only"
    ),
    pytest.mark.asyncio,
]

HOST = "mcp-uds.invalid"


class _UnixMCPServer:
    def __init__(self) -> None:
        self.dir = tempfile.mkdtemp(prefix="zd-mcp-uds-")
        self.path = f"{self.dir}/s.sock"
        self.methods: list[str] = []
        self._server: asyncio.AbstractServer | None = None

    async def start(self) -> None:
        self._server = await asyncio.start_unix_server(self._handle, path=self.path)

    async def stop(self) -> None:
        assert self._server is not None
        self._server.close()
        await self._server.wait_closed()
        shutil.rmtree(self.dir, ignore_errors=True)

    async def _handle(self, reader, writer) -> None:
        try:
            while True:
                head = await reader.readuntil(b"\r\n\r\n")
                lines = head.decode("latin-1").split("\r\n")
                headers = {
                    k.lower(): v
                    for k, v in (
                        line.split(": ", 1) for line in lines[1:] if ": " in line
                    )
                }
                body = await reader.readexactly(int(headers.get("content-length", "0")))
                reply = self._respond(json.loads(body) if body else {})
                if reply is None:
                    writer.write(b"HTTP/1.1 202 Accepted\r\nContent-Length: 0\r\n\r\n")
                else:
                    payload = json.dumps(reply).encode()
                    writer.write(
                        b"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\n"
                        b"Content-Length: "
                        + str(len(payload)).encode()
                        + b"\r\n\r\n"
                        + payload
                    )
                await writer.drain()
        except (asyncio.IncompleteReadError, ConnectionError):
            pass
        finally:
            writer.close()

    def _respond(self, message: dict):
        method = message.get("method", "")
        self.methods.append(method)
        if "id" not in message:
            return None
        if method == "initialize":
            result = {
                "protocolVersion": message["params"]["protocolVersion"],
                "capabilities": {"tools": {"listChanged": True}},
                "serverInfo": {"name": "uds-fake", "version": "1"},
            }
        elif method == "tools/list":
            result = {
                "tools": [
                    {
                        "name": "echo",
                        "description": "d",
                        "inputSchema": {"type": "object"},
                    }
                ]
            }
        elif method == "tools/call":
            result = {"content": [{"type": "text", "text": "pong"}]}
        else:
            return {
                "jsonrpc": "2.0",
                "id": message["id"],
                "error": {"code": -32601, "message": "method not found"},
            }
        return {"jsonrpc": "2.0", "id": message["id"], "result": result}


async def test_client_talks_to_a_server_through_a_unix_socket():
    server = _UnixMCPServer()
    await server.start()
    try:
        async with zd.MCPClient(
            f"http://{HOST}/mcp", uds=server.path, protocol_version="2025-06-18"
        ) as client:
            tools = await client.list_tools()
            result = await client.call_tool("echo", {})
    finally:
        await server.stop()
    assert [tool.name for tool in tools] == ["echo"]
    assert result.text == "pong"
    assert "initialize" in server.methods


async def test_uds_and_proxy_are_mutually_exclusive():
    with pytest.raises(ValueError, match="uds"):
        zd.MCPClient(
            f"http://{HOST}/mcp", uds="/tmp/x.sock", proxy="http://127.0.0.1:1"
        )
