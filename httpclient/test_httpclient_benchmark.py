"""Benchmark: zerodep HTTP client vs httpx."""

import asyncio
import os
import subprocess
import sys

import pytest

# Every case here takes the ``benchmark`` fixture. Without the plugin
# they would be reported as errors rather than skipped, which reads as a
# broken tree for anyone who installed the module without the extras.
pytest.importorskip("pytest_benchmark")

sys.path.insert(0, os.path.dirname(__file__))

from httpclient import AsyncClient, Client, get, post
from httpclient import async_get as zd_async_get
from httpclient import async_post as zd_async_post

httpx = pytest.importorskip("httpx", reason="httpx not installed")


# ── Sync GET ──


class TestSyncGet:
    def test_zerodep(self, benchmark, httpbin_url):
        benchmark(get, f"{httpbin_url}/get")

    def test_httpx(self, benchmark, httpbin_url):
        benchmark(httpx.get, f"{httpbin_url}/get")


# ── Sync POST JSON ──

PAYLOAD = {"key": "value", "nested": {"a": 1, "b": [1, 2, 3]}}


class TestSyncPostJSON:
    def test_zerodep(self, benchmark, httpbin_url):
        benchmark(post, f"{httpbin_url}/post", json=PAYLOAD)

    def test_httpx(self, benchmark, httpbin_url):
        benchmark(httpx.post, f"{httpbin_url}/post", json=PAYLOAD)


# ── Sync Client session ──


class TestSyncClientGet:
    def test_zerodep(self, benchmark, httpbin_url):
        with Client() as c:
            benchmark(c.get, f"{httpbin_url}/get")

    def test_httpx(self, benchmark, httpbin_url):
        with httpx.Client() as c:
            benchmark(c.get, f"{httpbin_url}/get")


# ── Async GET ──


def _run_async(coro_fn, *args, **kwargs):
    return asyncio.run(coro_fn(*args, **kwargs))


class TestAsyncGet:
    def test_zerodep(self, benchmark, httpbin_url):
        benchmark(_run_async, zd_async_get, f"{httpbin_url}/get")

    def test_httpx(self, benchmark, httpbin_url):
        async def _httpx_get():
            async with httpx.AsyncClient() as c:
                return await c.get(f"{httpbin_url}/get")

        benchmark(_run_async, _httpx_get)


# ── Async POST JSON ──


class TestAsyncPostJSON:
    def test_zerodep(self, benchmark, httpbin_url):
        benchmark(_run_async, zd_async_post, f"{httpbin_url}/post", json=PAYLOAD)

    def test_httpx(self, benchmark, httpbin_url):
        async def _httpx_post():
            async with httpx.AsyncClient() as c:
                return await c.post(f"{httpbin_url}/post", json=PAYLOAD)

        benchmark(_run_async, _httpx_post)


# ── Sync Streaming ──


class TestSyncStreaming:
    def test_zerodep(self, benchmark, httpbin_url):
        def _stream():
            with get(f"{httpbin_url}/stream-bytes/4096", stream=True) as r:
                return r.read()  # type: ignore

        benchmark(_stream)

    def test_httpx(self, benchmark, httpbin_url):
        def _stream():
            with httpx.stream("GET", f"{httpbin_url}/stream-bytes/4096") as r:
                return r.read()

        benchmark(_stream)


# ── Async Streaming ──


class TestAsyncStreaming:
    def test_zerodep(self, benchmark, httpbin_url):
        async def _stream():
            r = await zd_async_get(f"{httpbin_url}/stream-bytes/4096", stream=True)
            async with r:
                return await r.aread()  # type: ignore

        benchmark(_run_async, _stream)

    def test_httpx(self, benchmark, httpbin_url):
        async def _stream():
            async with httpx.AsyncClient() as c:
                async with c.stream("GET", f"{httpbin_url}/stream-bytes/4096") as r:
                    return await r.aread()

        benchmark(_run_async, _stream)


# ── Sync File Upload ──

UPLOAD_DATA = b"x" * 4096


class TestSyncFileUpload:
    def test_zerodep(self, benchmark, httpbin_url):
        benchmark(
            post,
            f"{httpbin_url}/post",
            files={"file": ("bench.bin", UPLOAD_DATA, "application/octet-stream")},
        )

    def test_httpx(self, benchmark, httpbin_url):
        benchmark(
            httpx.post,
            f"{httpbin_url}/post",
            files={"file": ("bench.bin", UPLOAD_DATA, "application/octet-stream")},
        )


# ── Async File Upload ──


