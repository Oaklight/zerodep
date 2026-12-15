"""A streamed body shorter than its Content-Length is an error (#236)."""

from __future__ import annotations

import asyncio
import socketserver
import threading

import pytest

import httpclient


class _ShortServer(socketserver.ThreadingTCPServer):
    """Declares 128 bytes, sends 32, closes."""

    daemon_threads = True
    allow_reuse_address = True

    def __init__(self):
        super().__init__(("127.0.0.1", 0), _ShortHandler)


class _ShortHandler(socketserver.StreamRequestHandler):
    def handle(self) -> None:
        self.rfile.readline()
        while True:
            header = self.rfile.readline()
            if header in (b"\r\n", b"\n", b""):
                break
        self.wfile.write(
            b"HTTP/1.1 200 OK\r\nContent-Length: 128\r\n"
            b"Content-Type: application/octet-stream\r\n"
            b"Connection: close\r\n\r\n" + b"x" * 32
        )
        self.wfile.flush()


class _FullServer(socketserver.ThreadingTCPServer):
    """Declares 2 bytes and sends them all."""

    daemon_threads = True
    allow_reuse_address = True

    def __init__(self):
        super().__init__(("127.0.0.1", 0), _FullHandler)


class _FullHandler(socketserver.StreamRequestHandler):
    def handle(self) -> None:
        self.rfile.readline()
        while True:
            header = self.rfile.readline()
            if header in (b"\r\n", b"\n", b""):
                break
        self.wfile.write(
            b"HTTP/1.1 200 OK\r\nContent-Length: 2\r\n"
            b"Content-Type: text/plain\r\nConnection: close\r\n\r\nhi"
        )
        self.wfile.flush()


class _NoBodyServer(socketserver.ThreadingTCPServer):
    """Declares 128 bytes but never sends a body (HEAD / 304)."""

    daemon_threads = True
    allow_reuse_address = True

    def __init__(self):
        super().__init__(("127.0.0.1", 0), _NoBodyHandler)


class _NoBodyHandler(socketserver.StreamRequestHandler):
    def handle(self) -> None:
        request_line = self.rfile.readline()
        while True:
            header = self.rfile.readline()
            if header in (b"\r\n", b"\n", b""):
                break
        if b" /not-modified " in request_line:
            self.wfile.write(
                b"HTTP/1.1 304 Not Modified\r\nContent-Length: 128\r\n\r\n"
            )
        else:
            self.wfile.write(b"HTTP/1.1 200 OK\r\nContent-Length: 128\r\n\r\n")
        self.wfile.flush()


@pytest.fixture
def short_url():
    server = _ShortServer()
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    host, port = server.server_address[:2]
    try:
        yield f"http://{host}:{port}/short"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def test_buffered_read_rejects_a_short_body(short_url):
    with pytest.raises(httpclient.HttpConnectionError):
        httpclient.get(short_url)


def test_stream_read_rejects_a_short_body(short_url):
    response = httpclient.get(short_url, stream=True)
    try:
        with pytest.raises(httpclient.HttpConnectionError):
            response.read()
    finally:
        response.close()


def test_stream_iter_bytes_rejects_a_short_body(short_url):
    response = httpclient.get(short_url, stream=True)
    seen = b""
    try:
        with pytest.raises(httpclient.HttpConnectionError):
            for chunk in response.iter_bytes(8):
                seen += chunk
    finally:
        response.close()
    assert seen == b"x" * 32


def test_stream_body_complete_does_not_fire_for_a_short_body(short_url):
    events: list[str] = []
    response = httpclient.get(
        short_url,
        stream=True,
        on_timing=lambda event, _elapsed: events.append(event),
    )
    try:
        with pytest.raises(httpclient.HttpConnectionError):
            response.read()
    finally:
        response.close()
    assert events == ["request_started", "headers_received"]


