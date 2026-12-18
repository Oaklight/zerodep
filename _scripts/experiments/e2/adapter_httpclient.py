"""Controlled loopback GET workloads for E2; never launch measurements on import."""

import asyncio
import hashlib
import importlib
import json
import sys
import threading
import time
from collections import Counter
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from e2_common import Ineligible

CELLS = {
    "TestSyncGet": (False, False),
    "TestSyncClientGet": (False, True),
    "TestAsyncGet": (True, False),
    "TestAsyncClientGet": (True, True),
}
# Explicit authority header lets workers bind different ephemeral loopback ports
# while receiving identical HTTP fields. Never route by the Host header.
HEADERS = {
    "Host": "127.0.0.1",
    "User-Agent": "E2/1",
    "Accept": "application/json",
    "Accept-Encoding": "identity",
    "Connection": "keep-alive",
}
BODY = b'{"fixture":"e2","ok":true}\n'
MIME = "application/json"
EXPECTED_REQUEST = (
    "GET",
    "/get",
    "HTTP/1.1",
    tuple(sorted((k.lower(), v) for k, v in HEADERS.items())),
)


class _Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    disable_nagle_algorithm = True

    def setup(self):
        super().setup()
        self.connection_id = self.server.accepted_ids.pop(self.connection)

    def do_GET(self):
        signature = (
            self.command,
            self.path,
            self.request_version,
            tuple(sorted((k.lower(), v) for k, v in self.headers.raw_items())),
        )
        self.server.requests[signature] += 1
        self.server.per_connection[self.connection_id] += 1
        self.send_response_only(200)
        self.send_header("Content-Type", MIME)
        self.send_header("Content-Length", str(len(BODY)))
        self.end_headers()
        self.wfile.write(BODY)

    def log_message(self, *args):
        pass


class _Server(ThreadingHTTPServer):
    def __init__(self):
        self.accept_count = 0
        self.accepted_ids = {}
        self.requests = Counter()
        self.per_connection = Counter()
        super().__init__(("127.0.0.1", 0), _Handler)

    def get_request(self):
        sock, addr = super().get_request()
        self.accept_count += 1
        self.accepted_ids[sock] = self.accept_count
        return sock, addr


def _origin(module, root):
    path = Path(module.__file__).resolve()
    if not path.is_relative_to(root):
        raise RuntimeError(f"unstaged {module.__name__} at {path}")
    return {"path": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


class _Get:
    def __init__(self, root, operation, variant):
        self.asynchronous, self.persistent = CELLS[operation]
        self.root = root.resolve(strict=True)
        sys.path.insert(0, str(self.root))
        self.module = importlib.import_module(
            "vend.httpclient" if variant == "vendor" else "httpx"
        )
        _origin(self.module, self.root)
        self.options = dict(
            headers=HEADERS.copy(), proxy=None, follow_redirects=False, timeout=5.0
        )
        if variant == "httpx":
            if self.module.__version__ != "0.28.1":
                raise RuntimeError("E2 requires httpx 0.28.1")
            self.options["trust_env"] = False
        self.server = _Server()
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.url = f"http://127.0.0.1:{self.server.server_port}/get"
        self.calls = 0
        self.client = self.loop = self.last = None
        try:
            if self.persistent:
                if self.asynchronous:
                    self.loop = asyncio.new_event_loop()
                    self.client = self.module.AsyncClient(**self.options)
                    self.loop.run_until_complete(self.client.__aenter__())
                    self.sample = self._sample
                else:
                    self.client = self.module.Client(**self.options)
                    self.client.__enter__()
                self.call()  # Warm the actual connection before any observation.
        except BaseException:
            self.close()
            raise

    def _read(self, response):
        self.last = response
        self.calls += 1
        return response.content

    async def _async_once(self):
        async with self.module.AsyncClient(**self.options) as client:
            return self._read(await client.get(self.url))

    async def _async_reuse(self):
        return self._read(await self.client.get(self.url))

    def call(self):
        if self.asynchronous:
            if self.persistent:
                return self.loop.run_until_complete(self._async_reuse())
            return asyncio.run(self._async_once())
        if self.persistent:
            return self._read(self.client.get(self.url))
        with self.module.Client(**self.options) as client:
            return self._read(client.get(self.url))

    def _sample(self, iterations):
        async def sample():
            start = time.perf_counter_ns()
            for _ in range(iterations):
                await self._async_reuse()
            return time.perf_counter_ns() - start

        return self.loop.run_until_complete(sample())

    def check(self):
        # Two untimed requests distinguish one-shot from reuse on the first check.
        for _ in range(2):
            body = self.call()
            actual = self.last.status_code, self.last.headers.get("Content-Type"), body
            if actual != (200, MIME, BODY):
                raise Ineligible(f"response mismatch: {actual!r}")
        server = self.server
        evidence = dict(
            requests=self.calls,
            accepted=server.accept_count,
            requests_per_connection_histogram=dict(
                Counter(server.per_connection.values())
            ),
            observed_signatures=[
                [sig, count] for sig, count in server.requests.items()
            ],
            response_status=self.last.status_code,
            content_type=MIME,
            response_hex=BODY.hex(),
        )
        expected_connections = 1 if self.persistent else self.calls
        if (
            server.requests != {EXPECTED_REQUEST: self.calls}
            or server.accept_count != expected_connections
            or len(server.per_connection) != expected_connections
        ):
            raise Ineligible(f"request or connection mismatch: {evidence}")
        origins = {self.module.__name__: _origin(self.module, self.root)}
        if self.module.__name__ == "httpx":
            for name in ("httpcore", "h11"):
                origins[name] = _origin(sys.modules[name], self.root)
        fixture = json.dumps(
            [EXPECTED_REQUEST, 200, MIME, BODY.hex()], separators=(",", ":")
        ).encode()
        return dict(
            fixture_hash=hashlib.sha256(fixture).hexdigest(),
            origins=origins,
            result_hash=hashlib.sha256(
                json.dumps(
                    [
                        self.last.status_code,
                        self.last.headers.get("Content-Type"),
                        self.last.content.hex(),
                    ],
                    separators=(",", ":"),
                ).encode()
            ).hexdigest(),
            contract_id="loopback-http11-get-v1",
            async_client=self.asynchronous,
            persistent=self.persistent,
            **evidence,
        )

    def close(self):
        try:
            if self.client is not None:
                if self.asynchronous:
                    self.loop.run_until_complete(
                        self.client.__aexit__(None, None, None)
                    )
                else:
                    self.client.__exit__(None, None, None)
        finally:
            if self.loop is not None:
                self.loop.close()
            self.server.shutdown()
            self.server.server_close()
            self.thread.join()


def prepare(ctx, operation, variant):
    """Create one fresh GET cell; the caller owns cleanup and Phase C lock checks."""
    if variant not in ("vendor", "httpx"):
        raise ValueError(variant)
    return _Get(
        Path(ctx) / "work" / "deploy" / "httpclient" / variant, operation, variant
    )
