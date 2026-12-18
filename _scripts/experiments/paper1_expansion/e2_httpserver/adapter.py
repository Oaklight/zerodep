"""E2 proof-of-concept adapter: httpserver vs. flask, GET /text, lifecycle timing.

See CONTRACT.md in this directory for the fairness rules and what is
predeclared as NOT comparable. Read-only against module source; does not
modify httpserver.py or flask.
"""

import asyncio
import http.client
import json
import os
import statistics
import sys
import threading
import time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
sys.path.insert(0, os.path.join(ROOT, "httpserver"))

from httpserver import App, Response  # noqa: E402

import flask  # noqa: E402
from werkzeug.serving import make_server as werkzeug_make_server  # noqa: E402

N_REQUESTS = 200
N_WARMUP = 20
BODY = "Hello, World!"
BODY_BYTES = BODY.encode()


# ---- server setup: content-type pinned to text/plain on both sides ----


def _make_zerodep_app():
    app = App()

    @app.get("/text")
    async def text(request):
        return Response(body=BODY, status_code=200, content_type="text/plain")

    return app


def _start_zerodep(app):
    ready = threading.Event()

    def _run():
        async def _start():
            app._shutdown_event = asyncio.Event()
            server = await asyncio.start_server(app._handle_connection, "127.0.0.1", 0)
            app._server = server
            addrs = server.sockets[0].getsockname()
            app.host = addrs[0]
            app.port = addrs[1]
            ready.set()
            async with server:
                await app._shutdown_event.wait()

        asyncio.run(_start())

    thread = threading.Thread(target=_run, daemon=True)
    thread.start()
    ready.wait(timeout=5)
    return app, thread


def _make_flask_app():
    app = flask.Flask(__name__)

    @app.get("/text")
    def text():
        # Default flask behavior for a bare string return is text/html;
        # pinned explicitly here to neutralize the E1 content-type
        # discrepancy before timing (see CONTRACT.md "Fairness requirements").
        return flask.Response(BODY, mimetype="text/plain")

    return app


def _start_flask(app):
    server = werkzeug_make_server("127.0.0.1", 0, app)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, port, thread


# ---- client-side timed stages (stdlib http.client, symmetric for both sides) ----


def _one_request(conn_factory, host, port, persistent_conn=None):
    """Perform one GET /text and return (elapsed_seconds, status, body, content_type)."""
    t0 = time.perf_counter()
    if persistent_conn is not None:
        conn = persistent_conn
    else:
        conn = conn_factory(host, port, timeout=5)
    conn.request("GET", "/text")
    resp = conn.getresponse()
    body = resp.read()
    status = resp.status
    ctype = resp.getheader("Content-Type")
    if persistent_conn is None:
        conn.close()
    t1 = time.perf_counter()
    return t1 - t0, status, body, ctype


def _measure(host, port, variant, n=N_REQUESTS, warmup=N_WARMUP):
    raw = []
    statuses = set()
    ctypes = set()
    bodies_ok = True

    if variant == "oneshot":
        for i in range(n + warmup):
            elapsed, status, body, ctype = _one_request(http.client.HTTPConnection, host, port)
            statuses.add(status)
            ctypes.add(ctype)
            if body != BODY_BYTES:
                bodies_ok = False
            if i >= warmup:
                raw.append(elapsed)
    elif variant == "persistent":
        conn = http.client.HTTPConnection(host, port, timeout=5)
        conn.connect()
        for i in range(n + warmup):
            elapsed, status, body, ctype = _one_request(None, host, port, persistent_conn=conn)
            statuses.add(status)
            ctypes.add(ctype)
            if body != BODY_BYTES:
                bodies_ok = False
            if i >= warmup:
                raw.append(elapsed)
        conn.close()
    else:
        raise ValueError(variant)

    return {
        "n": n,
        "warmup_discarded": warmup,
        "raw_seconds": raw,
        "mean_seconds": statistics.mean(raw),
        "median_seconds": statistics.median(raw),
        "stdev_seconds": statistics.stdev(raw) if len(raw) > 1 else 0.0,
        "statuses_seen": sorted(statuses),
        "content_types_seen": sorted(c for c in ctypes if c is not None),
        "body_matched_contract": bodies_ok,
    }


def main():
    results = {}

    # zerodep
    z_app = _make_zerodep_app()
    z_app_obj, z_thread = _start_zerodep(z_app)
    try:
        for variant in ("oneshot", "persistent"):
            results[f"zerodep.{variant}"] = _measure(z_app_obj.host, z_app_obj.port, variant)
    finally:
        z_app_obj.shutdown()
        z_thread.join(timeout=2)

    # flask
    f_app = _make_flask_app()
    f_server, f_port, f_thread = _start_flask(f_app)
    try:
        for variant in ("oneshot", "persistent"):
            results[f"flask.{variant}"] = _measure("127.0.0.1", f_port, variant)
    finally:
        f_server.shutdown()
        f_thread.join(timeout=2)

    out_dir = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(out_dir, "results.json"), "w") as fh:
        json.dump(results, fh, indent=2)

    with open(os.path.join(out_dir, "results.csv"), "w") as fh:
        fh.write("side,variant,n,warmup_discarded,mean_seconds,median_seconds,stdev_seconds,statuses_seen,content_types_seen,body_matched_contract\n")
        for key, r in results.items():
            side, variant = key.split(".")
            fh.write(
                f"{side},{variant},{r['n']},{r['warmup_discarded']},"
                f"{r['mean_seconds']:.9f},{r['median_seconds']:.9f},{r['stdev_seconds']:.9f},"
                f"\"{r['statuses_seen']}\",\"{r['content_types_seen']}\",{r['body_matched_contract']}\n"
            )

    for key, r in results.items():
        print(
            f"{key}: mean={r['mean_seconds']*1e6:.1f}us median={r['median_seconds']*1e6:.1f}us "
            f"content_types={r['content_types_seen']} body_ok={r['body_matched_contract']}"
        )


if __name__ == "__main__":
    main()