def test_repeated_read_after_a_complete_body_stays_clean():
    server = _FullServer()
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    host, port = server.server_address[:2]
    response = httpclient.get(f"http://{host}:{port}/full", stream=True)
    try:
        assert response.read() == b"hi"
        assert response.read() == b""
    finally:
        response.close()
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def test_head_and_304_tolerate_a_declared_length():
    server = _NoBodyServer()
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    host, port = server.server_address[:2]
    base = f"http://{host}:{port}"
    try:
        response = httpclient.head(f"{base}/head", stream=True)
        try:
            assert response.read() == b""
        finally:
            response.close()

        response = httpclient.get(f"{base}/not-modified", stream=True)
        try:
            assert response.status_code == 304
            assert response.read() == b""
        finally:
            response.close()

        async def run():
            response = await httpclient.async_head(f"{base}/head", stream=True)
            try:
                return await response.aread()
            finally:
                response.close()

        assert asyncio.run(run()) == b""
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def test_async_stream_read_rejects_a_short_body(short_url):
    async def run():
        response = await httpclient.async_get(short_url, stream=True)
        try:
            return await response.aread()
        finally:
            response.close()

    with pytest.raises(httpclient.HttpConnectionError):
        asyncio.run(run())


def test_async_head_and_304_tolerate_a_declared_length():
    server = _NoBodyServer()
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    host, port = server.server_address[:2]
    base = f"http://{host}:{port}"
    try:

        async def run():
            r = await httpclient.async_head(f"{base}/head")
            r304 = await httpclient.async_get(f"{base}/not-modified")
            return r.content, r304.status_code, r304.content

        assert asyncio.run(run()) == (b"", 304, b"")
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def test_async_truncated_chunked_body_is_rejected():
    class Handler(socketserver.StreamRequestHandler):
        def handle(self):
            self.rfile.readline()
            while True:
                header = self.rfile.readline()
                if header in (b"\r\n", b"\n", b""):
                    break
            self.wfile.write(
                b"HTTP/1.1 200 OK\r\nTransfer-Encoding: chunked\r\n"
                b"Connection: close\r\n\r\n5\r\nhello\r\n"
            )
            self.wfile.flush()

    server = socketserver.ThreadingTCPServer(("127.0.0.1", 0), Handler)
    server.daemon_threads = True
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    host, port = server.server_address[:2]
    try:

        async def run():
            return (await httpclient.async_get(f"http://{host}:{port}/")).content

        with pytest.raises(httpclient.HttpConnectionError):
            asyncio.run(run())
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


# ---------------------------------------------------------------------------
# Async streaming bodyless responses, strict chunked framing, retries, and
# central Content-Length validation (review findings B-1/B-3/B-4/B-5)
# ---------------------------------------------------------------------------


class _KeepAliveRawServer(socketserver.ThreadingTCPServer):
    """Keep-alive HTTP/1.1 server with per-request scripted responses."""

    daemon_threads = True
    allow_reuse_address = True

    def __init__(self, responder):
        self.responder = responder
        self.connections = 0
        self.requests: list[tuple[str, str, dict[str, str]]] = []
        super().__init__(("127.0.0.1", 0), _KeepAliveRawHandler)


class _KeepAliveRawHandler(socketserver.StreamRequestHandler):
    def handle(self) -> None:
        server = self.server
        server.connections += 1
        while True:
            request_line = self.rfile.readline()
            if not request_line:
                return
            parts = request_line.decode("latin-1").split()
            if len(parts) < 2:
                return
            headers: dict[str, str] = {}
            while True:
                line = self.rfile.readline()
                if line in (b"\r\n", b"\n", b""):
                    break
                key, _, value = line.decode("latin-1").partition(":")
                headers[key.strip().lower()] = value.strip()
            server.requests.append((parts[0], parts[1], headers))
            response = server.responder(parts[0], parts[1], headers, server)
            if response is None:
                return
            data, close = response
            self.wfile.write(data)
            self.wfile.flush()
            if close:
                return


def _serve_keepalive(responder):
    server = _KeepAliveRawServer(responder)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, thread, f"http://127.0.0.1:{server.server_address[1]}"


def _stop_server(server, thread):
    server.shutdown()
    server.server_close()
    thread.join(timeout=5)


