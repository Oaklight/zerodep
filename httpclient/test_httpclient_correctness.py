"""Correctness tests: zerodep HTTP client vs httpx."""

import asyncio
import io
import itertools
import json
import os
import sys
import time
import unittest.mock
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote, urlparse

import pytest

sys.path.insert(0, os.path.dirname(__file__))

from httpclient import (
    AsyncClient,
    BasicAuth,
    CaseInsensitiveDict,
    Client,
    DigestAuth,
    HttpConnectionError,
    HTTPError,
    Socks5Error,
    StreamingResponse,
    async_delete,
    async_get,
    async_patch,
    async_post,
    async_put,
    delete,
    get,
    patch,
    post,
    put,
)

httpx = pytest.importorskip("httpx", reason="httpx not installed")


# ── Sync vs httpx: GET ──


class TestSyncGet:
    def test_simple_get(self, httpbin_url):
        ours = get(f"{httpbin_url}/get")
        theirs = httpx.get(f"{httpbin_url}/get")
        assert ours.status_code == theirs.status_code

    def test_get_with_params(self, httpbin_url):
        params = {"key": "value", "num": "42"}
        ours = get(f"{httpbin_url}/get", params=params)
        theirs = httpx.get(f"{httpbin_url}/get", params=params)
        assert ours.json()["args"] == theirs.json()["args"]  # type: ignore

    def test_get_with_headers(self, httpbin_url):
        hdrs = {"X-Custom": "test123"}
        ours = get(f"{httpbin_url}/get", headers=hdrs)
        theirs = httpx.get(f"{httpbin_url}/get", headers=hdrs)
        assert ours.json()["headers"]["X-Custom"] == "test123"  # type: ignore
        assert theirs.json()["headers"]["X-Custom"] == "test123"

    def test_get_json_response(self, httpbin_url):
        ours = get(f"{httpbin_url}/json")
        theirs = httpx.get(f"{httpbin_url}/json")
        assert ours.json() == theirs.json()  # type: ignore

    def test_response_text(self, httpbin_url):
        ours = get(f"{httpbin_url}/html")
        assert "<html>" in ours.text.lower() or "<h1>" in ours.text.lower()  # type: ignore


# ── Sync vs httpx: POST/PUT/PATCH/DELETE ──


class TestSyncMutations:
    def test_post_json(self, httpbin_url):
        payload = {"name": "zerodep", "version": 1}
        ours = post(f"{httpbin_url}/post", json=payload)
        theirs = httpx.post(f"{httpbin_url}/post", json=payload)
        assert ours.json()["json"] == payload  # type: ignore
        assert theirs.json()["json"] == payload

    def test_post_data(self, httpbin_url):
        ours = post(f"{httpbin_url}/post", data="field=value")
        assert ours.status_code == 200
        assert ours.json()["form"]["field"] == "value"  # type: ignore

    def test_put_json(self, httpbin_url):
        payload = {"updated": True}
        ours = put(f"{httpbin_url}/put", json=payload)
        theirs = httpx.put(f"{httpbin_url}/put", json=payload)
        assert ours.json()["json"] == payload  # type: ignore
        assert theirs.json()["json"] == payload

    def test_patch_json(self, httpbin_url):
        payload = {"patched": True}
        ours = patch(f"{httpbin_url}/patch", json=payload)
        theirs = httpx.patch(f"{httpbin_url}/patch", json=payload)
        assert ours.json()["json"] == payload  # type: ignore
        assert theirs.json()["json"] == payload

    def test_delete(self, httpbin_url):
        ours = delete(f"{httpbin_url}/delete")
        theirs = httpx.delete(f"{httpbin_url}/delete")
        assert ours.status_code == theirs.status_code


# ── Sync: redirects ──


class TestSyncRedirects:
    def test_redirect_followed(self, httpbin_url):
        ours = get(f"{httpbin_url}/redirect/3")
        assert ours.status_code == 200

    def test_absolute_redirect(self, httpbin_url):
        ours = get(f"{httpbin_url}/absolute-redirect/1")
        assert ours.status_code == 200

    def test_same_origin_redirect_keeps_credentials(self, httpbin_url):
        headers = {
            "Authorization": "Bearer SECRET",
            "Proxy-Authorization": "Basic Zm9vOmJhcg==",
            "Cookie": "session=abc",
            "X-Custom": "keep",
        }
        echoed = get(f"{httpbin_url}/redirect/1", headers=headers).json()["headers"]
        assert echoed["Authorization"] == "Bearer SECRET"
        assert echoed["Proxy-Authorization"] == "Basic Zm9vOmJhcg=="
        assert echoed["Cookie"] == "session=abc"
        assert echoed["X-Custom"] == "keep"

    def test_cross_origin_redirect_strips_credentials(
        self, httpbin_url, httpbin_url_alt
    ):
        target = f"{httpbin_url_alt}/get"
        headers = {
            "Authorization": "Bearer SECRET",
            "Proxy-Authorization": "Basic Zm9vOmJhcg==",
            "Cookie": "session=abc",
            "X-Custom": "keep",
        }
        r = get(f"{httpbin_url}/redirect-to", params={"url": target}, headers=headers)
        echoed = r.json()["headers"]
        assert "Authorization" not in echoed
        assert "Proxy-Authorization" not in echoed
        assert "Cookie" not in echoed
        assert echoed["X-Custom"] == "keep"
        assert r.url == target

    def test_cross_origin_redirect_strips_basic_auth(
        self, httpbin_url, httpbin_url_alt
    ):
        target = f"{httpbin_url_alt}/get"
        r = get(
            f"{httpbin_url}/redirect-to", params={"url": target}, auth=("user", "pass")
        )
        assert "Authorization" not in r.json()["headers"]

    def test_cross_origin_redirect_strips_cookie_jar(
        self, httpbin_url, httpbin_url_alt
    ):
        target = f"{httpbin_url_alt}/get"
        r = get(
            f"{httpbin_url}/redirect-to",
            params={"url": target},
            cookies={"session": "abc"},
        )
        assert "Cookie" not in r.json()["headers"]

    def test_redirect_chain_does_not_restore_credentials(
        self, httpbin_url, httpbin_url_alt
    ):
        back = f"{httpbin_url}/get"
        middle = f"{httpbin_url_alt}/redirect-to?url={quote(back, safe='')}"
        r = get(
            f"{httpbin_url}/redirect-to",
            params={"url": middle},
            headers={"Authorization": "Bearer SECRET"},
        )
        assert "Authorization" not in r.json()["headers"]

    def test_cross_origin_redirect_disables_digest_auth(
        self, httpbin_url, httpbin_url_alt
    ):
        target = f"{httpbin_url_alt}/digest-auth/auth/user/pass"
        r = get(
            f"{httpbin_url}/redirect-to",
            params={"url": target},
            auth=DigestAuth("user", "pass"),
        )
        # A retry would authenticate against the new origin and return 200.
        assert r.status_code == 401

    def test_same_origin_redirect_keeps_digest_auth(self, httpbin_url):
        target = f"{httpbin_url}/digest-auth/auth/user/pass"
        r = get(
            f"{httpbin_url}/redirect-to",
            params={"url": target},
            auth=DigestAuth("user", "pass"),
        )
        assert r.status_code == 200

    def test_digest_auth_stays_disabled_after_returning_to_origin(
        self, httpbin_url, httpbin_url_alt
    ):
        back = f"{httpbin_url}/digest-auth/auth/user/pass"
        middle = f"{httpbin_url_alt}/redirect-to?url={quote(back, safe='')}"
        r = get(
            f"{httpbin_url}/redirect-to",
            params={"url": middle},
            auth=DigestAuth("user", "pass"),
        )
        assert r.status_code == 401


# ── Sync: status codes ──


class TestSyncStatusCodes:
    @pytest.mark.parametrize("code", [200, 201, 204, 400, 401, 403, 404, 500])
    def test_status_code(self, httpbin_url, code: int):
        ours = get(f"{httpbin_url}/status/{code}")
        assert ours.status_code == code

    def test_raise_for_status(self, httpbin_url):
        r = get(f"{httpbin_url}/status/404")
        with pytest.raises(HTTPError):
            r.raise_for_status()

    def test_ok_property(self, httpbin_url):
        r200 = get(f"{httpbin_url}/status/200")
        r404 = get(f"{httpbin_url}/status/404")
        assert r200.ok is True
        assert r404.ok is False


