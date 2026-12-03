"""Tests for streaming request-body uploads (zerodep#343)."""

from __future__ import annotations

import os
import sys
import tempfile

import pytest

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "httpserver"))

from test_httpserver_keepalive import _live  # noqa: E402

from httpclient import HttpBodyNotReplayableError, async_post, post  # noqa: E402
from httpserver import App, JSONResponse, Response  # noqa: E402


def _build_upload_app(**kwargs) -> App:
    app = App(**kwargs)

    @app.post("/upload", stream_body=True)
    async def upload(request):
        total = 0
        async for chunk in request.body_stream():
            total += len(chunk)
        return JSONResponse(
            {
                "total": total,
                "content_length": request.headers.get("content-length"),
                "transfer_encoding": request.headers.get("transfer-encoding"),
            }
        )

    @app.post("/first")
    async def first(request):
        return Response(status_code=307, headers={"Location": "/upload"})

    return app


@pytest.fixture
def upload_app():
    app = _build_upload_app(max_body_size=50_000_000)
    with _live(app):
        yield app


class TestSyncUpload:
    def test_known_length_file_uses_content_length(self, upload_app):
        url = f"http://{upload_app.host}:{upload_app.port}/upload"
        payload = b"x" * 500_000
        with tempfile.NamedTemporaryFile() as f:
            f.write(payload)
            f.flush()
            f.seek(0)
            resp = post(url, data=f)
        body = resp.json()
        assert body["total"] == len(payload)
        assert body["content_length"] == str(len(payload))
        assert body["transfer_encoding"] is None

    def test_unknown_length_generator_uses_chunked(self, upload_app):
        url = f"http://{upload_app.host}:{upload_app.port}/upload"
        chunks = [b"y" * 100_000 for _ in range(5)]

        def gen():
            yield from chunks

        resp = post(url, data=gen())
        body = resp.json()
        assert body["total"] == sum(len(c) for c in chunks)
        assert body["content_length"] is None
        assert body["transfer_encoding"] == "chunked"


class TestAsyncUpload:
    @pytest.mark.asyncio
    async def test_known_length_file(self, upload_app):
        url = f"http://{upload_app.host}:{upload_app.port}/upload"
        payload = b"z" * 500_000
        with tempfile.NamedTemporaryFile() as f:
            f.write(payload)
            f.flush()
            f.seek(0)
            resp = await async_post(url, data=f)
        body = resp.json()
        assert body["total"] == len(payload)
        assert body["content_length"] == str(len(payload))

    @pytest.mark.asyncio
    async def test_unknown_length_async_generator(self, upload_app):
        url = f"http://{upload_app.host}:{upload_app.port}/upload"
        chunks = [b"w" * 100_000 for _ in range(5)]

        async def agen():
            for c in chunks:
                yield c

        resp = await async_post(url, data=agen())
        body = resp.json()
        assert body["total"] == sum(len(c) for c in chunks)
        assert body["transfer_encoding"] == "chunked"


class TestRedirectReplay:
    def test_seekable_file_body_is_resent_in_full(self, upload_app):
        url = f"http://{upload_app.host}:{upload_app.port}/first"
        payload = b"a" * 300_000
        with tempfile.NamedTemporaryFile() as f:
            f.write(payload)
            f.flush()
            f.seek(0)
            resp = post(url, data=f)
        assert resp.status_code == 200
        assert resp.json()["total"] == len(payload)

    def test_nonseekable_generator_raises_instead_of_resending_empty(self, upload_app):
        url = f"http://{upload_app.host}:{upload_app.port}/first"

        def gen():
            yield b"b" * 1000

        with pytest.raises(HttpBodyNotReplayableError):
            post(url, data=gen())