def test_async_streaming_bodyless_keepalive_returns_without_waiting_for_eof():
    """HEAD / 204 / 304 on a persistent connection must not read until EOF."""

    def responder(method, path, headers, server):
        if path == "/head":
            return (
                b"HTTP/1.1 200 OK\r\nContent-Length: 128\r\n\r\n",
                False,
            )
        if path == "/204":
            return (b"HTTP/1.1 204 No Content\r\nContent-Length: 128\r\n\r\n", False)
        if path == "/304":
            return (
                b"HTTP/1.1 304 Not Modified\r\nContent-Length: 128\r\n\r\n",
                False,
            )
        return (b"HTTP/1.1 404 Not Found\r\nContent-Length: 0\r\n\r\n", True)

    server, thread, base = _serve_keepalive(responder)
    try:

        async def run():
            async with httpclient.AsyncClient() as client:
                cases = [
                    ("HEAD", "/head", b""),
                    ("GET", "/204", b""),
                    ("GET", "/304", b""),
                ]
                for method, path, expected in cases:
                    response = await client.request(
                        method, f"{base}{path}", stream=True, timeout=1
                    )
                    try:
                        body = await asyncio.wait_for(response.aread(), 1.0)
                    finally:
                        await response.aclose()
                    assert body == expected

        asyncio.run(asyncio.wait_for(run(), 4.0))
    finally:
        _stop_server(server, thread)


def test_async_streaming_missing_final_blank_line_is_rejected():
    payload = (
        b"HTTP/1.1 200 OK\r\nTransfer-Encoding: chunked\r\n"
        b"Connection: close\r\n\r\n5\r\nhello\r\n0\r\n"
    )
    server, thread, base = _serve_keepalive(lambda *args: (payload, True))
    try:

        async def run():
            response = await httpclient.async_get(f"{base}/", stream=True, timeout=1)
            try:
                with pytest.raises(httpclient.HttpConnectionError):
                    await asyncio.wait_for(response.aread(), 1.0)
            finally:
                await response.aclose()

        asyncio.run(run())
    finally:
        _stop_server(server, thread)


def test_async_streaming_malformed_chunk_terminator_is_rejected():
    payload = (
        b"HTTP/1.1 200 OK\r\nTransfer-Encoding: chunked\r\n"
        b"Connection: close\r\n\r\n5\r\nhelloX\r\n0\r\n\r\n"
    )
    server, thread, base = _serve_keepalive(lambda *args: (payload, True))
    try:

        async def run():
            response = await httpclient.async_get(f"{base}/", stream=True, timeout=1)
            try:
                with pytest.raises(httpclient.HttpConnectionError):
                    await asyncio.wait_for(response.aread(), 1.0)
            finally:
                await response.aclose()

        asyncio.run(run())
    finally:
        _stop_server(server, thread)


def test_async_streaming_trailers_are_consumed_exactly():
    """Trailers and the final blank line must be consumed without desync."""

    async def run():
        reader = asyncio.StreamReader()
        raw = b"5\r\nhello\r\n0\r\nX-Trailer: value\r\n\r\nNEXT-RESPONSE"
        reader.feed_data(raw)
        reader.feed_eof()
        response = httpclient.StreamingResponse._from_async(
            status_code=200,
            headers=httpclient.CaseInsensitiveDict({"Transfer-Encoding": "chunked"}),
            url="http://test/",
            reader=reader,
            writer=None,
            is_chunked=True,
            content_length=None,
            timeout=1.0,
        )
        try:
            body = await response.aread()
        finally:
            await response.aclose()
        assert body == b"hello"
        assert await reader.read() == b"NEXT-RESPONSE"

    asyncio.run(asyncio.wait_for(run(), 2.0))