# ── Sync: Client session ──


class TestSyncClient:
    def test_client_get(self, httpbin_url):
        with Client() as c:
            r = c.get(f"{httpbin_url}/get")
            assert r.status_code == 200

    def test_client_base_headers(self, httpbin_url):
        with Client(headers={"X-Session": "abc"}) as c:
            r = c.get(f"{httpbin_url}/get")
            assert r.json()["headers"]["X-Session"] == "abc"  # type: ignore

    def test_client_post_json(self, httpbin_url):
        with Client() as c:
            r = c.post(f"{httpbin_url}/post", json={"client": True})
            assert r.json()["json"] == {"client": True}  # type: ignore


# ── Async vs httpx ──


class TestAsyncGet:
    @pytest.mark.asyncio
    async def test_simple_get(self, httpbin_url):
        ours = await async_get(f"{httpbin_url}/get")
        async with httpx.AsyncClient() as client:
            theirs = await client.get(f"{httpbin_url}/get")
        assert ours.status_code == theirs.status_code

    @pytest.mark.asyncio
    async def test_get_with_params(self, httpbin_url):
        params = {"async_key": "async_val"}
        ours = await async_get(f"{httpbin_url}/get", params=params)
        assert ours.json()["args"]["async_key"] == "async_val"  # type: ignore

    @pytest.mark.asyncio
    async def test_get_json(self, httpbin_url):
        ours = await async_get(f"{httpbin_url}/json")
        async with httpx.AsyncClient() as client:
            theirs = await client.get(f"{httpbin_url}/json")
        assert ours.json() == theirs.json()  # type: ignore


class TestAsyncMutations:
    @pytest.mark.asyncio
    async def test_post_json(self, httpbin_url):
        payload = {"async": True}
        ours = await async_post(f"{httpbin_url}/post", json=payload)
        assert ours.json()["json"] == payload  # type: ignore

    @pytest.mark.asyncio
    async def test_put_json(self, httpbin_url):
        payload = {"async_put": True}
        ours = await async_put(f"{httpbin_url}/put", json=payload)
        assert ours.json()["json"] == payload  # type: ignore

    @pytest.mark.asyncio
    async def test_patch_json(self, httpbin_url):
        payload = {"async_patch": True}
        ours = await async_patch(f"{httpbin_url}/patch", json=payload)
        assert ours.json()["json"] == payload  # type: ignore

    @pytest.mark.asyncio
    async def test_delete(self, httpbin_url):
        ours = await async_delete(f"{httpbin_url}/delete")
        assert ours.status_code == 200


class TestAsyncRedirects:
    @pytest.mark.asyncio
    async def test_redirect_followed(self, httpbin_url):
        ours = await async_get(f"{httpbin_url}/redirect/2")
        assert ours.status_code == 200

    @pytest.mark.asyncio
    async def test_same_origin_redirect_keeps_credentials(self, httpbin_url):
        headers = {
            "Authorization": "Bearer SECRET",
            "Proxy-Authorization": "Basic Zm9vOmJhcg==",
            "Cookie": "session=abc",
            "X-Custom": "keep",
        }
        r = await async_get(f"{httpbin_url}/redirect/1", headers=headers)
        echoed = r.json()["headers"]
        assert echoed["Authorization"] == "Bearer SECRET"
        assert echoed["Proxy-Authorization"] == "Basic Zm9vOmJhcg=="
        assert echoed["Cookie"] == "session=abc"
        assert echoed["X-Custom"] == "keep"

    @pytest.mark.asyncio
    async def test_cross_origin_redirect_strips_credentials(
        self, httpbin_url, httpbin_url_alt
    ):
        target = f"{httpbin_url_alt}/get"
        headers = {
            "Authorization": "Bearer SECRET",
            "Proxy-Authorization": "Basic Zm9vOmJhcg==",
            "Cookie": "session=abc",
            "X-Custom": "keep",
        }
        r = await async_get(
            f"{httpbin_url}/redirect-to", params={"url": target}, headers=headers
        )
        echoed = r.json()["headers"]
        assert "Authorization" not in echoed
        assert "Proxy-Authorization" not in echoed
        assert "Cookie" not in echoed
        assert echoed["X-Custom"] == "keep"
        assert r.url == target

    @pytest.mark.asyncio
    async def test_redirect_chain_does_not_restore_credentials(
        self, httpbin_url, httpbin_url_alt
    ):
        back = f"{httpbin_url}/get"
        middle = f"{httpbin_url_alt}/redirect-to?url={quote(back, safe='')}"
        r = await async_get(
            f"{httpbin_url}/redirect-to",
            params={"url": middle},
            headers={"Authorization": "Bearer SECRET"},
        )
        assert "Authorization" not in r.json()["headers"]

    @pytest.mark.asyncio
    async def test_cross_origin_redirect_disables_digest_auth(
        self, httpbin_url, httpbin_url_alt
    ):
        target = f"{httpbin_url_alt}/digest-auth/auth/user/pass"
        r = await async_get(
            f"{httpbin_url}/redirect-to",
            params={"url": target},
            auth=DigestAuth("user", "pass"),
        )
        # A retry would authenticate against the new origin and return 200.
        assert r.status_code == 401

    @pytest.mark.asyncio
    async def test_same_origin_redirect_keeps_digest_auth(self, httpbin_url):
        target = f"{httpbin_url}/digest-auth/auth/user/pass"
        r = await async_get(
            f"{httpbin_url}/redirect-to",
            params={"url": target},
            auth=DigestAuth("user", "pass"),
        )
        assert r.status_code == 200

    @pytest.mark.asyncio
    async def test_digest_auth_stays_disabled_after_returning_to_origin(
        self, httpbin_url, httpbin_url_alt
    ):
        back = f"{httpbin_url}/digest-auth/auth/user/pass"
        middle = f"{httpbin_url_alt}/redirect-to?url={quote(back, safe='')}"
        r = await async_get(
            f"{httpbin_url}/redirect-to",
            params={"url": middle},
            auth=DigestAuth("user", "pass"),
        )
        assert r.status_code == 401


class TestAsyncClient:
    @pytest.mark.asyncio
    async def test_client_get(self, httpbin_url):
        async with AsyncClient() as c:
            r = await c.get(f"{httpbin_url}/get")
            assert r.status_code == 200

    @pytest.mark.asyncio
    async def test_client_host_header_includes_non_default_port(self, httpbin_url):
        """The async Host matches http.client: host:port when not default."""
        parsed = urlparse(httpbin_url)
        expected = f"{parsed.hostname}:{parsed.port}"
        async with AsyncClient() as c:
            r = await c.get(f"{httpbin_url}/get")
        assert r.json()["headers"]["Host"] == expected  # type: ignore
        assert get(f"{httpbin_url}/get").json()["headers"]["Host"] == expected

    @pytest.mark.asyncio
    async def test_client_base_headers(self, httpbin_url):
        async with AsyncClient(headers={"X-Async": "yes"}) as c:
            r = await c.get(f"{httpbin_url}/get")
            assert r.json()["headers"]["X-Async"] == "yes"  # type: ignore


# ── Sync: file upload ──


