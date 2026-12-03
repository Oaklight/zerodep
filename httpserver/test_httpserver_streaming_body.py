"""Tests for opt-in streaming request bodies (zerodep#343)."""

from __future__ import annotations

import asyncio
import socket
import tracemalloc

import pytest
from test_httpserver_keepalive import _live

from httpserver import App, JSONResponse


def _exchange(
    raw: bytes,
    host: str,
    port: int,
    *,
    expect_bytes: int | None = None,
    timeout: float = 5,
) -> bytes:
    """Send *raw*, then read until the server closes or EOF/limit is hit."""
    sock = socket.create_connection((host, port), timeout=timeout)
    try:
        sock.sendall(raw)
        data = b""
        while True:
            chunk = sock.recv(65536)
            if not chunk:
                break
            data += chunk
            if expect_bytes is not None and len(data) >= expect_bytes:
                break
        return data
    finally:
        sock.close()


def _chunked_frame(body: bytes, chunk_size: int = 65536) -> bytes:
    out = []
    for i in range(0, len(body), chunk_size):
        piece = body[i : i + chunk_size]
        out.append(f"{len(piece):x}\r\n".encode("latin-1") + piece + b"\r\n")
    out.append(b"0\r\n\r\n")
    return b"".join(out)


def _build_app(**kwargs) -> App:
    app = App(**kwargs)

    @app.post("/stream-echo", stream_body=True)
    async def stream_echo(request):
        total = 0
        async for chunk in request.body_stream():
            total += len(chunk)
        return JSONResponse({"total": total, "buffered_len": len(request.body)})

    @app.post("/stream-ignore", stream_body=True)
    async def stream_ignore(request):
        return JSONResponse({"ok": True})

    @app.post("/buffered-echo")
    async def buffered_echo(request):
        return JSONResponse({"len": len(request.body)})

    return app


class TestStreamBodyReceivesFullBody:
    def test_content_length_route_receives_full_body(self):
        app = _build_app()
        payload = b"x" * (1 << 20)
        with _live(app):
            request = (
                f"POST /stream-echo HTTP/1.1\r\n"
                f"Host: x\r\n"
                f"Content-Length: {len(payload)}\r\n"
                f"Connection: close\r\n\r\n"
            ).encode("latin-1") + payload
            response = _exchange(request, app.host, app.port)
        assert b" 200 " in response.split(b"\r\n", 1)[0]
        assert f'"total": {len(payload)}'.encode() in response
        assert b'"buffered_len": 0' in response

    def test_chunked_route_receives_full_body(self):
        app = _build_app()
        payload = b"y" * (1 << 20)
        with _live(app):
            request = (
                b"POST /stream-echo HTTP/1.1\r\n"
                b"Host: x\r\n"
                b"Transfer-Encoding: chunked\r\n"
                b"Connection: close\r\n\r\n"
            ) + _chunked_frame(payload)
            response = _exchange(request, app.host, app.port)
        assert b" 200 " in response.split(b"\r\n", 1)[0]
        assert f'"total": {len(payload)}'.encode() in response


class TestStreamBodyOverLimit:
    def test_chunked_exceeds_max_body_size_returns_413(self):
        app = App(max_body_size=1024)
        hook_calls: list[tuple[str, int]] = []

        @app.after_request
        async def mark(request, response):
            hook_calls.append((request.path, response.status_code))
            return response

        @app.post("/stream-echo", stream_body=True)
        async def stream_echo(request):
            total = 0
            async for chunk in request.body_stream():
                total += len(chunk)
            return JSONResponse({"total": total})

        payload = b"z" * 4096
        with _live(app):
            request = (
                b"POST /stream-echo HTTP/1.1\r\n"
                b"Host: x\r\n"
                b"Transfer-Encoding: chunked\r\n"
                b"Connection: close\r\n\r\n"
            ) + _chunked_frame(payload, chunk_size=256)
            response = _exchange(request, app.host, app.port)
        assert b" 413 " in response.split(b"\r\n", 1)[0]
        assert hook_calls == [("/stream-echo", 413)]