def test_async_streaming_trailers_allow_subsequent_response_on_same_reader():
    """Strict parsing must leave a persistent connection ready for response 2."""

    async def run():
        reader = asyncio.StreamReader()
        reader.feed_data(
            b"HTTP/1.1 200 OK\r\nTransfer-Encoding: chunked\r\n\r\n"
            b"5\r\nhello\r\n0\r\nX-Trailer: value\r\n\r\n"
            b"HTTP/1.1 200 OK\r\nContent-Length: 5\r\n\r\nworld"
        )
        (
            status1,
            headers1,
            cookies1,
            version1,
        ) = await httpclient._async_read_response_headers(reader, 1.0)
        first = httpclient.StreamingResponse._from_async(
            status_code=status1,
            headers=headers1,
            url="http://test/1",
            reader=reader,
            writer=None,
            is_chunked=True,
            content_length=None,
            timeout=1.0,
        )
        try:
            assert await asyncio.wait_for(first.aread(), 1.0) == b"hello"
        finally:
            await first.aclose()
        (
            status2,
            headers2,
            _cookies2,
            _version2,
        ) = await httpclient._async_read_response_headers(reader, 1.0)
        assert status2 == 200
        assert headers2["content-length"] == "5"
        second = httpclient.StreamingResponse._from_async(
            status_code=status2,
            headers=headers2,
            url="http://test/2",
            reader=reader,
            writer=None,
            is_chunked=False,
            content_length=5,
            timeout=1.0,
        )
        try:
            assert await asyncio.wait_for(second.aread(), 1.0) == b"world"
        finally:
            await second.aclose()

    asyncio.run(asyncio.wait_for(run(), 3.0))


def test_async_chunked_trailers_keep_pooled_connection_usable():
    """Trailer parsing must leave a real pooled connection byte-aligned."""

    def responder(method, path, headers, server):
        if path == "/first":
            return (
                b"HTTP/1.1 200 OK\r\nTransfer-Encoding: chunked\r\n"
                b"Content-Type: text/plain\r\n\r\n"
                b"5\r\nhello\r\n0\r\nX-Trailer: value\r\n\r\n",
                False,
            )
        if path == "/second":
            return (
                b"HTTP/1.1 200 OK\r\nContent-Length: 5\r\n"
                b"Content-Type: text/plain\r\n\r\nworld",
                False,
            )
        return (b"HTTP/1.1 404 Not Found\r\nContent-Length: 0\r\n\r\n", True)

    server, thread, base = _serve_keepalive(responder)
    try:

        async def run():
            async with httpclient.AsyncClient() as client:
                first = await asyncio.wait_for(
                    client.get(f"{base}/first", timeout=1), 2.0
                )
                assert first.content == b"hello"
                second = await asyncio.wait_for(
                    client.get(f"{base}/second", timeout=1), 2.0
                )
                assert second.content == b"world"

        asyncio.run(run())
        assert server.connections == 1
        assert [path for _method, path, _headers in server.requests] == [
            "/first",
            "/second",
        ]
    finally:
        _stop_server(server, thread)


def test_async_streaming_trailers_over_network_returns_body():
    payload = (
        b"HTTP/1.1 200 OK\r\nTransfer-Encoding: chunked\r\n"
        b"Connection: close\r\n\r\n"
        b"5\r\nhello\r\n0\r\nX-Trailer: value\r\n\r\n"
    )
    server, thread, base = _serve_keepalive(lambda *args: (payload, True))
    try:

        async def run():
            response = await httpclient.async_get(
                f"{base}/stream", stream=True, timeout=1
            )
            try:
                assert await asyncio.wait_for(response.aread(), 1.0) == b"hello"
            finally:
                await response.aclose()

        asyncio.run(run())
    finally:
        _stop_server(server, thread)


def test_async_head_follows_redirect_without_reading_redirect_body():
    def responder(method, path, headers, server):
        if path == "/start":
            return (
                b"HTTP/1.1 302 Found\r\nLocation: /final\r\n"
                b"Content-Length: 100\r\n\r\n",
                False,
            )
        if path == "/final":
            return (b"HTTP/1.1 200 OK\r\nContent-Length: 10\r\n\r\n", False)
        return (b"HTTP/1.1 404 Not Found\r\nContent-Length: 0\r\n\r\n", True)

    server, thread, base = _serve_keepalive(responder)
    try:

        async def run():
            response = await asyncio.wait_for(
                httpclient.async_head(f"{base}/start", timeout=1), 2.0
            )
            assert response.status_code == 200
            assert response.content == b""

        asyncio.run(run())
    finally:
        _stop_server(server, thread)