class TestSyncFileUpload:
    def test_upload_bytes(self, httpbin_url):
        r = post(f"{httpbin_url}/post", files={"file": b"hello world"})
        assert r.status_code == 200
        assert "file" in r.json()["files"]  # type: ignore

    def test_upload_tuple_with_filename(self, httpbin_url):
        r = post(f"{httpbin_url}/post", files={"file": ("test.txt", b"file content")})
        assert r.status_code == 200
        assert r.json()["files"]["file"] == "file content"  # type: ignore

    def test_upload_tuple_with_content_type(self, httpbin_url):
        r = post(
            f"{httpbin_url}/post",
            files={"file": ("data.json", b'{"key": "value"}', "application/json")},
        )
        assert r.status_code == 200
        assert "file" in r.json()["files"]  # type: ignore

    def test_upload_with_data(self, httpbin_url):
        r = post(
            f"{httpbin_url}/post",
            data={"field": "value"},
            files={"file": ("test.txt", b"content")},
        )
        assert r.status_code == 200
        body = r.json()  # type: ignore
        assert body["form"]["field"] == "value"
        assert "file" in body["files"]

    def test_upload_file_object(self, httpbin_url):

        buf = io.BytesIO(b"file object content")
        buf.name = "buffer.txt"
        r = post(f"{httpbin_url}/post", files={"file": buf})
        assert r.status_code == 200
        assert r.json()["files"]["file"] == "file object content"  # type: ignore

    def test_upload_multiple_files(self, httpbin_url):
        r = post(
            f"{httpbin_url}/post",
            files=[
                ("file1", ("a.txt", b"aaa")),
                ("file2", ("b.txt", b"bbb")),
            ],
        )
        assert r.status_code == 200
        files = r.json()["files"]  # type: ignore
        assert files["file1"] == "aaa"
        assert files["file2"] == "bbb"


# ── Async: file upload ──


class TestAsyncFileUpload:
    @pytest.mark.asyncio
    async def test_upload_bytes(self, httpbin_url):
        r = await async_post(f"{httpbin_url}/post", files={"file": b"async hello"})
        assert r.status_code == 200
        assert "file" in r.json()["files"]  # type: ignore

    @pytest.mark.asyncio
    async def test_upload_with_data(self, httpbin_url):
        r = await async_post(
            f"{httpbin_url}/post",
            data={"field": "async_value"},
            files={"file": ("test.txt", b"async content")},
        )
        assert r.status_code == 200
        body = r.json()  # type: ignore
        assert body["form"]["field"] == "async_value"
        assert "file" in body["files"]

    @pytest.mark.asyncio
    async def test_upload_tuple_with_content_type(self, httpbin_url):
        r = await async_post(
            f"{httpbin_url}/post",
            files={"file": ("data.txt", b"typed content", "text/plain")},
        )
        assert r.status_code == 200
        assert r.json()["files"]["file"] == "typed content"  # type: ignore


# ── Sync: streaming ──


class TestSyncStreaming:
    def test_stream_iter_bytes(self, httpbin_url):
        with get(f"{httpbin_url}/get", stream=True) as r:
            assert isinstance(r, StreamingResponse)
            assert r.status_code == 200
            assert r.ok
            chunks = list(r.iter_bytes())
            assert len(chunks) > 0
            body = b"".join(chunks)
            assert b"headers" in body

    def test_stream_iter_lines(self, httpbin_url):
        with get(f"{httpbin_url}/get", stream=True) as r:
            lines = list(r.iter_lines())  # type: ignore
            assert len(lines) > 0
            # /get returns JSON, should have lines
            text = "\n".join(lines)
            assert "headers" in text

    def test_stream_read(self, httpbin_url):
        with get(f"{httpbin_url}/get", stream=True) as r:
            body = r.read()  # type: ignore
            assert isinstance(body, bytes)
            assert b"headers" in body

    def test_stream_headers_accessible(self, httpbin_url):
        with get(f"{httpbin_url}/get", stream=True) as r:
            assert "content-type" in r.headers
            assert r.url.endswith("/get")

    def test_stream_raise_for_status(self, httpbin_url):
        with get(f"{httpbin_url}/status/404", stream=True) as r:
            assert r.status_code == 404
            assert not r.ok
            with pytest.raises(HTTPError):
                r.raise_for_status()

    def test_stream_redirect(self, httpbin_url):
        with get(f"{httpbin_url}/redirect/2", stream=True) as r:
            assert r.status_code == 200
            body = r.read()  # type: ignore
            assert len(body) > 0

    def test_stream_client_session(self, httpbin_url):
        with Client() as client:
            with client.get(f"{httpbin_url}/get", stream=True) as r:
                assert r.status_code == 200
                body = r.read()  # type: ignore
                assert b"headers" in body


# ── Async: streaming ──


class TestAsyncStreaming:
    @pytest.mark.asyncio
    async def test_stream_aiter_bytes(self, httpbin_url):
        r = await async_get(f"{httpbin_url}/get", stream=True)
        async with r:
            assert isinstance(r, StreamingResponse)
            assert r.status_code == 200
            chunks = []
            async for chunk in r.aiter_bytes():
                chunks.append(chunk)
            assert len(chunks) > 0
            body = b"".join(chunks)
            assert b"headers" in body

    @pytest.mark.asyncio
    async def test_stream_aiter_lines(self, httpbin_url):
        r = await async_get(f"{httpbin_url}/get", stream=True)
        async with r:
            lines = []
            async for line in r.aiter_lines():  # type: ignore
                lines.append(line)
            assert len(lines) > 0
            text = "\n".join(lines)
            assert "headers" in text

    @pytest.mark.asyncio
    async def test_stream_aread(self, httpbin_url):
        r = await async_get(f"{httpbin_url}/get", stream=True)
        async with r:
            body = await r.aread()  # type: ignore
            assert isinstance(body, bytes)
            assert b"headers" in body

    @pytest.mark.asyncio
    async def test_stream_redirect(self, httpbin_url):
        r = await async_get(f"{httpbin_url}/redirect/2", stream=True)
        async with r:
            assert r.status_code == 200
            body = await r.aread()  # type: ignore
            assert len(body) > 0

    @pytest.mark.asyncio
    async def test_stream_client_session(self, httpbin_url):
        async with AsyncClient() as client:
            r = await client.get(f"{httpbin_url}/get", stream=True)
            async with r:
                assert r.status_code == 200
                body = await r.aread()  # type: ignore
                assert b"headers" in body


# ── Response object ──


class TestResponse:
    def test_repr(self, httpbin_url):
        r = get(f"{httpbin_url}/get")
        assert "200" in repr(r)

    def test_content_is_bytes(self, httpbin_url):
        r = get(f"{httpbin_url}/get")
        assert isinstance(r.content, bytes)  # type: ignore

    def test_text_is_str(self, httpbin_url):
        r = get(f"{httpbin_url}/get")
        assert isinstance(r.text, str)  # type: ignore


# ── Sync: decompression ──


class TestSyncDecompression:
    def test_gzip(self, httpbin_url):
        r = get(f"{httpbin_url}/gzip")
        assert r.status_code == 200
        assert r.json()["gzipped"] is True  # type: ignore

    def test_deflate(self, httpbin_url):
        r = get(f"{httpbin_url}/deflate")
        assert r.status_code == 200
        assert r.json()["deflated"] is True  # type: ignore

    def test_gzip_vs_httpx(self, httpbin_url):
        ours = get(f"{httpbin_url}/gzip")
        theirs = httpx.get(f"{httpbin_url}/gzip")
        assert ours.json() == theirs.json()  # type: ignore

    def test_identity_no_decompression(self, httpbin_url):
        """User can opt out by setting Accept-Encoding: identity."""
        r = get(f"{httpbin_url}/get", headers={"Accept-Encoding": "identity"})
        assert r.status_code == 200
        # Server should not compress when identity is requested

    def test_gzip_streaming(self, httpbin_url):
        with get(f"{httpbin_url}/gzip-stream", stream=True) as r:
            assert r.status_code == 200
            body = r.read()
        import json as _json

        data = _json.loads(body)
        assert data["gzipped"] is True


# ── Async: decompression ──


class TestAsyncDecompression:
    @pytest.mark.asyncio
    async def test_gzip(self, httpbin_url):
        r = await async_get(f"{httpbin_url}/gzip")
        assert r.status_code == 200
        assert r.json()["gzipped"] is True  # type: ignore

    @pytest.mark.asyncio
    async def test_deflate(self, httpbin_url):
        r = await async_get(f"{httpbin_url}/deflate")
        assert r.status_code == 200
        assert r.json()["deflated"] is True  # type: ignore

    @pytest.mark.asyncio
    async def test_gzip_streaming(self, httpbin_url):
        r = await async_get(f"{httpbin_url}/gzip-stream", stream=True)
        async with r:
            body = await r.aread()
        import json as _json

        data = _json.loads(body)
        assert data["gzipped"] is True


# ── Sync: basic auth ──