class TestAsyncFileUpload:
    def test_zerodep(self, benchmark, httpbin_url):
        benchmark(
            _run_async,
            zd_async_post,
            f"{httpbin_url}/post",
            files={"file": ("bench.bin", UPLOAD_DATA, "application/octet-stream")},
        )

    def test_httpx(self, benchmark, httpbin_url):
        async def _upload():
            async with httpx.AsyncClient() as c:
                return await c.post(
                    f"{httpbin_url}/post",
                    files={
                        "file": (
                            "bench.bin",
                            UPLOAD_DATA,
                            "application/octet-stream",
                        )
                    },
                )

        benchmark(_run_async, _upload)


# ── Sync Gzip Decompression ──


class TestSyncGzipDecompression:
    def test_zerodep(self, benchmark, httpbin_url):
        benchmark(get, f"{httpbin_url}/gzip")

    def test_httpx(self, benchmark, httpbin_url):
        benchmark(httpx.get, f"{httpbin_url}/gzip")


# ── Async Client GET ──


class TestAsyncClientGet:
    def test_zerodep(self, benchmark, httpbin_url):
        async def _get():
            async with AsyncClient() as c:
                return await c.get(f"{httpbin_url}/get")

        benchmark(_run_async, _get)

    def test_httpx(self, benchmark, httpbin_url):
        async def _get():
            async with httpx.AsyncClient() as c:
                return await c.get(f"{httpbin_url}/get")

        benchmark(_run_async, _get)


# ── Sync SOCKS5 GET ──


class TestSyncSocks5Get:
    def test_zerodep(self, benchmark, httpbin_url, socks5_url):
        benchmark(get, f"{httpbin_url}/get", proxy=socks5_url)

    def test_httpx(self, benchmark, httpbin_url, socks5_url):
        benchmark(httpx.get, f"{httpbin_url}/get", proxy=socks5_url)


# ── Sync SOCKS5 POST JSON ──


class TestSyncSocks5PostJSON:
    def test_zerodep(self, benchmark, httpbin_url, socks5_url):
        benchmark(post, f"{httpbin_url}/post", json=PAYLOAD, proxy=socks5_url)

    def test_httpx(self, benchmark, httpbin_url, socks5_url):
        benchmark(httpx.post, f"{httpbin_url}/post", json=PAYLOAD, proxy=socks5_url)


# ── Async SOCKS5 GET ──


class TestAsyncSocks5Get:
    def test_zerodep(self, benchmark, httpbin_url, socks5_url):
        benchmark(_run_async, zd_async_get, f"{httpbin_url}/get", proxy=socks5_url)

    def test_httpx(self, benchmark, httpbin_url, socks5_url):
        async def _get():
            async with httpx.AsyncClient(proxy=socks5_url) as c:
                return await c.get(f"{httpbin_url}/get")

        benchmark(_run_async, _get)


# ── Sync SOCKS5 Streaming ──


class TestSyncSocks5Streaming:
    def test_zerodep(self, benchmark, httpbin_url, socks5_url):
        def _stream():
            with get(
                f"{httpbin_url}/stream-bytes/4096", stream=True, proxy=socks5_url
            ) as r:
                return r.read()  # type: ignore

        benchmark(_stream)

    def test_httpx(self, benchmark, httpbin_url, socks5_url):
        def _stream():
            with httpx.stream(
                "GET", f"{httpbin_url}/stream-bytes/4096", proxy=socks5_url
            ) as r:
                return r.read()

        benchmark(_stream)


# ── Concurrent Async GET ──


class TestConcurrentAsyncGet:
    """Benchmark concurrent async GET requests via asyncio.gather."""

    @pytest.mark.parametrize("n", [10, 50], ids=["N=10", "N=50"])
    def test_zerodep(self, benchmark, httpbin_url, n):
        async def _gather():
            async with AsyncClient() as c:
                return await asyncio.gather(
                    *[c.get(f"{httpbin_url}/get") for _ in range(n)]
                )

        benchmark(_run_async, _gather)

    @pytest.mark.parametrize("n", [10, 50], ids=["N=10", "N=50"])
    def test_httpx(self, benchmark, httpbin_url, n):
        async def _gather():
            async with httpx.AsyncClient() as c:
                return await asyncio.gather(
                    *[c.get(f"{httpbin_url}/get") for _ in range(n)]
                )

        benchmark(_run_async, _gather)


# ── Connection Pool Reuse (100 sequential GETs) ──