def test_async_head_digest_retry_ignores_bodyless_challenge_length():
    def responder(method, path, headers, server):
        if headers.get("authorization", "").startswith("Digest "):
            return (b"HTTP/1.1 200 OK\r\nContent-Length: 10\r\n\r\n", False)
        return (
            b"HTTP/1.1 401 Unauthorized\r\n"
            b'WWW-Authenticate: Digest realm="test", nonce="abc", qop="auth"\r\n'
            b"Content-Length: 100\r\n\r\n",
            False,
        )

    server, thread, base = _serve_keepalive(responder)
    try:

        async def run():
            response = await asyncio.wait_for(
                httpclient.async_head(
                    f"{base}/digest",
                    auth=httpclient.DigestAuth("user", "pass"),
                    timeout=1,
                ),
                2.0,
            )
            assert response.status_code == 200
            assert response.content == b""

        asyncio.run(run())
    finally:
        _stop_server(server, thread)


@pytest.mark.parametrize("bad_cl", ["abc", "-1", ""])
def test_invalid_content_length_rejected_buffered_and_streaming(bad_cl):
    payload = (
        b"HTTP/1.1 200 OK\r\n"
        + f"Content-Length: {bad_cl}\r\n".encode()
        + b"Connection: close\r\n\r\nhello"
    )
    server, thread, base = _serve_keepalive(lambda *args: (payload, True))
    try:

        async def run_buffered():
            await httpclient.async_get(f"{base}/")

        async def run_streaming():
            response = await httpclient.async_get(f"{base}/", stream=True)
            try:
                await response.aread()
            finally:
                await response.aclose()

        with pytest.raises(httpclient.HttpConnectionError):
            asyncio.run(run_buffered())
        with pytest.raises(httpclient.HttpConnectionError):
            asyncio.run(run_streaming())

        def run_sync_buffered():
            httpclient.get(f"{base}/")

        def run_sync_streaming():
            response = httpclient.get(f"{base}/", stream=True)
            try:
                response.read()
            finally:
                response.close()

        with pytest.raises(httpclient.HttpConnectionError):
            run_sync_buffered()
        with pytest.raises(httpclient.HttpConnectionError):
            run_sync_streaming()
    finally:
        _stop_server(server, thread)


@pytest.mark.parametrize("method,status", [("HEAD", 200), ("GET", 204), ("GET", 304)])
@pytest.mark.parametrize("bad_cl", ["abc", "-1"])
def test_bodyless_responses_ignore_invalid_content_length(method, status, bad_cl):
    reason = {200: "OK", 204: "No Content", 304: "Not Modified"}[status]
    payload = (
        f"HTTP/1.1 {status} {reason}\r\nContent-Length: {bad_cl}\r\n\r\n"
    ).encode()
    server, thread, base = _serve_keepalive(lambda *args: (payload, False))
    try:

        async def run():
            async with httpclient.AsyncClient() as client:
                buffered = await client.request(method, f"{base}/", timeout=1)
                assert buffered.content == b""
                streamed = await client.request(
                    method, f"{base}/", stream=True, timeout=1
                )
                try:
                    assert await asyncio.wait_for(streamed.aread(), 1.0) == b""
                finally:
                    await streamed.aclose()

        asyncio.run(asyncio.wait_for(run(), 4.0))
        with httpclient.Client() as client:
            buffered = client.request(method, f"{base}/", timeout=1)
            assert buffered.content == b""
            streamed = client.request(method, f"{base}/", stream=True, timeout=1)
            try:
                assert streamed.read() == b""
            finally:
                streamed.close()
    finally:
        _stop_server(server, thread)


def test_async_streaming_chunked_timeout_none_does_not_time_out():
    payload = (
        b"HTTP/1.1 200 OK\r\nTransfer-Encoding: chunked\r\n"
        b"Connection: close\r\n\r\n5\r\nhello\r\n0\r\n\r\n"
    )
    server, thread, base = _serve_keepalive(lambda *args: (payload, True))
    try:

        async def run():
            response = await httpclient.async_get(
                f"{base}/chunked", stream=True, timeout=None
            )
            try:
                return await asyncio.wait_for(response.aread(), 2.0)
            finally:
                await response.aclose()

        assert asyncio.run(run()) == b"hello"
    finally:
        _stop_server(server, thread)