class TestSyncBasicAuth:
    def test_basic_auth_tuple(self, httpbin_url):
        r = get(f"{httpbin_url}/basic-auth/user/pass", auth=("user", "pass"))
        assert r.status_code == 200
        assert r.json()["authenticated"] is True  # type: ignore

    def test_basic_auth_object(self, httpbin_url):
        r = get(f"{httpbin_url}/basic-auth/user/pass", auth=BasicAuth("user", "pass"))
        assert r.status_code == 200
        assert r.json()["authenticated"] is True  # type: ignore

    def test_basic_auth_wrong_credentials(self, httpbin_url):
        r = get(f"{httpbin_url}/basic-auth/user/pass", auth=("wrong", "creds"))
        assert r.status_code == 401

    def test_basic_auth_client_session(self, httpbin_url):
        with Client(auth=("user", "pass")) as c:
            r = c.get(f"{httpbin_url}/basic-auth/user/pass")
            assert r.status_code == 200
            assert r.json()["authenticated"] is True  # type: ignore


# ── Async: basic auth ──


class TestAsyncBasicAuth:
    @pytest.mark.asyncio
    async def test_basic_auth_tuple(self, httpbin_url):
        r = await async_get(
            f"{httpbin_url}/basic-auth/user/pass", auth=("user", "pass")
        )
        assert r.status_code == 200
        assert r.json()["authenticated"] is True  # type: ignore

    @pytest.mark.asyncio
    async def test_basic_auth_object(self, httpbin_url):
        r = await async_get(
            f"{httpbin_url}/basic-auth/user/pass", auth=BasicAuth("user", "pass")
        )
        assert r.status_code == 200

    @pytest.mark.asyncio
    async def test_basic_auth_client_session(self, httpbin_url):
        async with AsyncClient(auth=("user", "pass")) as c:
            r = await c.get(f"{httpbin_url}/basic-auth/user/pass")
            assert r.status_code == 200


# ── Sync: digest auth ──


class TestSyncDigestAuth:
    def test_digest_auth_success(self, httpbin_url):
        r = get(
            f"{httpbin_url}/digest-auth/auth/user/pass",
            auth=DigestAuth("user", "pass"),
        )
        assert r.status_code == 200
        assert r.json()["authenticated"] is True  # type: ignore

    def test_digest_auth_wrong_credentials(self, httpbin_url):
        r = get(
            f"{httpbin_url}/digest-auth/auth/user/pass",
            auth=DigestAuth("wrong", "creds"),
        )
        assert r.status_code == 401

    def test_digest_auth_client_session(self, httpbin_url):
        with Client(auth=DigestAuth("user", "pass")) as c:
            r = c.get(f"{httpbin_url}/digest-auth/auth/user/pass")
            assert r.status_code == 200
            assert r.json()["user"] == "user"  # type: ignore


# ── Async: digest auth ──


class TestAsyncDigestAuth:
    @pytest.mark.asyncio
    async def test_digest_auth_success(self, httpbin_url):
        r = await async_get(
            f"{httpbin_url}/digest-auth/auth/user/pass",
            auth=DigestAuth("user", "pass"),
        )
        assert r.status_code == 200
        assert r.json()["authenticated"] is True  # type: ignore

    @pytest.mark.asyncio
    async def test_digest_auth_wrong_credentials(self, httpbin_url):
        r = await async_get(
            f"{httpbin_url}/digest-auth/auth/user/pass",
            auth=DigestAuth("wrong", "creds"),
        )
        assert r.status_code == 401


# ── Sync: connection pool ──


class TestSyncConnectionPool:
    def test_pool_basic_reuse(self, httpbin_url):
        with Client() as c:
            for _ in range(5):
                r = c.get(f"{httpbin_url}/get")
                assert r.status_code == 200

    def test_pool_different_paths(self, httpbin_url):
        with Client() as c:
            r1 = c.get(f"{httpbin_url}/get")
            r2 = c.get(f"{httpbin_url}/json")
            assert r1.status_code == 200
            assert r2.status_code == 200

    def test_pool_client_close(self, httpbin_url):
        c = Client()
        c.get(f"{httpbin_url}/get")
        c.close()
        assert len(c._pool._pool) == 0

    def test_pool_size_limit(self, httpbin_url):
        with Client(pool_size=1) as c:
            for _ in range(3):
                r = c.get(f"{httpbin_url}/get")
                assert r.status_code == 200

    def test_pool_vs_no_pool(self, httpbin_url):
        """Stateless functions should still work without pooling."""
        r1 = get(f"{httpbin_url}/get")
        with Client() as c:
            r2 = c.get(f"{httpbin_url}/get")
        assert r1.json()["url"] == r2.json()["url"]  # type: ignore


# ── Async: connection pool ──


class TestAsyncConnectionPool:
    @pytest.mark.asyncio
    async def test_pool_single_request(self, httpbin_url):
        async with AsyncClient() as c:
            r = await c.get(f"{httpbin_url}/get")
            assert r.status_code == 200

    @pytest.mark.asyncio
    async def test_pool_different_hosts(self, httpbin_url):
        """Each request to the same host creates a fresh connection."""
        async with AsyncClient() as c:
            r = await c.get(f"{httpbin_url}/json")
            assert r.status_code == 200
            assert "slideshow" in r.json()  # type: ignore

    @pytest.mark.asyncio
    async def test_pool_client_close(self, httpbin_url):
        c = AsyncClient()
        await c.request("GET", f"{httpbin_url}/get")
        await c.aclose()
        assert len(c._pool._pool) == 0


# ── Sync: proxy ──


class TestSyncProxy:
    def test_http_through_proxy(self, httpbin_url, proxy_url):
        r = get(f"{httpbin_url}/get", proxy=proxy_url)
        assert r.status_code == 200
        assert "url" in r.json()  # type: ignore

    def test_proxy_client_session(self, httpbin_url, proxy_url):
        with Client(proxy=proxy_url) as c:
            r = c.get(f"{httpbin_url}/get")
            assert r.status_code == 200

    def test_proxy_post(self, httpbin_url, proxy_url):
        r = post(f"{httpbin_url}/post", json={"key": "val"}, proxy=proxy_url)
        assert r.status_code == 200
        assert r.json()["json"] == {"key": "val"}  # type: ignore


# ── Async: proxy ──


class TestAsyncProxy:
    @pytest.mark.asyncio
    async def test_http_through_proxy(self, httpbin_url, proxy_url):
        r = await async_get(f"{httpbin_url}/get", proxy=proxy_url)
        assert r.status_code == 200

    @pytest.mark.asyncio
    async def test_proxy_post(self, httpbin_url, proxy_url):
        r = await async_post(
            f"{httpbin_url}/post", json={"key": "val"}, proxy=proxy_url
        )
        assert r.status_code == 200
        assert r.json()["json"] == {"key": "val"}  # type: ignore


# ── Sync: SOCKS5 proxy ──


class TestSyncSocks5:
    def test_http_through_socks5(self, httpbin_url, socks5_url):
        r = get(f"{httpbin_url}/get", proxy=socks5_url)
        assert r.status_code == 200
        assert "url" in r.json()

    def test_http_through_socks5_auth(self, httpbin_url, socks5_auth_url):
        r = get(f"{httpbin_url}/get", proxy=socks5_auth_url)
        assert r.status_code == 200

    def test_socks5_post(self, httpbin_url, socks5_url):
        r = post(f"{httpbin_url}/post", json={"key": "val"}, proxy=socks5_url)
        assert r.status_code == 200
        assert r.json()["json"] == {"key": "val"}

    def test_socks5_client_session(self, httpbin_url, socks5_url):
        with Client(proxy=socks5_url) as c:
            r = c.get(f"{httpbin_url}/get")
            assert r.status_code == 200

    def test_socks5_streaming(self, httpbin_url, socks5_url):
        r = get(f"{httpbin_url}/stream-bytes/1024", proxy=socks5_url, stream=True)
        assert r.status_code == 200
        data = b"".join(r.iter_bytes())
        assert len(data) == 1024

    def test_socks5_auth_required_but_missing(self, httpbin_url, socks5_auth_url):
        # Strip credentials from URL
        no_auth_url = socks5_auth_url.split("@")[-1]
        no_auth_url = f"socks5://{no_auth_url}"
        with pytest.raises((Socks5Error, HttpConnectionError)):
            get(f"{httpbin_url}/get", proxy=no_auth_url)

    def test_socks5_wrong_credentials(self, httpbin_url, socks5_auth_url):
        parts = socks5_auth_url.split("@")
        wrong_url = f"socks5://wrong:creds@{parts[-1]}"
        with pytest.raises((Socks5Error, HttpConnectionError)):
            get(f"{httpbin_url}/get", proxy=wrong_url)


