"""Tests for ``uds``: connecting through a Unix domain socket.

A local asyncio server listens on a socket path.  The URL host is a name
that cannot resolve, so any request that succeeds went through the socket.
"""

from __future__ import annotations

import asyncio
import os
import shutil
import sys
import tempfile

import pytest
import pytest_asyncio

from httpclient import AsyncClient, HttpConnectionError, aclose_pools, async_get

pytestmark = [
    pytest.mark.skipif(
        sys.platform == "win32", reason="Unix domain sockets are POSIX only"
    ),
    pytest.mark.asyncio,
]

HOST = "uds.invalid"


class _Server:
    """Tiny HTTP/1.1 server on a Unix socket that records what it saw."""

    def __init__(self) -> None:
        self.requests: list[tuple[str, dict[str, str]]] = []
        self.connections = 0
        self._server: asyncio.AbstractServer | None = None
        self._dir = tempfile.mkdtemp(prefix="zd-uds-")
        self.path = os.path.join(self._dir, "s.sock")

    async def start(self) -> None:
        self._server = await asyncio.start_unix_server(self._handle, path=self.path)

    async def stop(self) -> None:
        assert self._server is not None
        self._server.close()
        await self._server.wait_closed()
        shutil.rmtree(self._dir, ignore_errors=True)

    async def _handle(self, reader, writer) -> None:
        self.connections += 1
        try:
            while True:
                head = await reader.readuntil(b"\r\n\r\n")
                lines = head.decode("latin-1").split("\r\n")
                headers = {}
                for line in lines[1:]:
                    if ": " in line:
                        name, value = line.split(": ", 1)
                        headers[name.lower()] = value
                target = lines[0].split(" ")[1]
                self.requests.append((target, headers))
                if target == "/jump":
                    writer.write(
                        b"HTTP/1.1 302 Found\r\nLocation: http://other.invalid/x\r\n"
                        b"Content-Length: 0\r\n\r\n"
                    )
                else:
                    body = b"via-uds"
                    writer.write(
                        b"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\n"
                        b"Content-Length: "
                        + str(len(body)).encode()
                        + b"\r\n\r\n"
                        + body
                    )
                await writer.drain()
        except (asyncio.IncompleteReadError, ConnectionError):
            pass
        finally:
            writer.close()


@pytest_asyncio.fixture
async def server():
    srv = _Server()
    await srv.start()
    try:
        yield srv
    finally:
        await srv.stop()


class TestUds:
    async def test_request_goes_through_socket(self, server):
        async with AsyncClient(uds=server.path) as client:
            resp = await client.get(f"http://{HOST}/hello")
        assert resp.status_code == 200
        assert resp.text == "via-uds"
        target, headers = server.requests[0]
        assert target == "/hello"
        assert headers["host"] == HOST

    async def test_module_helper_accepts_uds(self, server):
        try:
            resp = await async_get(f"http://{HOST}/hello", uds=server.path)
        finally:
            # The default pool keeps the connection open; the server cannot
            # finish closing while it does.
            await aclose_pools()
        assert resp.text == "via-uds"

    async def test_connection_is_pooled(self, server):
        async with AsyncClient(uds=server.path) as client:
            await client.get(f"http://{HOST}/a")
            await client.get(f"http://{HOST}/b")
        assert len(server.requests) == 2
        assert server.connections == 1

    async def test_streaming_response(self, server):
        async with AsyncClient(uds=server.path) as client:
            resp = await client.get(f"http://{HOST}/hello", stream=True)
            body = b"".join([chunk async for chunk in resp.aiter_bytes()])
            await resp.aclose()
        assert body == b"via-uds"

    async def test_missing_socket_is_a_connection_error(self, tmp_path):
        async with AsyncClient(uds=str(tmp_path / "absent.sock")) as client:
            with pytest.raises(HttpConnectionError, match="unix socket"):
                await client.get(f"http://{HOST}/hello")

    async def test_cross_origin_redirect_drops_the_socket(self, server):
        async with AsyncClient(uds=server.path, timeout=2) as client:
            with pytest.raises(HttpConnectionError):
                await client.get(f"http://{HOST}/jump")
        # Only the first hop reached the socket; the redirect target
        # (other.invalid) was resolved over TCP and failed.
        assert [target for target, _ in server.requests] == ["/jump"]

    async def test_proxy_combination_is_rejected(self):
        with pytest.raises(ValueError, match="uds"):
            AsyncClient(uds="/tmp/x.sock", proxy="http://127.0.0.1:1")

    async def test_per_request_proxy_combination_is_rejected(self):
        with pytest.raises(ValueError, match="uds"):
            await async_get(
                f"http://{HOST}/", uds="/tmp/x.sock", proxy="http://127.0.0.1:1"
            )


class TestPoolKeys:
    async def test_a_socket_connection_is_not_pooled_with_tcp(self, server):
        async with AsyncClient(uds=server.path) as client:
            await client.get(f"http://{HOST}/a")
            keys = set(client._pool._pool)
        assert keys == {(HOST, 80, False, True, None, server.path)}

    async def test_tcp_keys_keep_their_original_shape(self):
        from httpclient import _async_pool_key

        assert _async_pool_key("h", 80, False, True, None, None) == (
            "h",
            80,
            False,
            True,
            None,
        )