class TestStreamBodyMemoryIsBounded:
    """Regression: the streaming iterator must not retain the bytes it has
    already handed over.  Before this fix ``_iter_exact_body`` appended every
    chunk to a list for ``IncompleteReadError.partial``, so a ``stream_body``
    route's peak memory still followed the upload's size -- defeating the
    reason the route streams (zerodep#343's acceptance clause: peak memory
    independent of body size)."""

    def _stream_upload(self, app: App, *, size: int, chunked: bool) -> bytes:
        """Send a 64 KiB-at-a-time upload; the client never holds the body."""
        sock = socket.create_connection((app.host, app.port), timeout=10)
        try:
            headers = ["POST /stream-echo HTTP/1.1", "Host: x", "Connection: close"]
            if chunked:
                headers.append("Transfer-Encoding: chunked")
            else:
                headers.append(f"Content-Length: {size}")
            sock.sendall(("\r\n".join(headers) + "\r\n\r\n").encode("latin-1"))
            block = b"x" * 65536
            sent = 0
            while sent < size:
                piece = block[: min(len(block), size - sent)]
                if chunked:
                    sock.sendall(
                        f"{len(piece):x}\r\n".encode("latin-1") + piece + b"\r\n"
                    )
                else:
                    sock.sendall(piece)
                sent += len(piece)
            if chunked:
                sock.sendall(b"0\r\n\r\n")
            data = b""
            while True:
                chunk = sock.recv(65536)
                if not chunk:
                    return data
                data += chunk
        finally:
            sock.close()

    @pytest.mark.parametrize("chunked", [False, True], ids=["length", "chunked"])
    def test_peak_memory_does_not_follow_the_body(self, chunked):
        size = 8 * 1024 * 1024
        app = _build_app(max_body_size=16 * 1024 * 1024)

        with _live(app):
            tracemalloc.start()
            try:
                response = self._stream_upload(app, size=size, chunked=chunked)
                peak = tracemalloc.get_traced_memory()[1]
            finally:
                tracemalloc.stop()

        assert b" 200 " in response.split(b"\r\n", 1)[0]
        assert f'"total": {size}'.encode() in response
        assert peak < size // 2, f"peak {peak} bytes for a {size} byte upload"


class TestStreamedBodyPartialNotRetained:
    def test_a_short_content_length_body_reports_no_partial(self):
        app = App()

        @app.post("/short", stream_body=True)
        async def short(request):
            try:
                async for _chunk in request.body_stream():
                    pass
            except asyncio.IncompleteReadError as exc:
                return JSONResponse(
                    {"partial": len(exc.partial), "expected": exc.expected}
                )
            return JSONResponse({"error": "no error"}, status_code=500)

        with _live(app):
            sock = socket.create_connection((app.host, app.port), timeout=5)
            try:
                sock.sendall(
                    b"POST /short HTTP/1.1\r\nHost: x\r\n"
                    b"Content-Length: 100\r\nConnection: close\r\n\r\nhi"
                )
                sock.shutdown(socket.SHUT_WR)
                data = b""
                while True:
                    chunk = sock.recv(4096)
                    if not chunk:
                        break
                    data += chunk
            finally:
                sock.close()

        assert b" 200 " in data.split(b"\r\n", 1)[0]
        assert b'"partial": 0' in data
        assert b'"expected": 100' in data

    def test_the_buffered_path_still_reports_what_arrived(self):
        """The buffered reader joins every chunk anyway; its rejection record
        must keep the exact byte count."""
        app = App()
        seen: list[tuple[int, int]] = []

        @app.on_request_rejected
        async def record(rejection):
            seen.append((rejection.status_code, rejection.bytes_received))

        @app.post("/plain")
        async def plain(request):
            return JSONResponse({"ok": True})

        with _live(app):
            sock = socket.create_connection((app.host, app.port), timeout=5)
            try:
                sock.sendall(
                    b"POST /plain HTTP/1.1\r\nHost: x\r\n"
                    b"Content-Length: 100\r\nConnection: close\r\n\r\nhi"
                )
                sock.shutdown(socket.SHUT_WR)
                while sock.recv(4096):
                    pass
            finally:
                sock.close()

        assert seen == [(400, 2)]


class TestStreamedBodyOverLimitKeeps413:
    def test_a_declared_body_over_max_body_size_is_413_with_no_partial(self):
        app = App(max_body_size=1024)
        seen: list[tuple[int, int]] = []

        @app.on_request_rejected
        async def record(rejection):
            seen.append((rejection.status_code, rejection.bytes_received))

        @app.post("/stream", stream_body=True)
        async def stream(request):
            return JSONResponse({"ok": True})

        with _live(app):
            response = _exchange(
                b"POST /stream HTTP/1.1\r\nHost: x\r\n"
                b"Content-Length: 5000\r\nConnection: close\r\n\r\n",
                app.host,
                app.port,
            )

        assert b" 413 " in response.split(b"\r\n", 1)[0]
        assert seen == [(413, 0)]