# ── Async: SOCKS5 proxy ──


class TestAsyncSocks5:
    @pytest.mark.asyncio
    async def test_http_through_socks5(self, httpbin_url, socks5_url):
        r = await async_get(f"{httpbin_url}/get", proxy=socks5_url)
        assert r.status_code == 200

    @pytest.mark.asyncio
    async def test_http_through_socks5_auth(self, httpbin_url, socks5_auth_url):
        r = await async_get(f"{httpbin_url}/get", proxy=socks5_auth_url)
        assert r.status_code == 200

    @pytest.mark.asyncio
    async def test_socks5_post(self, httpbin_url, socks5_url):
        r = await async_post(
            f"{httpbin_url}/post", json={"key": "val"}, proxy=socks5_url
        )
        assert r.status_code == 200
        assert r.json()["json"] == {"key": "val"}

    @pytest.mark.asyncio
    async def test_socks5_streaming(self, httpbin_url, socks5_url):
        r = await async_get(
            f"{httpbin_url}/stream-bytes/1024", proxy=socks5_url, stream=True
        )
        assert r.status_code == 200
        data = b""
        async for chunk in r.aiter_bytes():
            data += chunk
        assert len(data) == 1024

    @pytest.mark.asyncio
    async def test_socks5_client_session(self, httpbin_url, socks5_url):
        async with AsyncClient(proxy=socks5_url) as c:
            r = await c.get(f"{httpbin_url}/get")
            assert r.status_code == 200


# ── Concurrency ──


class TestAsyncConcurrency:
    @pytest.mark.asyncio
    async def test_concurrent_requests_not_serialized(self, httpbin_url):
        """Multiple async requests via the same client run concurrently."""
        async with AsyncClient() as c:
            start = time.monotonic()
            results = await asyncio.gather(
                *[c.get(f"{httpbin_url}/delay/0.3") for _ in range(5)]
            )
            elapsed = time.monotonic() - start

        assert all(r.status_code == 200 for r in results)
        # Concurrent: ~0.3s.  Serialized (old behavior): >= 1.5s.
        assert elapsed < 1.0, f"Requests appear serialized: {elapsed:.2f}s"

    @pytest.mark.asyncio
    async def test_no_deadlock_on_concurrent_use(self, httpbin_url):
        """Concurrent requests must not deadlock (regression for #76)."""
        async with AsyncClient() as c:
            results = await asyncio.wait_for(
                asyncio.gather(
                    c.get(f"{httpbin_url}/get"),
                    c.get(f"{httpbin_url}/json"),
                    c.get(f"{httpbin_url}/get"),
                ),
                timeout=5.0,
            )
        assert all(r.status_code == 200 for r in results)


class TestSyncConcurrency:
    def test_concurrent_requests_from_threads(self, httpbin_url):
        """Sync Client handles concurrent requests from multiple threads."""
        client = Client()
        errors = []

        def do_request(i):
            try:
                r = client.get(f"{httpbin_url}/get")
                assert r.status_code == 200
            except Exception as exc:
                errors.append((i, exc))

        with ThreadPoolExecutor(max_workers=5) as pool:
            list(pool.map(do_request, range(10)))

        client.close()
        assert not errors, f"Thread errors: {errors}"


# ── Unit tests: header deduplication (no network) ──
# These tests verify the fix for issue #116:
# - _prepare_request: case-insensitive merge; user headers win over defaults
# - _build_raw_http_request: no duplicate Host when user provides one


sys.path.insert(0, os.path.dirname(__file__))

from httpclient import (
    _authority,
    _build_raw_http_request,
    _merge_headers,
    _prepare_body,
    _prepare_request,
)


class TestCaseInsensitiveDict:
    """CaseInsensitiveDict: O(1) case-insensitive key operations."""

    def test_set_and_get_same_case(self):
        d = CaseInsensitiveDict()
        d["Content-Type"] = "application/json"
        assert d["Content-Type"] == "application/json"

    def test_get_different_case(self):
        d = CaseInsensitiveDict()
        d["Content-Type"] = "application/json"
        assert d["content-type"] == "application/json"
        assert d["CONTENT-TYPE"] == "application/json"

    def test_no_duplicate_keys_on_overwrite(self):
        d = CaseInsensitiveDict()
        d["User-Agent"] = "a"
        d["user-agent"] = "b"
        assert len(d) == 1
        assert d["user-agent"] == "b"

    def test_contains_case_insensitive(self):
        d = CaseInsensitiveDict({"Host": "example.com"})
        assert "host" in d
        assert "HOST" in d
        assert "Host" in d

    def test_delitem_case_insensitive(self):
        d = CaseInsensitiveDict({"Content-Type": "text/plain"})
        del d["content-type"]
        assert "content-type" not in d

    def test_get_with_default(self):
        d = CaseInsensitiveDict()
        assert d.get("Missing") is None
        assert d.get("Missing", "fallback") == "fallback"

    def test_setdefault_does_not_overwrite(self):
        d = CaseInsensitiveDict({"X-Foo": "original"})
        d.setdefault("x-foo", "new")
        assert d["x-foo"] == "original"

    def test_setdefault_inserts_when_absent(self):
        d = CaseInsensitiveDict()
        d.setdefault("X-Bar", "default")
        assert d["x-bar"] == "default"

    def test_pop_case_insensitive(self):
        d = CaseInsensitiveDict({"Authorization": "Bearer token"})
        val = d.pop("authorization")
        assert val == "Bearer token"
        assert len(d) == 0

    def test_update_from_dict(self):
        d = CaseInsensitiveDict({"User-Agent": "old"})
        d.update({"user-agent": "new", "Accept": "*/*"})
        assert len(d) == 2
        assert d["user-agent"] == "new"
        assert d["accept"] == "*/*"

    def test_init_from_list_of_tuples(self):
        d = CaseInsensitiveDict([("Content-Type", "text/html"), ("X-Foo", "bar")])
        assert d["content-type"] == "text/html"
        assert d["x-foo"] == "bar"

    def test_iteration_preserves_original_casing(self):
        """keys()/items() must yield the casing the caller supplied, not lowercase."""
        d = CaseInsensitiveDict({"Content-Type": "text/plain", "HOST": "example.com"})
        # Original casing is preserved in iteration (important for wire format)
        assert set(d.keys()) == {"Content-Type", "HOST"}
        # But lookups are still case-insensitive
        assert d["content-type"] == "text/plain"
        assert d["host"] == "example.com"

    def test_is_dict_subclass(self):
        d = CaseInsensitiveDict()
        assert isinstance(d, dict)

    def test_wire_format_preserves_casing(self):
        """items() must yield original casing — critical for http.client wire format."""
        d = CaseInsensitiveDict(
            {"Content-Type": "application/json", "X-Custom": "test"}
        )
        wire_keys = [k for k, _ in d.items()]
        assert "Content-Type" in wire_keys
        assert "X-Custom" in wire_keys
        # Lowercase lookup still works
        assert d["content-type"] == "application/json"

    def test_sigv4_headers_no_duplicate_host(self):
        """Key use case: SigV4 headers merged with library defaults."""
        d = CaseInsensitiveDict()
        d.setdefault("User-Agent", "zerodep/1")
        d.setdefault("Accept-Encoding", "gzip")
        d.update(
            {
                "host": "mybucket.s3.amazonaws.com",
                "x-amz-date": "20240101T120000Z",
                "Authorization": "AWS4-HMAC-SHA256 ...",
            }
        )
        # No duplicate host key
        host_keys = [k for k in d if k.lower() == "host"]
        assert len(host_keys) == 1
        # Original casing preserved in items()
        item_keys = [k for k, _ in d.items()]
        assert "User-Agent" in item_keys  # setdefault preserves casing

    def test_insertion_order_permutations(self):
        """Every insertion order obeys last-write-wins per case-insensitive key."""
        pairs = [
            ("Content-Type", "first"),
            ("content-type", "second"),
            ("HOST", "example.com"),
            ("X-Foo", "x"),
        ]
        failures = []
        for order in itertools.permutations(pairs):
            mapping = CaseInsensitiveDict()
            model = {}
            for key, value in order:
                mapping[key] = value
                model[key.lower()] = value
            observed = {key.lower(): mapping[key] for key in mapping}
            lower_keys = [key.lower() for key in mapping]
            if (
                observed != model
                or len(mapping) != len(model)
                or len(lower_keys) != len(set(lower_keys))
            ):
                failures.append((order, observed, model, list(mapping)))
        assert not failures, f"permutation failures: {failures!r}"


