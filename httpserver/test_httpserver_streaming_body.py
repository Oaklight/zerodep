"""Tests for opt-in streaming request bodies (zerodep#343)."""

from __future__ import annotations

import socket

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