class TestStreamBodyUndrained:
    def test_handler_does_not_drain_closes_connection(self):
        app = _build_app()
        payload = b"w" * (1 << 16)
        with _live(app):
            request = (
                f"POST /stream-ignore HTTP/1.1\r\n"
                f"Host: x\r\n"
                f"Content-Length: {len(payload)}\r\n\r\n"
            ).encode("latin-1") + payload
            response = _exchange(request, app.host, app.port)
            assert b" 200 " in response.split(b"\r\n", 1)[0]
            assert b"connection: close" in response.lower()

            # The server must still be alive and serving other connections
            # after draining/closing the first one.
            follow_up = _exchange(
                b"POST /buffered-echo HTTP/1.1\r\n"
                b"Host: x\r\n"
                b"Content-Length: 0\r\n"
                b"Connection: close\r\n\r\n",
                app.host,
                app.port,
            )
        assert b" 200 " in follow_up.split(b"\r\n", 1)[0]
        assert b'"len": 0' in follow_up


class TestBodyStreamMisuse:
    def test_non_streaming_route_body_stream_raises_runtime_error(self):
        app = App()
        errors: list[str] = []

        @app.post("/plain")
        async def plain(request):
            try:
                async for _chunk in request.body_stream():
                    pass
            except RuntimeError as exc:
                errors.append(str(exc))
                return JSONResponse({"error": "caught"}, status_code=500)
            return JSONResponse({"error": "not raised"})

        with _live(app):
            response = _exchange(
                b"POST /plain HTTP/1.1\r\n"
                b"Host: x\r\n"
                b"Content-Length: 0\r\n"
                b"Connection: close\r\n\r\n",
                app.host,
                app.port,
            )
        assert b" 500 " in response.split(b"\r\n", 1)[0]
        assert errors and "stream_body=True" in errors[0]


class TestStreamBodyStallAnswers408:
    """Regression for PR #346 review: a client that stalls mid-stream must
    get the same 408 a stalled buffered body already gets, not an
    unbounded hang (Content-Length) or a generic 500 (chunked)."""

    def test_stalled_content_length_body_answers_408(self):
        app = _build_app(read_timeout=0.3)
        with _live(app):
            response = _exchange(
                b"POST /stream-echo HTTP/1.1\r\n"
                b"Host: x\r\nContent-Length: 100\r\n\r\nhi",
                app.host,
                app.port,
            )
        assert b" 408 " in response.split(b"\r\n", 1)[0]

    def test_stalled_chunked_body_answers_408_not_500(self):
        app = _build_app(read_timeout=0.3)
        with _live(app):
            response = _exchange(
                b"POST /stream-echo HTTP/1.1\r\n"
                b"Host: x\r\nTransfer-Encoding: chunked\r\n\r\n5\r\nhello\r\n",
                app.host,
                app.port,
            )
        status_line = response.split(b"\r\n", 1)[0]
        assert b" 408 " in status_line
        assert b" 500 " not in status_line


class TestBufferedBodyWholeRequestTimeoutBudget:
    """Regression for PR #346 review (round 2): the per-read timeout added
    to _iter_exact_body must not replace the buffered path's whole-body
    budget -- a slow trickle, each read under the budget, must still time
    out if the total exceeds it, exactly as before this feature existed."""

    def test_trickled_buffered_body_still_times_out(self):
        app = _build_app(read_timeout=0.5)

        with _live(app):
            sock = socket.create_connection((app.host, app.port), timeout=10)
            try:
                sock.sendall(
                    b"POST /buffered-echo HTTP/1.1\r\n"
                    b"Host: x\r\nContent-Length: 4\r\n\r\n"
                )
                # Each byte arrives well inside the 0.5s per-read budget,
                # but the four of them take 1.2s in total -- the server
                # closes mid-trickle, so later sends may hit a broken pipe.
                import time

                try:
                    for byte in b"abcd":
                        sock.sendall(bytes([byte]))
                        time.sleep(0.3)
                except OSError:
                    pass
                data = sock.recv(4096)
            finally:
                sock.close()
        assert b" 408 " in data.split(b"\r\n", 1)[0]


class TestStreamBodyTimeoutOnlyWhileUnexhausted:
    """Regression for PR #346 review (round 2): once request.body_stream()
    is fully drained, a later TimeoutError is the handler's own concern,
    not a client-stall signal, and must not be mapped to 408."""

    def test_handlers_own_timeout_after_full_drain_stays_500(self):
        import asyncio

        app = App(read_timeout=5)

        @app.post("/slow-after-drain", stream_body=True)
        async def slow_after_drain(request):
            async for _chunk in request.body_stream():
                pass
            await asyncio.wait_for(asyncio.sleep(1), timeout=0.1)
            return JSONResponse({"ok": True})

        with _live(app):
            response = _exchange(
                b"POST /slow-after-drain HTTP/1.1\r\n"
                b"Host: x\r\nContent-Length: 5\r\n\r\nhello",
                app.host,
                app.port,
            )
        assert b" 500 " in response.split(b"\r\n", 1)[0]