class TestPrepareRequestHeaderDedup:
    """_prepare_request: case-insensitive merge, user headers always win."""

    def _prepare(self, headers=None, data=None):
        _, _, req_headers, _ = _prepare_request(
            "GET",
            "https://example.com/",
            headers,
            data,
            None,
            None,
            None,
            None,
        )
        return req_headers

    def test_default_user_agent_present(self):
        h = self._prepare()
        assert any(k.lower() == "user-agent" for k in h)

    def test_user_agent_override_same_case(self):
        h = self._prepare({"User-Agent": "my-agent/1.0"})
        ua_values = [v for k, v in h.items() if k.lower() == "user-agent"]
        assert ua_values == ["my-agent/1.0"], f"got: {h}"

    def test_user_agent_override_lowercase(self):
        """user-agent (lowercase) must override the default User-Agent."""
        h = self._prepare({"user-agent": "custom/2.0"})
        ua_values = [v for k, v in h.items() if k.lower() == "user-agent"]
        assert len(ua_values) == 1, f"duplicate user-agent: {h}"
        assert ua_values[0] == "custom/2.0"

    def test_accept_encoding_override(self):
        h = self._prepare({"Accept-Encoding": "identity"})
        ae_values = [v for k, v in h.items() if k.lower() == "accept-encoding"]
        assert ae_values == ["identity"]

    def test_accept_encoding_override_lowercase(self):
        h = self._prepare({"accept-encoding": "identity"})
        ae_values = [v for k, v in h.items() if k.lower() == "accept-encoding"]
        assert len(ae_values) == 1, f"duplicate accept-encoding: {h}"
        assert ae_values[0] == "identity"

    def test_no_duplicate_keys_with_mixed_case(self):
        h = self._prepare({"user-agent": "x", "accept-encoding": "identity"})
        lower_keys = [k.lower() for k in h]
        assert len(lower_keys) == len(set(lower_keys)), f"duplicate keys: {lower_keys}"

    def test_user_provided_content_type_wins(self):
        """User content-type overrides the body-derived one."""
        h = self._prepare(
            headers={"Content-Type": "application/x-custom"},
            data=b"body",
        )
        ct_values = [v for k, v in h.items() if k.lower() == "content-type"]
        assert ct_values == ["application/x-custom"], f"got: {h}"

    def test_no_duplicate_content_type(self):
        h = self._prepare(
            headers={"content-type": "text/plain"},
            data=b"hello",
        )
        ct_values = [v for k, v in h.items() if k.lower() == "content-type"]
        assert len(ct_values) == 1

    def test_sigv4_style_headers_preserved(self):
        """Simulate a SigV4-signed headers dict; no defaults should clobber them."""
        sigv4_headers = {
            "host": "mybucket.s3.amazonaws.com",
            "x-amz-date": "20240101T120000Z",
            "x-amz-content-sha256": "e3b0c44298fc1c149afbf4c8996fb924"
            "27ae41e4649b934ca495991b7852b855",
            "Authorization": "AWS4-HMAC-SHA256 Credential=AKIA.../...",
        }
        h = self._prepare(sigv4_headers)
        # host must appear exactly once
        host_values = [v for k, v in h.items() if k.lower() == "host"]
        assert host_values == ["mybucket.s3.amazonaws.com"], f"got: {h}"
        # SigV4 headers must survive intact
        assert "x-amz-date" in h or "X-Amz-Date" in h

    def test_user_header_permutations_win_without_duplicates(self):
        """Every user-header order overrides defaults and keeps one key each."""
        pairs = [
            ("user-agent", "custom/1.0"),
            ("accept-encoding", "identity"),
            ("content-type", "text/plain"),
        ]
        failures = []
        for order in itertools.permutations(pairs):
            headers = self._prepare(dict(order), data=b"body")
            lower_keys = [key.lower() for key in headers]
            observed = {key.lower(): value for key, value in headers.items()}
            if len(lower_keys) != len(set(lower_keys)):
                failures.append((order, "duplicate keys", headers))
                continue
            for key, value in order:
                if observed.get(key) != value:
                    failures.append((order, key, observed.get(key), value))
        assert not failures, f"user header permutation failures: {failures!r}"


class TestAuthority:
    """_authority: Host/CONNECT authority formatting, IPv6 bracketed."""

    def test_ipv6_is_bracketed_with_a_port(self):
        assert _authority("::1", 8443) == "[::1]:8443"

    def test_ipv6_without_a_port(self):
        assert _authority("::1") == "[::1]"

    def test_hostname_keeps_the_port(self):
        assert _authority("example.com", 443) == "example.com:443"

    def test_already_bracketed_is_not_doubled(self):
        assert _authority("[::1]", 80) == "[::1]:80"


class TestBuildRawHttpRequestHostDedup:
    """_build_raw_http_request: no duplicate Host when user already provides one."""

    def _build(
        self,
        req_headers,
        host="example.com",
        *,
        port=80,
        is_https=False,
        use_pool=False,
        use_proxy=False,
    ):
        # _build_raw_http_request always receives a CaseInsensitiveDict in
        # production (from _prepare_request); wrap here to match reality.
        if not isinstance(req_headers, CaseInsensitiveDict):
            req_headers = CaseInsensitiveDict(req_headers)
        raw = _build_raw_http_request(
            "GET",
            "/path",
            host,
            port,
            is_https,
            req_headers,
            use_pool,
            use_proxy,
        )
        return raw.decode("latin-1")

    def _host_line(self, raw: str) -> str:
        return next(
            line for line in raw.splitlines() if line.lower().startswith("host:")
        )

    def test_host_added_when_absent(self):
        raw = self._build({})
        host_count = sum(
            1 for line in raw.splitlines() if line.lower().startswith("host:")
        )
        assert host_count == 1

    def test_non_default_port_is_included(self):
        assert self._host_line(self._build({}, port=8080)) == "Host: example.com:8080"

    def test_default_http_port_is_omitted(self):
        assert self._host_line(self._build({}, port=80)) == "Host: example.com"

    def test_default_https_port_is_omitted(self):
        raw = self._build({}, port=443, is_https=True)
        assert self._host_line(raw) == "Host: example.com"

    def test_non_default_https_port_is_included(self):
        raw = self._build({}, port=8443, is_https=True)
        assert self._host_line(raw) == "Host: example.com:8443"

    def test_ipv6_literal_is_bracketed(self):
        raw = self._build({}, host="::1", port=8080)
        assert self._host_line(raw) == "Host: [::1]:8080"

    def test_ipv6_literal_is_bracketed_without_a_port(self):
        raw = self._build({}, host="::1", port=80)
        assert self._host_line(raw) == "Host: [::1]"

    def test_user_host_with_non_default_port_stays_single(self):
        raw = self._build({"Host": "custom.example.com"}, port=8080)
        host_lines = [ln for ln in raw.splitlines() if ln.lower().startswith("host:")]
        assert host_lines == ["Host: custom.example.com"]

    def test_no_duplicate_host_when_user_provides_host(self):
        """User-supplied 'host' must not result in two Host lines."""
        raw = self._build({"host": "mybucket.s3.amazonaws.com"})
        host_lines = [ln for ln in raw.splitlines() if ln.lower().startswith("host:")]
        assert len(host_lines) == 1, f"duplicate Host lines: {host_lines}"

    def test_no_duplicate_host_uppercase(self):
        raw = self._build({"Host": "custom.example.com"})
        host_lines = [ln for ln in raw.splitlines() if ln.lower().startswith("host:")]
        assert len(host_lines) == 1, f"duplicate Host lines: {host_lines}"

    def test_user_host_value_preserved(self):
        raw = self._build({"host": "mybucket.s3.amazonaws.com"})
        host_lines = [ln for ln in raw.splitlines() if ln.lower().startswith("host:")]
        assert "mybucket.s3.amazonaws.com" in host_lines[0]

    def test_connection_close_added_when_no_pool(self):
        raw = self._build({}, use_pool=False)
        assert "Connection: close" in raw

    def test_no_duplicate_connection_when_user_sets_it(self):
        raw = self._build({"Connection": "keep-alive"}, use_pool=False)
        conn_lines = [
            ln for ln in raw.splitlines() if ln.lower().startswith("connection:")
        ]
        assert len(conn_lines) == 1
        assert "keep-alive" in conn_lines[0]

    def test_sigv4_full_roundtrip(self):
        """Simulate what AsyncS3Client would pass; verify no duplicates."""
        sha256_empty = (
            "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
        )
        auth_val = (
            "AWS4-HMAC-SHA256 Credential=minioadmin/20240101/us-east-1/s3/aws4_request,"
            " SignedHeaders=host;x-amz-content-sha256;x-amz-date, Signature=abc123"
        )
        sigv4_headers = {
            "host": "127.0.0.1:9000",
            "x-amz-date": "20240101T120000Z",
            "x-amz-content-sha256": sha256_empty,
            "Authorization": auth_val,
        }
        raw = self._build(sigv4_headers, host="127.0.0.1:9000")
        host_lines = [ln for ln in raw.splitlines() if ln.lower().startswith("host:")]
        assert len(host_lines) == 1, f"duplicate Host: {host_lines}"
        assert "Authorization" in raw
        assert "x-amz-date" in raw