class TestConnectionPoolReuse:
    """Benchmark throughput over 100 sequential requests with a shared client."""

    N = 100

    def test_zerodep(self, benchmark, httpbin_url):
        def _sequential():
            with Client() as c:
                for _ in range(self.N):
                    c.get(f"{httpbin_url}/get")

        benchmark(_sequential)

    def test_httpx(self, benchmark, httpbin_url):
        def _sequential():
            with httpx.Client() as c:
                for _ in range(self.N):
                    c.get(f"{httpbin_url}/get")

        benchmark(_sequential)


# ── Concurrent Async POST ──


class TestConcurrentAsyncPost:
    """Benchmark concurrent async POST requests via asyncio.gather."""

    N = 10

    def test_zerodep(self, benchmark, httpbin_url):
        async def _gather():
            async with AsyncClient() as c:
                return await asyncio.gather(
                    *[
                        c.post(f"{httpbin_url}/post", json=PAYLOAD)
                        for _ in range(self.N)
                    ]
                )

        benchmark(_run_async, _gather)

    def test_httpx(self, benchmark, httpbin_url):
        async def _gather():
            async with httpx.AsyncClient() as c:
                return await asyncio.gather(
                    *[
                        c.post(f"{httpbin_url}/post", json=PAYLOAD)
                        for _ in range(self.N)
                    ]
                )

        benchmark(_run_async, _gather)


# ── Streaming upload memory and throughput (zerodep#343) ──

# Same reasoning as httpserver's streaming-upload memory benchmark: run
# each variant in its own fresh child process so ``ru_maxrss`` (a
# process-wide, monotonic peak) reports an independent number per variant
# instead of whichever ran first in this process.

_CLIENT_UPLOAD_SIZE = 128 * 1024 * 1024

_MEASURE_CLIENT_UPLOAD_SCRIPT = """
import asyncio, os, resource, sys, tempfile, threading, time
sys.path.insert(0, {httpserver_dir!r})
sys.path.insert(0, {httpclient_dir!r})
from httpserver import App, JSONResponse
from httpclient import post

app = App(max_body_size=256 * 1024 * 1024)

@app.post("/upload", stream_body=True)
async def upload(request):
    total = 0
    async for chunk in request.body_stream():
        total += len(chunk)
    return JSONResponse({{"total": total}})

ready = threading.Event()

def _run():
    async def _start():
        app._shutdown_event = asyncio.Event()
        server = await asyncio.start_server(app._handle_connection, "127.0.0.1", 0)
        app._server = server
        addrs = server.sockets[0].getsockname()
        app.host, app.port = addrs[0], addrs[1]
        ready.set()
        async with server:
            await app._shutdown_event.wait()

    asyncio.run(_start())

threading.Thread(target=_run, daemon=True).start()
ready.wait(timeout=5)

size = {size}
url = f"http://127.0.0.1:{{app.port}}/upload"
start = time.perf_counter()
if {streamed}:
    with tempfile.NamedTemporaryFile() as f:
        f.write(os.urandom(size))
        f.flush()
        f.seek(0)
        response = post(url, data=f)
else:
    response = post(url, data=os.urandom(size))
elapsed = time.perf_counter() - start
assert response.json()["total"] == size
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss, elapsed)
"""


def _measure_client_upload(
    *, streamed: bool, size: int = _CLIENT_UPLOAD_SIZE
) -> tuple[int, float]:
    """Run one client upload in a fresh process; return (peak RSS KiB, seconds)."""
    script = _MEASURE_CLIENT_UPLOAD_SCRIPT.format(
        httpserver_dir=os.path.join(os.path.dirname(__file__), "..", "httpserver"),
        httpclient_dir=os.path.dirname(__file__),
        streamed=streamed,
        size=size,
    )
    result = subprocess.run(
        [sys.executable, "-c", script], capture_output=True, text=True, timeout=30
    )
    assert result.returncode == 0, result.stderr
    kib_str, elapsed_str = result.stdout.strip().split()
    return int(kib_str), float(elapsed_str)


class TestClientStreamingUploadMemory:
    """Peak RSS and elapsed time for a 128 MiB client upload: file-streamed vs buffered."""

    def test_streamed_and_buffered_peak_rss(self):
        streamed_kib, streamed_s = _measure_client_upload(streamed=True)
        buffered_kib, buffered_s = _measure_client_upload(streamed=False)
        print(
            f"\n128 MiB client upload peak RSS: streamed={streamed_kib} KiB "
            f"buffered={buffered_kib} KiB "
            f"(buffered - streamed = {buffered_kib - streamed_kib} KiB); "
            f"elapsed: streamed={streamed_s:.3f}s buffered={buffered_s:.3f}s"
        )
        assert buffered_kib > streamed_kib