class TestMergeHeadersCaseInsensitive:
    """_merge_headers: case-insensitive dedup, extra wins."""

    def test_extra_overrides_base_same_case(self):
        merged = _merge_headers({"User-Agent": "base/1"}, {"User-Agent": "extra/2"})
        ua = [v for k, v in merged.items() if k.lower() == "user-agent"]
        assert ua == ["extra/2"]

    def test_extra_overrides_base_different_case(self):
        merged = _merge_headers({"User-Agent": "base/1"}, {"user-agent": "extra/2"})
        ua = [v for k, v in merged.items() if k.lower() == "user-agent"]
        assert len(ua) == 1, f"duplicate: {merged}"
        assert ua[0] == "extra/2"

    def test_no_duplicate_keys(self):
        merged = _merge_headers(
            {"Content-Type": "application/json"},
            {"content-type": "text/plain"},
        )
        keys_lower = [k.lower() for k in merged]
        assert len(keys_lower) == len(set(keys_lower)), f"duplicates: {merged}"

    def test_none_base(self):
        merged = _merge_headers(None, {"X-Foo": "bar"})
        assert merged == {"X-Foo": "bar"}  # __eq__ is case-insensitive on keys

    def test_none_extra(self):
        merged = _merge_headers({"X-Foo": "bar"}, None)
        assert merged == {"X-Foo": "bar"}

    def test_both_none(self):
        assert _merge_headers(None, None) == {}

    def test_insertion_order_permutations(self):
        """Every base/extra order yields extra-wins over the union, no duplicates."""
        base_pairs = [
            ("User-Agent", "base/1"),
            ("Accept", "*/*"),
            ("X-Base", "1"),
        ]
        extra_pairs = [("user-agent", "extra/2"), ("X-Extra", "2")]
        failures = []
        for base_order in itertools.permutations(base_pairs):
            for extra_order in itertools.permutations(extra_pairs):
                merged = _merge_headers(dict(base_order), dict(extra_order))
                lower_keys = [key.lower() for key in merged]
                observed = {key.lower(): value for key, value in merged.items()}
                expected = {key.lower(): value for key, value in base_order}
                expected.update({key.lower(): value for key, value in extra_order})
                if (
                    len(lower_keys) != len(set(lower_keys))
                    or observed != expected
                    or len(merged) != len(expected)
                ):
                    failures.append((base_order, extra_order, observed, expected))
        assert not failures, f"merge permutation failures: {failures!r}"


class TestClientInterfaceParity:
    """Client and AsyncClient expose the same interface."""

    def test_client_has_aclose(self):
        c = Client()
        assert callable(getattr(c, "aclose", None)), "Client missing aclose"
        c.close()

    def test_async_client_close_is_noop_with_warning(self):
        """AsyncClient.close() must exist, be callable, and log a warning."""
        import logging

        ac = AsyncClient()
        assert callable(getattr(ac, "close", None)), "AsyncClient missing close"
        with unittest.mock.patch.object(
            logging.getLogger("httpclient"), "warning"
        ) as mock_warn:
            ac.close()
            mock_warn.assert_called_once()
            assert "aclose" in mock_warn.call_args[0][0]

    def test_client_init_params_match(self):
        import inspect

        cp = inspect.signature(Client.__init__).parameters
        acp = inspect.signature(AsyncClient.__init__).parameters
        # Exclude 'self'; both should accept the same keyword args.  ``uds``
        # is async-only: the sync client has no Unix socket support yet.
        assert set(cp) == set(acp) - {"uds"}, (
            f"param mismatch: Client={set(cp)} AsyncClient={set(acp)}"
        )

    def test_client_methods_match(self):
        sync_methods = {m for m in dir(Client) if not m.startswith("_")}
        async_methods = {m for m in dir(AsyncClient) if not m.startswith("_")}
        assert sync_methods == async_methods, (
            f"only in Client: {sync_methods - async_methods}\n"
            f"only in AsyncClient: {async_methods - sync_methods}"
        )


# ── Cookie support ──


class TestSyncCookies:
    """Sync cookie parsing and sending."""

    def test_response_cookies_single(self, httpbin_url):
        """Response.cookies parses a single Set-Cookie header."""
        r = get(f"{httpbin_url}/cookies/set?session=abc123")
        assert "session" in r.cookies
        assert r.cookies["session"] == "abc123"

    def test_response_cookies_multiple(self, httpbin_url):
        """Response.cookies parses multiple Set-Cookie headers."""
        r = get(f"{httpbin_url}/cookies/set?a=1&b=2")
        assert r.cookies == {"a": "1", "b": "2"}

    def test_response_cookies_empty(self, httpbin_url):
        """Response.cookies returns empty dict when no cookies set."""
        r = get(f"{httpbin_url}/get")
        assert r.cookies == {}

    def test_send_cookies_kwarg(self, httpbin_url):
        """cookies= kwarg sends Cookie header."""
        r = get(f"{httpbin_url}/cookies", cookies={"token": "xyz"})
        data = r.json()
        assert data["cookies"]["token"] == "xyz"

    def test_send_cookies_vs_httpx(self, httpbin_url):
        """Cookie sending matches httpx behavior."""
        cookies = {"sid": "session1", "lang": "en"}
        zd = get(f"{httpbin_url}/cookies", cookies=cookies).json()
        hx = httpx.get(f"{httpbin_url}/cookies", cookies=cookies).json()
        assert zd["cookies"] == hx["cookies"]

    def test_response_cookies_vs_httpx(self, httpbin_url):
        """Response.cookies matches httpx cookie parsing."""
        zd = get(f"{httpbin_url}/cookies/set?theme=dark&lang=en")
        hx = httpx.get(f"{httpbin_url}/cookies/set?theme=dark&lang=en")
        assert zd.cookies == dict(hx.cookies)

    def test_delete_cookies(self, httpbin_url):
        """Server can delete cookies via Max-Age=0."""
        r = get(f"{httpbin_url}/cookies/delete?old=")
        assert "old" in r.cookies
        assert r.cookies["old"] == ""


class TestSyncCookieRedirect:
    """Cookies accumulated across redirect chains."""

    def test_redirect_preserves_cookies(self, httpbin_url):
        """Cookies set during a 302 redirect survive to the final response."""
        r = get(f"{httpbin_url}/cookies/set-redirect?session=redir123")
        assert r.cookies["session"] == "redir123"

    def test_redirect_cookies_in_jar(self, httpbin_url):
        """Client jar captures cookies set during redirects."""
        with Client() as c:
            c.get(f"{httpbin_url}/cookies/set-redirect?token=abc")
            assert c._cookies["token"] == "abc"
            r = c.get(f"{httpbin_url}/cookies")
            assert r.json()["cookies"]["token"] == "abc"


class TestSyncClientCookieJar:
    """Sync Client session cookie persistence."""

    def test_jar_persistence(self, httpbin_url):
        """Cookies from server are sent on subsequent requests."""
        with Client() as c:
            c.get(f"{httpbin_url}/cookies/set?session=abc")
            r = c.get(f"{httpbin_url}/cookies")
            assert r.json()["cookies"]["session"] == "abc"

    def test_jar_multiple_sets(self, httpbin_url):
        """Multiple cookie sets accumulate in the jar."""
        with Client() as c:
            c.get(f"{httpbin_url}/cookies/set?a=1")
            c.get(f"{httpbin_url}/cookies/set?b=2")
            r = c.get(f"{httpbin_url}/cookies")
            cookies = r.json()["cookies"]
            assert cookies["a"] == "1"
            assert cookies["b"] == "2"

    def test_jar_per_request_override(self, httpbin_url):
        """Per-request cookies override session cookies."""
        with Client(cookies={"x": "session"}) as c:
            r = c.get(f"{httpbin_url}/cookies", cookies={"x": "override"})
            assert r.json()["cookies"]["x"] == "override"

    def test_jar_init_cookies(self, httpbin_url):
        """Cookies passed at init are sent."""
        with Client(cookies={"init": "val"}) as c:
            r = c.get(f"{httpbin_url}/cookies")
            assert r.json()["cookies"]["init"] == "val"

    def test_jar_deletion(self, httpbin_url):
        """Max-Age=0 cookies are removed from the jar."""
        with Client() as c:
            c.get(f"{httpbin_url}/cookies/set?temp=val")
            assert c._cookies["temp"] == "val"
            c.get(f"{httpbin_url}/cookies/delete?temp=")
            assert "temp" not in c._cookies

    def test_jar_vs_httpx_session(self, httpbin_url):
        """Cookie jar behavior matches httpx.Client."""
        with Client() as zc, httpx.Client() as hc:
            zc.get(f"{httpbin_url}/cookies/set?token=abc")
            hc.get(f"{httpbin_url}/cookies/set?token=abc")
            zd = zc.get(f"{httpbin_url}/cookies").json()
            hd = hc.get(f"{httpbin_url}/cookies").json()
            assert zd["cookies"] == hd["cookies"]


class TestAsyncCookies:
    """Async cookie parsing and sending."""

    @pytest.mark.asyncio
    async def test_response_cookies_single(self, httpbin_url):
        r = await async_get(f"{httpbin_url}/cookies/set?session=abc123")
        assert r.cookies["session"] == "abc123"

    @pytest.mark.asyncio
    async def test_response_cookies_multiple(self, httpbin_url):
        r = await async_get(f"{httpbin_url}/cookies/set?a=1&b=2")
        assert r.cookies == {"a": "1", "b": "2"}

    @pytest.mark.asyncio
    async def test_send_cookies_kwarg(self, httpbin_url):
        r = await async_get(f"{httpbin_url}/cookies", cookies={"token": "xyz"})
        assert r.json()["cookies"]["token"] == "xyz"

    @pytest.mark.asyncio
    async def test_send_cookies_vs_httpx(self, httpbin_url):
        cookies = {"sid": "session1"}
        zd = (await async_get(f"{httpbin_url}/cookies", cookies=cookies)).json()
        async with httpx.AsyncClient() as hc:
            hd = (await hc.get(f"{httpbin_url}/cookies", cookies=cookies)).json()
        assert zd["cookies"] == hd["cookies"]


class TestAsyncCookieRedirect:
    """Async cookies accumulated across redirect chains."""

    @pytest.mark.asyncio
    async def test_redirect_preserves_cookies(self, httpbin_url):
        r = await async_get(f"{httpbin_url}/cookies/set-redirect?session=redir123")
        assert r.cookies["session"] == "redir123"


class TestAsyncClientCookieJar:
    """Async Client session cookie persistence."""

    @pytest.mark.asyncio
    async def test_jar_persistence(self, httpbin_url):
        async with AsyncClient() as c:
            await c.get(f"{httpbin_url}/cookies/set?session=abc")
            r = await c.get(f"{httpbin_url}/cookies")
            assert r.json()["cookies"]["session"] == "abc"

    @pytest.mark.asyncio
    async def test_jar_multiple_sets(self, httpbin_url):
        async with AsyncClient() as c:
            await c.get(f"{httpbin_url}/cookies/set?a=1")
            await c.get(f"{httpbin_url}/cookies/set?b=2")
            r = await c.get(f"{httpbin_url}/cookies")
            cookies = r.json()["cookies"]
            assert cookies["a"] == "1"
            assert cookies["b"] == "2"

    @pytest.mark.asyncio
    async def test_jar_init_cookies(self, httpbin_url):
        async with AsyncClient(cookies={"init": "val"}) as c:
            r = await c.get(f"{httpbin_url}/cookies")
            assert r.json()["cookies"]["init"] == "val"

    @pytest.mark.asyncio
    async def test_jar_deletion(self, httpbin_url):
        async with AsyncClient() as c:
            await c.get(f"{httpbin_url}/cookies/set?temp=val")
            assert c._cookies["temp"] == "val"
            await c.get(f"{httpbin_url}/cookies/delete?temp=")
            assert "temp" not in c._cookies

    @pytest.mark.asyncio
    async def test_jar_vs_httpx_session(self, httpbin_url):
        async with AsyncClient() as zc, httpx.AsyncClient() as hc:
            await zc.get(f"{httpbin_url}/cookies/set?token=abc")
            await hc.get(f"{httpbin_url}/cookies/set?token=abc")
            zd = (await zc.get(f"{httpbin_url}/cookies")).json()
            hd = (await hc.get(f"{httpbin_url}/cookies")).json()
            assert zd["cookies"] == hd["cookies"]


class TestStreamingResponseCookies:
    """Streaming response cookie support."""

    def test_streaming_cookies(self, httpbin_url):
        """StreamingResponse carries cookies."""
        with get(f"{httpbin_url}/cookies/set?stream=yes", stream=True) as r:
            assert r.cookies["stream"] == "yes"
            r.read()

    @pytest.mark.asyncio
    async def test_async_streaming_cookies(self, httpbin_url):
        """Async StreamingResponse carries cookies."""
        async with await async_get(
            f"{httpbin_url}/cookies/set?stream=yes", stream=True
        ) as r:
            assert r.cookies["stream"] == "yes"
            await r.aread()


class TestJSONBodyNonFinite:
    """NaN/Infinity cannot be transmitted; the body is refused, not sent."""

    @pytest.mark.parametrize("value", [float("nan"), float("inf"), float("-inf")])
    def test_top_level_non_finite_is_rejected(self, value):
        with pytest.raises(ValueError, match="not valid JSON"):
            _prepare_body(json=value, data=None, files=None)

    @pytest.mark.parametrize("value", [float("nan"), float("inf")])
    def test_nested_non_finite_is_rejected(self, value):
        with pytest.raises(ValueError, match="not valid JSON"):
            _prepare_body(json={"a": [1.0, value]}, data=None, files=None)

    def test_finite_payload_round_trips(self):
        body, content_type = _prepare_body(
            json={"a": 0.5, "b": [1, 2]}, data=None, files=None
        )
        assert content_type == "application/json"
        assert json.loads(body) == {"a": 0.5, "b": [1, 2]}

    def test_request_path_raises_before_connecting(self):
        """The failure happens while building the body, not mid-request."""
        client = Client()
        with pytest.raises(ValueError, match="not valid JSON"):
            client.post("http://127.0.0.1:9/", json={"x": float("nan")})
