"""Correctness tests for zerodep httpserver module."""

import asyncio
import copy
import json
import logging
import os
import pickle
import signal
import stat
import subprocess
import sys
import threading
import time
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

import pytest

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "httpclient"))

import httpserver
from httpclient import delete, get, patch, post, put
from httpserver import (
    App,
    Headers,
    HTTPException,
    JSONResponse,
    Request,
    Response,
    State,
    StreamingResponse,
    _coerce_response,
    _compile_route,
    _resolve_static_file,
    abort,
    serve,
)

# ── Unit Tests ───────────────────────────────────────────────────────────────


class TestRequest:
    """Request parsing and accessors."""

    def test_json(self):
        req = Request("POST", "/", "", {}, b'{"key": "val"}', ("127.0.0.1", 0))
        assert req.json() == {"key": "val"}
        # cached
        assert req.json() is req.json()

    def test_text(self):
        req = Request("GET", "/", "", {}, b"hello", ("127.0.0.1", 0))
        assert req.text() == "hello"

    def test_form(self):
        req = Request("POST", "/", "", {}, b"a=1&b=2&b=3", ("127.0.0.1", 0))
        form = req.form()
        assert form["a"] == ["1"]
        assert form["b"] == ["2", "3"]

    def test_query_params(self):
        req = Request("GET", "/", "x=1&y=2&y=3", {}, b"", ("127.0.0.1", 0))
        assert req.query_params["x"] == ["1"]
        assert req.query_params["y"] == ["2", "3"]


class TestResponse:
    """Response construction."""

    def test_str_body(self):
        r = Response(body="hello")
        assert r.body == b"hello"

    def test_bytes_body(self):
        r = Response(body=b"\x00\x01")
        assert r.body == b"\x00\x01"

    def test_content_type(self):
        r = Response(body="x", content_type="text/html")
        assert r.headers["Content-Type"] == "text/html"

    def test_json_response(self):
        r = JSONResponse({"a": 1})
        data = json.loads(r.body)
        assert data == {"a": 1}
        assert "application/json" in r.headers["Content-Type"]

    def test_json_response_unicode(self):
        r = JSONResponse({"msg": "你好"})
        assert "你好" in r.body.decode("utf-8")

    def test_json_response_rejects_non_finite_floats(self):
        """NaN/Infinity are not valid JSON; refuse to emit them."""
        for value in (float("nan"), float("inf"), float("-inf")):
            with pytest.raises(ValueError, match="JSON compliant"):
                JSONResponse({"x": value})
            with pytest.raises(ValueError, match="JSON compliant"):
                JSONResponse([1.0, {"nested": value}])

    def test_json_response_allow_nan_opt_in(self):
        """Callers who really want Python's constants can opt in."""
        r = JSONResponse({"x": float("nan")}, allow_nan=True)
        assert b"NaN" in r.body

    def test_json_response_finite_floats_unchanged(self):
        r = JSONResponse({"a": 0.5, "b": -0.0, "c": 1e308})
        assert json.loads(r.body) == {"a": 0.5, "b": -0.0, "c": 1e308}

    def test_421_reason_phrase(self):
        class _Writer:
            data = b""

            def write(self, data):
                self.data += data

            async def drain(self):
                pass

        writer = _Writer()
        asyncio.run(Response(body=b"", status_code=421)._write(writer))
        assert writer.data.startswith(b"HTTP/1.1 421 Misdirected Request\r\n")


class TestCoerceResponse:
    """Handler return value coercion."""

    def test_none(self):
        r = _coerce_response(None)
        assert r.status_code == 204

    def test_dict(self):
        r = _coerce_response({"a": 1})
        assert isinstance(r, JSONResponse)
        assert json.loads(r.body) == {"a": 1}

    def test_str(self):
        r = _coerce_response("hello")
        assert r.body == b"hello"

    def test_bytes(self):
        r = _coerce_response(b"\x00")
        assert r.body == b"\x00"

    def test_tuple2(self):
        r = _coerce_response(({"ok": True}, 201))
        assert r.status_code == 201

    def test_tuple3(self):
        r = _coerce_response(("ok", 200, {"X-Custom": "val"}))
        assert r.headers["X-Custom"] == "val"

    def test_response_passthrough(self):
        orig = Response(body="x")
        assert _coerce_response(orig) is orig

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            _coerce_response(12345)


class TestRouteCompilation:
    """Path pattern to regex compilation."""

    def test_static_path(self):
        pattern, names, _ = _compile_route("/hello")
        assert names == []
        assert pattern.match("/hello")
        assert not pattern.match("/other")

    def test_str_param(self):
        pattern, names, converters = _compile_route("/users/<name>")
        assert names == ["name"]
        m = pattern.match("/users/alice")
        assert m
        assert converters[0](m.group(1)) == "alice"

    def test_int_param(self):
        pattern, names, converters = _compile_route("/users/<int:id>")
        assert names == ["id"]
        m = pattern.match("/users/42")
        assert m
        assert converters[0](m.group(1)) == 42

    def test_float_param(self):
        pattern, names, converters = _compile_route("/price/<float:amount>")
        m = pattern.match("/price/3.14")
        assert m
        assert converters[0](m.group(1)) == pytest.approx(3.14)

    def test_path_param(self):
        pattern, names, converters = _compile_route("/files/<path:filepath>")
        m = pattern.match("/files/a/b/c.txt")
        assert m
        assert converters[0](m.group(1)) == "a/b/c.txt"

    def test_multiple_params(self):
        pattern, names, _ = _compile_route("/users/<int:uid>/posts/<int:pid>")
        assert names == ["uid", "pid"]
        m = pattern.match("/users/1/posts/99")
        assert m
        assert m.groups() == ("1", "99")

    def test_unknown_type(self):
        with pytest.raises(ValueError, match="Unknown"):
            _compile_route("/x/<badtype:y>")


class TestHTTPException:
    """Exception and abort helper."""

    def test_exception_message(self):
        exc = HTTPException(404)
        assert exc.status_code == 404
        assert exc.message == "Not Found"

    def test_custom_message(self):
        exc = HTTPException(400, "Invalid input")
        assert exc.message == "Invalid input"

    def test_abort(self):
        with pytest.raises(HTTPException) as exc_info:
            abort(403, "Forbidden")
        assert exc_info.value.status_code == 403


# ── Integration Tests (require running server) ──────────────────────────────


class TestBasicRouting:
    """Basic GET/POST/PUT/DELETE/PATCH routing."""

    def test_get_json(self, server_url):
        r = get(f"{server_url}/status")
        assert r.status_code == 200
        assert r.json() == {"status": "ok"}

    def test_get_text(self, server_url):
        r = get(f"{server_url}/text")
        assert r.status_code == 200
        assert r.text == "Hello, World!"

    def test_get_bytes(self, server_url):
        r = get(f"{server_url}/bytes")
        assert r.status_code == 200
        assert r.content == b"\x00\x01\x02"

    def test_none_204(self, server_url):
        r = get(f"{server_url}/none")
        assert r.status_code == 204

    def test_tuple2_status(self, server_url):
        r = get(f"{server_url}/tuple2")
        assert r.status_code == 201
        assert r.json()["created"] is True

    def test_tuple3_headers(self, server_url):
        r = get(f"{server_url}/tuple3")
        assert r.status_code == 200
        assert r.headers.get("x-custom") == "test-value"

    def test_post_json(self, server_url):
        r = post(f"{server_url}/echo", json={"msg": "hi"})
        assert r.status_code == 200
        data = r.json()
        assert data["body"] == {"msg": "hi"}
        assert data["method"] == "POST"

    def test_put_json(self, server_url):
        r = put(f"{server_url}/echo", json={"msg": "updated"})
        assert r.status_code == 200
        assert r.json()["method"] == "PUT"

    def test_delete(self, server_url):
        r = delete(f"{server_url}/echo")
        assert r.status_code == 200
        assert r.json()["method"] == "DELETE"

    def test_patch_json(self, server_url):
        r = patch(f"{server_url}/echo", json={"field": "val"})
        assert r.status_code == 200
        assert r.json()["method"] == "PATCH"

    def test_response_obj(self, server_url):
        r = get(f"{server_url}/response-obj")
        assert r.status_code == 200
        assert r.text == "custom"
        assert "text/html" in r.headers.get("content-type", "")


class TestPathParams:
    """Dynamic path parameter extraction."""

    def test_int_param(self, server_url):
        r = get(f"{server_url}/users/42")
        assert r.json() == {"id": 42}

    def test_path_param(self, server_url):
        r = get(f"{server_url}/files/a/b/c.txt")
        assert r.json() == {"path": "a/b/c.txt"}


class TestQueryParams:
    """Query string parsing."""

    def test_query(self, server_url):
        r = get(f"{server_url}/query?x=1&y=2&y=3")
        params = r.json()["params"]
        assert params["x"] == ["1"]
        assert params["y"] == ["2", "3"]


class TestHeaders:
    """Request header handling."""

    def test_custom_header(self, server_url):
        r = get(f"{server_url}/headers", headers={"X-Test": "hello"})
        assert r.json()["x-test"] == "hello"


class TestFormData:
    """URL-encoded form body."""

    def test_form(self, server_url):
        r = post(
            f"{server_url}/form",
            data="a=1&b=2",
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )
        form = r.json()["form"]
        assert form["a"] == ["1"]
        assert form["b"] == ["2"]


class TestSyncHandler:
    """Sync (non-async) handler support."""

    def test_sync(self, server_url):
        r = get(f"{server_url}/sync")
        assert r.json() == {"sync": True}


class TestErrorHandling:
    """Error responses."""

    def test_404(self, server_url):
        r = get(f"{server_url}/nonexistent")
        assert r.status_code == 404

    def test_405(self, server_url):
        r = post(f"{server_url}/status")
        assert r.status_code == 405
        assert "Allow" in r.headers or "allow" in r.headers

    def test_abort_404(self, server_url):
        r = get(f"{server_url}/error/404")
        assert r.status_code == 404
        assert r.json()["error"] == "Custom not found"

    def test_500(self, server_url):
        r = get(f"{server_url}/error/500")
        assert r.status_code == 500
        assert "error" in r.json()


class TestStaticFiles:
    """Static file serving."""

    def test_text_file(self, server_url):
        r = get(f"{server_url}/static/hello.txt")
        assert r.status_code == 200
        assert r.text == "hello world"
        assert "text/plain" in r.headers.get("content-type", "")

    def test_json_file(self, server_url):
        r = get(f"{server_url}/static/data.json")
        assert r.status_code == 200
        assert r.json() == {"key": "value"}

    def test_nested_file(self, server_url):
        r = get(f"{server_url}/static/sub/nested.txt")
        assert r.status_code == 200
        assert r.text == "nested content"

    def test_missing_file(self, server_url):
        r = get(f"{server_url}/static/nope.txt")
        assert r.status_code == 404

    def test_traversal(self, server_url):
        r = get(f"{server_url}/static/../../../etc/passwd")
        assert r.status_code == 404


class TestStaticContainment:
    """Static roots and URL prefixes enforce path-component containment."""

    def test_sibling_with_same_string_prefix_is_not_served(self, tmp_path):
        base = tmp_path / "static"
        sibling = tmp_path / "static-secret"
        base.mkdir()
        sibling.mkdir()
        (base / "public.txt").write_text("public")
        (sibling / "secret.txt").write_text("secret")

        assert _resolve_static_file("/static/public.txt", "/static", str(base))
        assert (
            _resolve_static_file(
                "/static/../static-secret/secret.txt", "/static", str(base)
            )
            is None
        )

    def test_percent_decoded_traversal_is_not_served(self, tmp_path):
        from urllib.parse import unquote

        base = tmp_path / "http"
        sibling = tmp_path / "httpclient"
        base.mkdir()
        sibling.mkdir()
        secret = sibling / "secret.txt"
        secret.write_text("secret")
        path = unquote("/static/%2e%2e/httpclient/secret.txt")

        assert _resolve_static_file(path, "/static", str(base)) is None

    def test_symlink_escaping_root_is_not_served(self, tmp_path):
        base = tmp_path / "static"
        outside = tmp_path / "outside"
        base.mkdir()
        outside.mkdir()
        secret = outside / "secret.txt"
        secret.write_text("secret")
        link = base / "link.txt"
        try:
            link.symlink_to(secret)
        except (OSError, NotImplementedError) as exc:
            pytest.skip(f"symlinks unavailable: {exc}")

        assert _resolve_static_file("/static/link.txt", "/static", str(base)) is None

    def test_legitimate_root_and_nested_files_remain_available(self, tmp_path):
        base = tmp_path / "static"
        nested = base / "nested"
        nested.mkdir(parents=True)
        (base / "root.txt").write_text("root")
        (nested / "child.txt").write_text("child")

        assert _resolve_static_file("/static/root.txt", "/static", str(base))
        assert _resolve_static_file("/static/nested/child.txt", "/static", str(base))

    def test_url_prefix_requires_a_path_segment(self, tmp_path):
        base = tmp_path / "static"
        base.mkdir()
        (base / "file.txt").write_text("content")

        assert _resolve_static_file("/static/file.txt", "/static", str(base))
        assert _resolve_static_file("/staticity/file.txt", "/static", str(base)) is None

    def test_missing_and_directory_paths_return_none(self, tmp_path):
        base = tmp_path / "static"
        base.mkdir()

        assert _resolve_static_file("/static/missing.txt", "/static", str(base)) is None
        assert _resolve_static_file("/static", "/static", str(base)) is None
        assert _resolve_static_file("/static/", "/static", str(base)) is None


class TestStreaming:
    """Streaming responses (SSE and chunked)."""

    def test_sse_stream(self, server_url):
        r = get(f"{server_url}/sse")
        assert r.status_code == 200
        assert "text/event-stream" in r.headers.get("content-type", "")
        text = r.text
        for i in range(3):
            assert f"data: event-{i}" in text

    def test_chunked_stream(self, server_url):
        r = get(f"{server_url}/stream-chunked")
        assert r.status_code == 200
        text = r.text
        for i in range(3):
            assert f"chunk-{i}" in text


class _MockWriter:
    """Minimal writer stub for StreamingResponse tests."""

    def write(self, data):
        pass

    async def drain(self):
        pass


class TestStreamingBackground:
    """StreamingResponse background callback."""

    def test_sync_background_called(self):
        called = []

        async def gen():
            yield "hello"

        resp = StreamingResponse(gen(), background=lambda: called.append("done"))

        async def _run():
            await resp._write(_MockWriter())
            assert called == ["done"]

        asyncio.run(_run())

    def test_async_background_called(self):
        called = []

        async def gen():
            yield "hello"

        async def on_complete():
            called.append("async_done")

        resp = StreamingResponse(gen(), background=on_complete)

        async def _run():
            await resp._write(_MockWriter())
            assert called == ["async_done"]

        asyncio.run(_run())

    def test_background_called_after_generator_completes(self):
        order = []

        async def gen():
            for i in range(3):
                order.append(f"chunk-{i}")
                yield f"data-{i}"

        def on_complete():
            order.append("background")

        resp = StreamingResponse(gen(), background=on_complete)

        async def _run():
            await resp._write(_MockWriter())
            assert order == ["chunk-0", "chunk-1", "chunk-2", "background"]

        asyncio.run(_run())

    def test_background_not_called_when_none(self):
        async def gen():
            yield "hello"

        resp = StreamingResponse(gen())
        assert resp.background is None

        async def _run():
            await resp._write(_MockWriter())

        asyncio.run(_run())

    def test_background_exception_suppressed(self):
        async def gen():
            yield "hello"

        def bad_callback():
            raise ValueError("boom")

        resp = StreamingResponse(gen(), background=bad_callback)

        async def _run():
            await resp._write(_MockWriter())

        asyncio.run(_run())

    def test_background_called_after_generator_error(self):
        called = []

        async def gen():
            yield "ok"
            raise RuntimeError("generator error")

        resp = StreamingResponse(gen(), background=lambda: called.append("done"))

        async def _run():
            with pytest.raises(RuntimeError, match="generator error"):
                await resp._write(_MockWriter())
            assert called == ["done"]

        asyncio.run(_run())


class TestMiddleware:
    """Before/after request middleware hooks."""

    def test_before_after_request(self):
        """Test middleware hooks with a fresh app."""
        app = App()
        log = []

        @app.before_request
        async def before(request):
            log.append("before")

        @app.get("/mid")
        async def handler(request):
            log.append("handler")
            return {"ok": True}

        @app.after_request
        async def after(request, response):
            log.append("after")
            if isinstance(response, Response):
                response.headers["X-After"] = "yes"
            return response

        async def _test():
            req = Request("GET", "/mid", "", {}, b"", ("127.0.0.1", 0), app=app)
            resp = await app._dispatch(req)
            assert log == ["before", "handler", "after"]
            assert isinstance(resp, Response)
            assert resp.headers["X-After"] == "yes"

        asyncio.run(_test())

    def test_before_request_shortcircuit(self):
        """before_request returning a Response skips the handler."""
        app = App()

        @app.before_request
        async def auth_check(request):
            return JSONResponse({"error": "unauthorized"}, status_code=401)

        @app.get("/protected")
        async def protected(request):
            return {"secret": True}

        async def _test():
            req = Request("GET", "/protected", "", {}, b"", ("127.0.0.1", 0), app=app)
            resp = await app._dispatch(req)
            assert resp.status_code == 401

        asyncio.run(_test())

    def test_errorhandler(self):
        """Custom error handler."""
        app = App()

        @app.errorhandler(404)
        async def custom_404(request, exc):
            return JSONResponse({"custom": "not found"}, status_code=404)

        async def _test():
            req = Request("GET", "/nope", "", {}, b"", ("127.0.0.1", 0), app=app)
            resp = await app._dispatch(req)
            assert resp.status_code == 404
            assert json.loads(resp.body)["custom"] == "not found"

        asyncio.run(_test())

    def test_after_request_runs_for_404_and_405(self):
        """Rejections produced outside a handler still reach the hooks."""
        app = App()
        seen = []

        @app.get("/ok")
        async def ok(request):
            return {"ok": True}

        @app.after_request
        async def mark(request, response):
            seen.append(request.path)
            response.headers["X-Marker"] = "1"
            return response

        async def _test():
            for method, path, status in (
                ("GET", "/missing", 404),
                ("POST", "/ok", 405),
            ):
                req = Request(method, path, "", {}, b"", ("127.0.0.1", 0), app=app)
                resp = await app._dispatch(req)
                assert resp.status_code == status
                assert resp.headers["X-Marker"] == "1"

        asyncio.run(_test())
        assert seen == ["/missing", "/ok"]

    def test_after_request_runs_for_static_files(self, tmp_path):
        """Static responses pass through the after-request hooks too."""
        (tmp_path / "hello.txt").write_text("hi", encoding="utf-8")
        app = App()
        app.static("/assets", str(tmp_path))

        @app.after_request
        async def mark(request, response):
            response.headers["X-Marker"] = "1"
            return response

        async def _test():
            req = Request(
                "GET",
                "/assets/hello.txt",
                "",
                {},
                b"",
                ("127.0.0.1", 0),
                app=app,
            )
            resp = await app._dispatch(req)
            assert resp.status_code == 200
            assert resp.headers["X-Marker"] == "1"

        asyncio.run(_test())

    def test_after_request_runs_for_before_request_shortcircuit(self):
        """A before-hook response also passes through the after-hooks."""
        app = App()

        @app.before_request
        async def auth_check(request):
            return JSONResponse({"error": "unauthorized"}, status_code=401)

        @app.after_request
        async def mark(request, response):
            response.headers["X-Marker"] = "1"
            return response

        async def _test():
            req = Request("GET", "/any", "", {}, b"", ("127.0.0.1", 0), app=app)
            resp = await app._dispatch(req)
            assert resp.status_code == 401
            assert resp.headers["X-Marker"] == "1"

        asyncio.run(_test())

    def test_after_request_runs_once_per_response(self):
        """Routing must not run the hooks twice now that dispatch owns them."""
        app = App()
        calls = []

        @app.get("/ok")
        async def ok(request):
            return {"ok": True}

        @app.after_request
        async def count(request, response):
            calls.append(request.path)
            return response

        async def _test():
            req = Request("GET", "/ok", "", {}, b"", ("127.0.0.1", 0), app=app)
            await app._dispatch(req)

        asyncio.run(_test())
        assert calls == ["/ok"]


class TestRequestState:
    """Per-request State namespace."""

    def test_set_and_get_attribute(self):
        """State allows arbitrary attribute set/get."""
        state = State()
        state.foo = "bar"
        state.count = 42
        assert state.foo == "bar"
        assert state.count == 42

    def test_missing_attribute_raises(self):
        """Accessing an unset attribute raises AttributeError."""
        state = State()
        with pytest.raises(AttributeError):
            _ = state.no_such_attr

    def test_repr_empty(self):
        """Empty State has a clean repr."""
        state = State()
        assert repr(state) == "State()"

    def test_repr_with_attrs(self):
        """State repr shows stored attributes."""
        state = State()
        state.x = 1
        r = repr(state)
        assert r.startswith("State(")
        assert "x=1" in r

    def test_equality(self):
        """Two State objects with the same attributes are equal."""
        a = State()
        a.x = 1
        a.y = "hello"
        b = State()
        b.x = 1
        b.y = "hello"
        assert a == b

    def test_inequality(self):
        """State objects with different attributes are not equal."""
        a = State()
        a.x = 1
        b = State()
        b.x = 2
        assert a != b

    def test_equality_not_implemented_for_other_types(self):
        """State.__eq__ returns NotImplemented for non-State objects."""
        state = State()
        assert state != "not a state"
        assert state.__eq__("not a state") is NotImplemented

    def test_request_has_fresh_state(self):
        """Each Request gets its own fresh State instance."""
        req = Request("GET", "/", "", {}, b"", ("127.0.0.1", 0))
        assert isinstance(req.state, State)
        assert repr(req.state) == "State()"

    def test_each_request_gets_independent_state(self):
        """Two requests do not share state."""
        req1 = Request("GET", "/", "", {}, b"", ("127.0.0.1", 0))
        req2 = Request("GET", "/", "", {}, b"", ("127.0.0.1", 0))
        req1.state.marker = "req1"
        assert not hasattr(req2.state, "marker")

    def test_state_in_before_request_middleware(self):
        """State set in before_request is visible in the handler."""
        app = App()
        observed = {}

        @app.before_request
        async def inject(request):
            request.state.injected = "hello"

        @app.get("/check")
        async def handler(request):
            observed["value"] = request.state.injected
            return {"ok": True}

        async def _test():
            req = Request("GET", "/check", "", {}, b"", ("127.0.0.1", 0), app=app)
            await app._dispatch(req)
            assert observed["value"] == "hello"

        asyncio.run(_test())

    def test_state_persists_across_middleware_and_handler(self):
        """State survives from before_request through handler to after_request."""
        app = App()
        log = []

        @app.before_request
        async def before(request):
            request.state.trace = ["before"]

        @app.get("/traced")
        async def handler(request):
            request.state.trace.append("handler")
            return {"ok": True}

        @app.after_request
        async def after(request, response):
            request.state.trace.append("after")
            log.extend(request.state.trace)
            return response

        async def _test():
            req = Request("GET", "/traced", "", {}, b"", ("127.0.0.1", 0), app=app)
            await app._dispatch(req)
            assert log == ["before", "handler", "after"]

        asyncio.run(_test())


class TestLifespan:
    """Lifespan event hooks (on_startup / on_shutdown)."""

    def test_sync_startup(self):
        """Sync startup hook is called."""
        app = App()
        called = []

        @app.on_startup
        def init():
            called.append("started")

        asyncio.run(app._run_startup_hooks())
        assert called == ["started"]

    def test_async_startup(self):
        """Async startup hook is called."""
        app = App()
        called = []

        @app.on_startup
        async def init():
            called.append("async_started")

        asyncio.run(app._run_startup_hooks())
        assert called == ["async_started"]

    def test_sync_shutdown(self):
        """Sync shutdown hook is called."""
        app = App()
        called = []

        @app.on_shutdown
        def cleanup():
            called.append("stopped")

        asyncio.run(app._run_shutdown_hooks())
        assert called == ["stopped"]

    def test_async_shutdown(self):
        """Async shutdown hook is called."""
        app = App()
        called = []

        @app.on_shutdown
        async def cleanup():
            called.append("async_stopped")

        asyncio.run(app._run_shutdown_hooks())
        assert called == ["async_stopped"]

    def test_startup_order(self):
        """Startup hooks run in registration order."""
        app = App()
        order = []

        @app.on_startup
        def first():
            order.append(1)

        @app.on_startup
        async def second():
            order.append(2)

        @app.on_startup
        def third():
            order.append(3)

        asyncio.run(app._run_startup_hooks())
        assert order == [1, 2, 3]

    def test_shutdown_reverse_order(self):
        """Shutdown hooks run in reverse registration order (LIFO)."""
        app = App()
        order = []

        @app.on_shutdown
        def first():
            order.append(1)

        @app.on_shutdown
        async def second():
            order.append(2)

        @app.on_shutdown
        def third():
            order.append(3)

        asyncio.run(app._run_shutdown_hooks())
        assert order == [3, 2, 1]

    def test_startup_failure_reraises(self):
        """Startup hook failure is re-raised to prevent server start."""
        app = App()
        called = []

        @app.on_startup
        def good():
            called.append("good")

        @app.on_startup
        async def bad():
            raise RuntimeError("init failed")

        @app.on_startup
        def after_bad():
            called.append("should_not_run")

        with pytest.raises(RuntimeError, match="init failed"):
            asyncio.run(app._run_startup_hooks())

        # First hook ran, third did not
        assert called == ["good"]

    def test_shutdown_failure_continues(self):
        """Shutdown hook failure does not prevent remaining hooks."""
        app = App()
        called = []

        @app.on_shutdown
        def first():
            called.append("first")

        @app.on_shutdown
        async def bad():
            raise RuntimeError("cleanup failed")

        @app.on_shutdown
        def third():
            called.append("third")

        # No exception raised despite the failing hook
        asyncio.run(app._run_shutdown_hooks())

        # Reverse order: third, bad (fails), first — both non-failing hooks ran
        assert called == ["third", "first"]

    def test_decorators_return_original(self):
        """on_startup / on_shutdown return the original callable."""
        app = App()

        @app.on_startup
        def my_startup():
            pass

        @app.on_shutdown
        async def my_shutdown():
            pass

        assert my_startup.__name__ == "my_startup"
        assert my_shutdown.__name__ == "my_shutdown"

    def test_lifespan_integration_with_serve(self):
        """Startup and shutdown hooks fire during a full server lifecycle."""
        import threading

        app = App()
        events = []

        @app.on_startup
        async def on_start():
            events.append("startup")

        @app.on_shutdown
        async def on_stop():
            events.append("shutdown")

        @app.get("/ping")
        async def ping(request):
            return {"pong": True}

        ready = threading.Event()

        def _run():
            async def _start():
                app._shutdown_event = asyncio.Event()
                app._loop = asyncio.get_running_loop()
                await app._run_startup_hooks()
                server = await asyncio.start_server(
                    app._handle_connection, "127.0.0.1", 0
                )
                app._server = server
                addrs = server.sockets[0].getsockname()
                app.host = addrs[0]
                app.port = addrs[1]
                ready.set()
                try:
                    async with server:
                        await app._shutdown_event.wait()
                finally:
                    await app._run_shutdown_hooks()

            asyncio.run(_start())

        thread = threading.Thread(target=_run, daemon=True)
        thread.start()
        ready.wait(timeout=5)

        from httpclient import get as http_get

        r = http_get(f"http://127.0.0.1:{app.port}/ping")
        assert r.status_code == 200

        app.shutdown()
        thread.join(timeout=5)
        assert not thread.is_alive(), "Server thread did not exit in time"

        assert events == ["startup", "shutdown"]

    def test_no_hooks_is_noop(self):
        """Server works fine with no lifespan hooks registered."""
        app = App()

        async def _test():
            await app._run_startup_hooks()
            await app._run_shutdown_hooks()

        asyncio.run(_test())  # Should not raise


# ── Cookie support ──


class TestRequestCookies:
    """Request.cookies property."""

    def test_parse_cookies(self, server_url):
        """Request.cookies parses Cookie header correctly."""
        r = get(
            f"{server_url}/cookies/echo",
            headers={"Cookie": "a=1; b=hello"},
        )
        data = r.json()
        assert data["cookies"] == {"a": "1", "b": "hello"}

    def test_empty_cookies(self, server_url):
        """Request.cookies returns empty dict when no Cookie header."""
        r = get(f"{server_url}/cookies/echo")
        assert r.json()["cookies"] == {}

    def test_cookies_single(self, server_url):
        """Single cookie is parsed."""
        r = get(
            f"{server_url}/cookies/echo",
            headers={"Cookie": "session=abc123"},
        )
        assert r.json()["cookies"]["session"] == "abc123"


class TestResponseSetCookie:
    """Response.set_cookie() and delete_cookie()."""

    def test_set_single_cookie(self, server_url):
        """set_cookie sets a single Set-Cookie header."""
        r = get(f"{server_url}/cookies/set?token=xyz")
        assert "set-cookie" in r.headers or "Set-Cookie" in r.headers
        assert r.cookies["token"] == "xyz"

    def test_set_multiple_cookies(self, server_url):
        """Multiple set_cookie calls produce multiple Set-Cookie headers."""
        r = get(f"{server_url}/cookies/set?a=1&b=2")
        cookies = r.cookies
        assert cookies["a"] == "1"
        assert cookies["b"] == "2"

    def test_set_cookie_attributes(self, server_url):
        """set_cookie with httponly and samesite."""
        import http.client as hc

        url_parts = server_url.replace("http://", "").split(":")
        host, port = url_parts[0], int(url_parts[1])
        conn = hc.HTTPConnection(host, port)
        conn.request("GET", "/cookies/set-multiple?secure_test=val")
        resp = conn.getresponse()
        raw_headers = resp.getheaders()
        set_cookie_headers = [v for k, v in raw_headers if k.lower() == "set-cookie"]
        resp.read()
        conn.close()
        assert len(set_cookie_headers) >= 1
        header = set_cookie_headers[0].lower()
        assert "httponly" in header
        assert "samesite=lax" in header

    def test_delete_cookie(self, server_url):
        """delete_cookie sets Max-Age=0 and epoch expires."""
        import http.client as hc

        url_parts = server_url.replace("http://", "").split(":")
        host, port = url_parts[0], int(url_parts[1])
        conn = hc.HTTPConnection(host, port)
        conn.request("GET", "/cookies/delete?old=")
        resp = conn.getresponse()
        raw_headers = resp.getheaders()
        set_cookie_headers = [v for k, v in raw_headers if k.lower() == "set-cookie"]
        resp.read()
        conn.close()
        assert len(set_cookie_headers) >= 1
        header = set_cookie_headers[0].lower()
        assert "max-age=0" in header


def _serve(app):
    """Run *app* on its own loop in a thread; yields the base URL."""
    ready = threading.Event()
    state = {}

    def _run():
        async def _start():
            app._shutdown_event = asyncio.Event()
            server = await asyncio.start_server(app._handle_connection, "127.0.0.1", 0)
            app._server = server
            addr = server.sockets[0].getsockname()
            state["url"] = f"http://{addr[0]}:{addr[1]}"
            ready.set()
            async with server:
                await app._shutdown_event.wait()

        asyncio.run(_start())

    thread = threading.Thread(target=_run, daemon=True)
    thread.start()
    ready.wait(timeout=5)
    return state["url"]


@pytest.fixture
def hook_app_url():
    """An app whose hooks can return bodies that fail to serialize."""
    app = App()

    @app.get("/ok")
    async def ok(request):
        return {"ok": True}

    @app.get("/after")
    async def after(request):
        return {"ok": True}

    @app.get("/before")
    async def before(request):
        return {"ok": True}

    @app.get("/before-abort")
    async def before_abort(request):
        return {"ok": True}

    @app.get("/after-abort")
    async def after_abort(request):
        return {"ok": True}

    @app.after_request
    async def after_hook(request, response):
        if request.path == "/after":
            return {"x": float("nan")}
        if request.path == "/after-abort":
            raise HTTPException(403, "Forbidden")
        return None

    @app.before_request
    async def before_hook(request):
        if request.path == "/before":
            return {"x": float("inf")}
        if request.path == "/before-abort":
            raise HTTPException(401, "Not Authenticated")
        return None

    return _serve(app)


class TestHookFailures:
    """A hook runs outside the handler's guard; it must still answer."""

    def test_after_hook_non_finite_returns_500(self, hook_app_url):
        from httpclient import Client

        with Client() as c:
            r = c.get(f"{hook_app_url}/after")
        assert r.status_code == 500
        assert r.json() == {"error": "Internal Server Error"}

    def test_before_hook_non_finite_returns_500(self, hook_app_url):
        from httpclient import Client

        with Client() as c:
            r = c.get(f"{hook_app_url}/before")
        assert r.status_code == 500
        assert r.json() == {"error": "Internal Server Error"}

    def test_before_hook_http_exception_keeps_status_and_message(
        self, hook_app_url, caplog
    ):
        """A hook that aborts keeps its status; it is not flattened to 500.

        ``_handle_error`` recognises ``HTTPException`` on its own, so the
        response alone does not prove the dedicated clause ran.  What it buys
        is the absence of a traceback: an abort is control flow, not an
        unhandled exception.
        """
        from httpclient import Client

        with caplog.at_level(logging.ERROR):
            with Client() as c:
                r = c.get(f"{hook_app_url}/before-abort")
        assert r.status_code == 401
        assert r.json() == {"error": "Not Authenticated"}
        assert not [
            rec for rec in caplog.records if "before_request hook" in rec.getMessage()
        ]

    def test_after_hook_http_exception_keeps_status_and_message(
        self, hook_app_url, caplog
    ):
        """Same clause in the after-hook path: abort, no traceback."""
        from httpclient import Client

        with caplog.at_level(logging.ERROR):
            with Client() as c:
                r = c.get(f"{hook_app_url}/after-abort")
        assert r.status_code == 403
        assert r.json() == {"error": "Forbidden"}
        assert not [
            rec for rec in caplog.records if "after_request hook" in rec.getMessage()
        ]

    def test_failing_error_handler_falls_back_to_500(self):
        """A broken error page must not cost the client its response."""
        app = App()

        @app.get("/boom")
        async def boom(request):
            raise RuntimeError("boom")

        @app.errorhandler(RuntimeError)
        async def broken_handler(request, exc):
            return {"x": float("nan")}

        url = _serve(app)
        from httpclient import Client

        with Client() as c:
            r = c.get(f"{url}/boom")
        assert r.status_code == 500
        assert r.json() == {"error": "Internal Server Error"}


class TestCookieRoundTrip:
    """Full cookie round-trip through the server."""

    def test_set_then_echo(self, server_url):
        """Set cookies, then verify they echo back."""
        from httpclient import Client

        with Client() as c:
            c.get(f"{server_url}/cookies/set?session=test123")
            r = c.get(f"{server_url}/cookies/echo")
            assert r.json()["cookies"]["session"] == "test123"

    def test_set_delete_echo(self, server_url):
        """Set a cookie, delete it, verify jar removes it."""
        from httpclient import Client

        with Client() as c:
            c.get(f"{server_url}/cookies/set?temp=value")
            r1 = c.get(f"{server_url}/cookies/echo")
            assert "temp" in r1.json()["cookies"]

            c.get(f"{server_url}/cookies/delete?temp=")
            assert "temp" not in c._cookies
            r2 = c.get(f"{server_url}/cookies/echo")
            assert "temp" not in r2.json()["cookies"]


class _DisconnectWriter:
    """Mock writer that raises BrokenPipeError on the first write."""

    def __init__(self):
        self._extra = {"peername": ("127.0.0.1", 9999)}

    def get_extra_info(self, key):
        return self._extra.get(key)

    def write(self, data):
        raise BrokenPipeError("client gone")

    async def drain(self):
        raise BrokenPipeError("client gone")

    def close(self):
        pass

    async def wait_closed(self):
        pass


class _TrackingWriter:
    """Mock writer that records writes and supports drain."""

    def __init__(self):
        self._extra = {"peername": ("127.0.0.1", 9999)}
        self.data = bytearray()
        self.writes: list[bytes] = []

    def get_extra_info(self, key):
        return self._extra.get(key)

    def write(self, data):
        self.writes.append(bytes(data))
        self.data.extend(data)

    async def drain(self):
        pass

    def close(self):
        pass

    async def wait_closed(self):
        pass


def _mock_reader(raw_request: bytes):
    """Create a mock StreamReader pre-loaded with raw HTTP bytes."""
    reader = asyncio.StreamReader()
    reader.feed_data(raw_request)
    reader.feed_eof()
    return reader


class TestLifecycleSignals:
    """Request lifecycle signals."""

    def test_response_started_fires(self):
        """on_response_started fires before the response is written."""
        app = App()
        events = []

        @app.on_response_started
        async def on_start(request, response):
            events.append(("started", request.path, response.status_code))

        @app.get("/hello")
        async def handler(request):
            return "ok"

        async def _test():
            reader = _mock_reader(b"GET /hello HTTP/1.1\r\nHost: localhost\r\n\r\n")
            writer = _TrackingWriter()
            await app._handle_connection(reader, writer)
            assert events == [("started", "/hello", 200)]
            assert b"200 OK" in writer.data

        asyncio.run(_test())

    def test_response_completed_fires(self):
        """on_response_completed fires after successful response write."""
        app = App()
        events = []

        @app.on_response_completed
        async def on_done(request, response):
            events.append(("completed", request.path, response.status_code))

        @app.get("/ok")
        async def handler(request):
            return JSONResponse({"status": "ok"})

        async def _test():
            reader = _mock_reader(b"GET /ok HTTP/1.1\r\nHost: localhost\r\n\r\n")
            writer = _TrackingWriter()
            await app._handle_connection(reader, writer)
            assert events == [("completed", "/ok", 200)]

        asyncio.run(_test())

    def test_client_disconnect_fires(self):
        """on_client_disconnect fires when client disconnects mid-response."""
        app = App()
        events = []

        @app.on_client_disconnect
        async def on_disc(request):
            events.append(("disconnect", request.path))

        @app.get("/slow")
        async def handler(request):
            return "some data"

        async def _test():
            reader = _mock_reader(b"GET /slow HTTP/1.1\r\nHost: localhost\r\n\r\n")
            writer = _DisconnectWriter()
            await app._handle_connection(reader, writer)
            assert events == [("disconnect", "/slow")]

        asyncio.run(_test())

    def test_disconnect_not_completed(self):
        """on_response_completed does NOT fire on disconnect."""
        app = App()
        completed = []
        disconnected = []

        @app.on_response_completed
        async def on_done(request, response):
            completed.append(True)

        @app.on_client_disconnect
        async def on_disc(request):
            disconnected.append(True)

        @app.get("/x")
        async def handler(request):
            return "data"

        async def _test():
            reader = _mock_reader(b"GET /x HTTP/1.1\r\nHost: localhost\r\n\r\n")
            writer = _DisconnectWriter()
            await app._handle_connection(reader, writer)
            assert completed == []
            assert disconnected == [True]

        asyncio.run(_test())

    def test_streaming_response_completed(self):
        """on_response_completed fires after streaming response finishes."""
        app = App()
        events = []

        @app.on_response_completed
        async def on_done(request, response):
            events.append("completed")

        @app.get("/stream")
        async def handler(request):
            async def gen():
                yield "chunk1"
                yield "chunk2"

            return StreamingResponse(gen(), content_type="text/plain")

        async def _test():
            reader = _mock_reader(b"GET /stream HTTP/1.1\r\nHost: localhost\r\n\r\n")
            writer = _TrackingWriter()
            await app._handle_connection(reader, writer)
            assert events == ["completed"]

        asyncio.run(_test())

    def test_streaming_coalesces_a_small_chunk_frame(self):
        """A small chunk reaches the transport as one framed write."""
        app = App()

        @app.get("/stream")
        async def handler(request):
            async def gen():
                yield "a"
                yield "b"

            return StreamingResponse(gen(), content_type="text/plain")

        async def _test():
            reader = _mock_reader(b"GET /stream HTTP/1.1\r\nHost: localhost\r\n\r\n")
            writer = _TrackingWriter()
            await app._handle_connection(reader, writer)
            # The size line, payload and CRLF are one write per chunk; no
            # standalone CRLF write is left over.
            assert [w for w in writer.writes if w.startswith(b"1\r\n")] == [
                b"1\r\na\r\n",
                b"1\r\nb\r\n",
            ]
            assert b"\r\n" not in writer.writes
            assert writer.writes[-1] == b"0\r\n\r\n"

        asyncio.run(_test())

    def test_streaming_skips_an_empty_chunk(self):
        """An empty yield is a no-op, not the terminating chunk."""
        app = App()

        @app.get("/stream")
        async def handler(request):
            async def gen():
                yield "a"
                yield ""
                yield "b"

            return StreamingResponse(gen(), content_type="text/plain")

        async def _test():
            reader = _mock_reader(b"GET /stream HTTP/1.1\r\nHost: localhost\r\n\r\n")
            writer = _TrackingWriter()
            await app._handle_connection(reader, writer)
            body = bytes(writer.data)
            assert body.endswith(b"1\r\na\r\n1\r\nb\r\n0\r\n\r\n")
            # The empty yield did not write a terminator in the middle.
            assert body.count(b"0\r\n\r\n") == 1

        asyncio.run(_test())

    def test_streaming_writes_a_large_chunk_in_pieces(self):
        """A chunk above the coalesce limit is not copied into one buffer."""
        payload = "x" * (64 * 1024 + 1)
        app = App()

        @app.get("/stream")
        async def handler(request):
            async def gen():
                yield payload

            return StreamingResponse(gen(), content_type="text/plain")

        async def _test():
            reader = _mock_reader(b"GET /stream HTTP/1.1\r\nHost: localhost\r\n\r\n")
            writer = _TrackingWriter()
            await app._handle_connection(reader, writer)
            assert payload.encode() in writer.writes
            assert b"\r\n" in writer.writes

        asyncio.run(_test())

    def test_streaming_disconnect(self):
        """on_client_disconnect fires when client drops during streaming."""
        app = App()
        events = []

        @app.on_client_disconnect
        async def on_disc(request):
            events.append("disconnect")

        @app.get("/stream")
        async def handler(request):
            async def gen():
                yield "chunk1"
                yield "chunk2"

            return StreamingResponse(gen(), content_type="text/plain")

        async def _test():
            reader = _mock_reader(b"GET /stream HTTP/1.1\r\nHost: localhost\r\n\r\n")
            writer = _DisconnectWriter()
            await app._handle_connection(reader, writer)
            assert events == ["disconnect"]

        asyncio.run(_test())

    def test_blocked_generator_stops_on_client_eof(self):
        """A client FIN is detected while the generator is blocked.

        ``writer.is_closing()`` can stay false after the peer closes, so
        the periodic check must also consult the reader's EOF.  Without
        it the generator sleeps to completion and the connection lingers.
        """
        app = App()
        finalized = []

        @app.get("/events")
        async def handler(request):
            async def gen():
                try:
                    yield "data: 1\n\n"
                    await asyncio.sleep(5)
                finally:
                    finalized.append(True)

            return StreamingResponse(
                gen(),
                content_type="text/event-stream",
                disconnect_check_interval=0.2,
                disconnect_on_eof=True,
            )

        async def _test():
            reader = _mock_reader(b"GET /events HTTP/1.1\r\nHost: localhost\r\n\r\n")
            writer = _TrackingWriter()
            started = time.monotonic()
            await app._handle_connection(reader, writer)
            return time.monotonic() - started

        elapsed = asyncio.run(_test())
        assert finalized == [True]
        assert elapsed < 2.0

    def test_half_close_keeps_streaming_by_default(self):
        """A half-closing client keeps reading, so the stream must continue.

        EOF on the request reader is also what a legitimate half-close
        looks like, so it is not treated as a disconnect unless the
        response opts in.
        """
        app = App()

        @app.get("/events")
        async def handler(request):
            async def gen():
                for i in range(3):
                    yield f"data: {i}\n\n"
                    await asyncio.sleep(0.05)

            return StreamingResponse(
                gen(),
                content_type="text/event-stream",
                disconnect_check_interval=0.01,
            )

        async def _test():
            reader = _mock_reader(b"GET /events HTTP/1.1\r\nHost: localhost\r\n\r\n")
            writer = _TrackingWriter()
            await app._handle_connection(reader, writer)
            return bytes(writer.data)

        data = asyncio.run(_test())
        assert b"data: 2" in data
        assert data.endswith(b"0\r\n\r\n")

    def test_sync_handlers_supported(self):
        """Sync signal handlers work correctly."""
        app = App()
        events = []

        @app.on_response_started
        def on_start(request, response):
            events.append("started")

        @app.on_response_completed
        def on_done(request, response):
            events.append("completed")

        @app.get("/sync")
        def handler(request):
            return "ok"

        async def _test():
            reader = _mock_reader(b"GET /sync HTTP/1.1\r\nHost: localhost\r\n\r\n")
            writer = _TrackingWriter()
            await app._handle_connection(reader, writer)
            assert events == ["started", "completed"]

        asyncio.run(_test())

    def test_signal_exception_suppressed(self):
        """Exceptions in signal handlers are suppressed."""
        app = App()

        @app.on_response_started
        async def bad_start(request, response):
            raise ValueError("hook error")

        @app.on_response_completed
        async def bad_done(request, response):
            raise RuntimeError("hook error")

        @app.get("/safe")
        async def handler(request):
            return "ok"

        async def _test():
            reader = _mock_reader(b"GET /safe HTTP/1.1\r\nHost: localhost\r\n\r\n")
            writer = _TrackingWriter()
            # Should not raise despite hook failures
            await app._handle_connection(reader, writer)
            assert b"200 OK" in writer.data

        asyncio.run(_test())

    def test_disconnect_hook_exception_suppressed(self):
        """Exceptions in on_client_disconnect handlers are suppressed."""
        app = App()

        @app.on_client_disconnect
        async def bad_hook(request):
            raise RuntimeError("cleanup failed")

        @app.get("/x")
        async def handler(request):
            return "data"

        async def _test():
            reader = _mock_reader(b"GET /x HTTP/1.1\r\nHost: localhost\r\n\r\n")
            writer = _DisconnectWriter()
            # Should not raise despite hook failure
            await app._handle_connection(reader, writer)

        asyncio.run(_test())

    def test_multiple_hooks_all_fire(self):
        """Multiple hooks registered for the same signal all fire in order."""
        app = App()
        order = []

        @app.on_response_started
        async def first(request, response):
            order.append(1)

        @app.on_response_started
        def second(request, response):
            order.append(2)

        @app.on_response_completed
        async def done_a(request, response):
            order.append("a")

        @app.on_response_completed
        def done_b(request, response):
            order.append("b")

        @app.get("/multi")
        async def handler(request):
            return "ok"

        async def _test():
            reader = _mock_reader(b"GET /multi HTTP/1.1\r\nHost: localhost\r\n\r\n")
            writer = _TrackingWriter()
            await app._handle_connection(reader, writer)
            assert order == [1, 2, "a", "b"]

        asyncio.run(_test())

    def test_decorators_return_original(self):
        """Signal decorators return the original callable."""
        app = App()

        @app.on_response_started
        async def my_start(request):
            pass

        @app.on_response_completed
        async def my_done(request, response):
            pass

        @app.on_client_disconnect
        async def my_disc(request):
            pass

        assert my_start.__name__ == "my_start"
        assert my_done.__name__ == "my_done"
        assert my_disc.__name__ == "my_disc"

    def test_no_hooks_is_noop(self):
        """No hooks registered — response still works normally."""
        app = App()

        @app.get("/plain")
        async def handler(request):
            return "ok"

        async def _test():
            reader = _mock_reader(b"GET /plain HTTP/1.1\r\nHost: localhost\r\n\r\n")
            writer = _TrackingWriter()
            await app._handle_connection(reader, writer)
            assert b"200 OK" in writer.data

        asyncio.run(_test())

    def test_started_fires_before_write(self):
        """on_response_started fires before response bytes are written."""
        app = App()
        writer_had_data_at_start = []

        @app.on_response_started
        def check_writer(request, response):
            writer_had_data_at_start.append(len(shared["writer"].data))

        @app.get("/timing")
        async def handler(request):
            return "ok"

        shared: dict = {}

        async def _test():
            reader = _mock_reader(b"GET /timing HTTP/1.1\r\nHost: localhost\r\n\r\n")
            w = _TrackingWriter()
            shared["writer"] = w
            await app._handle_connection(reader, w)
            assert writer_had_data_at_start == [0]
            assert len(w.data) > 0

        asyncio.run(_test())

    def test_streaming_background_runs_on_mid_stream_disconnect(self):
        """StreamingResponse background fires on mid-stream disconnect."""
        app = App()
        events = []

        class _MidStreamDisconnectWriter:
            """Writer that succeeds for headers but fails on body chunks."""

            def __init__(self):
                self._extra = {"peername": ("127.0.0.1", 9999)}
                self._header_done = False

            def get_extra_info(self, key):
                return self._extra.get(key)

            def write(self, data):
                if self._header_done:
                    raise BrokenPipeError("client gone mid-stream")

            async def drain(self):
                if self._header_done:
                    raise BrokenPipeError("client gone mid-stream")
                self._header_done = True

            def close(self):
                pass

            async def wait_closed(self):
                pass

        @app.on_client_disconnect
        async def on_disc(request):
            events.append("disconnect_signal")

        @app.get("/bg")
        async def handler(request):
            async def gen():
                yield "data"

            return StreamingResponse(
                gen(), background=lambda: events.append("background")
            )

        async def _test():
            reader = _mock_reader(b"GET /bg HTTP/1.1\r\nHost: localhost\r\n\r\n")
            writer = _MidStreamDisconnectWriter()
            await app._handle_connection(reader, writer)
            assert "background" in events
            assert "disconnect_signal" in events

        asyncio.run(_test())

    def test_streaming_close_wait_leak_on_slow_generator(self):
        """Client disconnect during slow generator is detected via is_closing.

        Reproduces the CLOSE_WAIT leak: if the generator blocks on slow
        upstream I/O and the client disconnects, the server should detect
        the disconnect via periodic ``is_closing()`` checks rather than
        waiting indefinitely for the next ``writer.drain()``.
        """

        app = App()
        events: list[str] = []
        gen_cleanup = asyncio.Event()

        class _SlowDisconnectWriter:
            """Writer that marks itself as closing after headers are sent.

            Simulates a client that disconnects while the generator is
            blocked on slow upstream data.  ``is_closing()`` returns
            True after a brief delay so the disconnect-check loop can
            detect it.
            """

            def __init__(self):
                self._extra = {"peername": ("127.0.0.1", 9999)}
                self._header_done = False
                self._closing = False

            def get_extra_info(self, key):
                return self._extra.get(key)

            def write(self, data):
                pass

            async def drain(self):
                if not self._header_done:
                    self._header_done = True
                    return
                # After headers, mark closing on next drain — but the
                # bug means drain never gets called while the generator
                # is blocked.  So we set _closing immediately.
                pass

            def is_closing(self):
                return self._closing

            def close(self):
                pass

            async def wait_closed(self):
                pass

        @app.on_client_disconnect
        async def on_disc(request):
            events.append("disconnect_signal")

        @app.get("/slow")
        async def handler(request):
            async def slow_gen():
                try:
                    yield "first-chunk"
                    # Simulate waiting for slow upstream — block long
                    # enough that the disconnect check fires.
                    await asyncio.sleep(9999)
                    yield "never-reached"
                finally:
                    gen_cleanup.set()

            return StreamingResponse(
                slow_gen(),
                background=lambda: events.append("background"),
                disconnect_check_interval=0.05,
            )

        async def _test():
            reader = _mock_reader(b"GET /slow HTTP/1.1\r\nHost: localhost\r\n\r\n")
            writer = _SlowDisconnectWriter()

            # Schedule the writer to start reporting "closing" after
            # a short delay (simulates client TCP FIN arriving).
            async def _disconnect_later():
                await asyncio.sleep(0.1)
                writer._closing = True

            disconnect_task = asyncio.create_task(_disconnect_later())

            await asyncio.wait_for(
                app._handle_connection(reader, writer),
                timeout=5.0,
            )

            await disconnect_task

            # Generator cleanup must have run.
            assert gen_cleanup.is_set(), "generator was not cleaned up"
            # Background callback must have fired.
            assert "background" in events, "background callback did not fire"
            # Client disconnect signal must have fired.
            assert "disconnect_signal" in events, (
                "on_client_disconnect signal did not fire"
            )

        asyncio.run(_test())


# ── Composition and async lifecycle (real sockets) ───────────────────────────


@dataclass
class _CompositionResponse:
    """Minimal parsed response from a real stream socket."""

    status: int
    headers: list[tuple[str, str]]
    body: bytes

    def json(self) -> Any:
        return json.loads(self.body)


async def _composition_read_response(
    reader: asyncio.StreamReader,
) -> _CompositionResponse:
    """Read one non-streaming HTTP response from *reader*."""
    head = await asyncio.wait_for(reader.readuntil(b"\r\n\r\n"), timeout=5)
    lines = head.decode("latin-1").split("\r\n")
    status = int(lines[0].split(" ", 2)[1])
    headers: list[tuple[str, str]] = []
    for line in lines[1:]:
        if line:
            name, value = line.split(":", 1)
            headers.append((name.lower(), value.strip()))
    lengths = [value for name, value in headers if name == "content-length"]
    if lengths:
        body = await asyncio.wait_for(reader.readexactly(int(lengths[-1])), timeout=5)
    else:
        body = await asyncio.wait_for(reader.read(), timeout=5)
    return _CompositionResponse(status, headers, body)


async def _composition_request(
    app: App,
    target: str,
    *,
    method: str = "GET",
    headers: bytes = b"",
    body: bytes = b"",
    unix_socket: str | None = None,
) -> _CompositionResponse:
    """Send one raw HTTP request over a newly opened real socket."""
    if unix_socket is None:
        assert app.host is not None and app.port is not None
        reader, writer = await asyncio.open_connection(app.host, app.port)
    else:
        reader, writer = await asyncio.open_unix_connection(unix_socket)
    try:
        writer.write(
            f"{method} {target} HTTP/1.1\r\nHost: test\r\n".encode("ascii")
            + headers
            + b"Connection: close\r\n\r\n"
            + body
        )
        await writer.drain()
        return await _composition_read_response(reader)
    finally:
        writer.close()
        await writer.wait_closed()


@dataclass
class _CompositionRunningApp:
    """A serving app and its task, started without timing sleeps."""

    app: App
    task: asyncio.Task[None]

    async def stop(self) -> None:
        self.app.shutdown()
        await asyncio.wait_for(self.task, timeout=5)


async def _composition_start(app: App, **kwargs: Any) -> _CompositionRunningApp:
    """Start *app* and return only after its listening socket is bound."""
    started = asyncio.Event()
    callback = kwargs.pop("on_started", None)

    async def notify(running: App) -> None:
        if callback is not None:
            result = callback(running)
            if hasattr(result, "__await__"):
                await result
        started.set()

    task = asyncio.create_task(serve(app, "127.0.0.1", 0, on_started=notify, **kwargs))
    try:
        await asyncio.wait_for(started.wait(), timeout=5)
    except BaseException:
        app.shutdown()
        await asyncio.wait_for(task, timeout=5)
        raise
    return _CompositionRunningApp(app, task)


def test_headers_mapping_compatibility_and_duplicate_metadata():
    headers = Headers([("X-Tag", "one"), ("x-tag", "two"), ("X-Other", "three")])

    assert isinstance(headers, dict)
    assert isinstance(headers, Mapping)
    assert json.loads(json.dumps(headers)) == {
        "x-tag": "two",
        "x-other": "three",
    }
    assert headers | {"X-New": "union"} == {
        "x-tag": "two",
        "x-other": "three",
        "X-New": "union",
    }
    assert {"X-New": "union"} | headers == {
        "X-New": "union",
        "x-tag": "two",
        "x-other": "three",
    }
    assert "X-TAG" in headers
    # Concrete dict views expose canonical entries, not case-insensitive lookup.
    assert list(headers.keys()) == ["x-tag", "x-other"]
    assert "X-TAG" not in headers.keys()
    assert ("X-TAG", "two") not in headers.items()
    assert ("x-tag", "two") in headers.items()
    assert headers["X-TAG"] == "two"
    assert headers.get("x-tag") == "two"
    assert headers.get_all("X-Tag") == ["one", "two"]
    assert headers.get_all("missing") == []
    assert headers.get_all("missing", ["fallback"]) == ["fallback"]
    assert dict(headers) == {"x-tag": "two", "x-other": "three"}
    assert headers.items_multi() == [
        ("x-tag", "one"),
        ("x-tag", "two"),
        ("x-other", "three"),
    ]
    assert headers.duplicates == {"x-tag": ("one", "two")}
    with pytest.raises(TypeError):
        headers.duplicates["x-tag"] = ("changed",)  # type: ignore[index]

    headers["X-Tag"] = "replacement"
    assert headers.get_all("x-tag") == ["replacement"]
    assert headers.duplicates == {}
    headers.add("X-Tag", "second")
    assert headers.get_all("x-tag") == ["replacement", "second"]
    copied = headers.copy()
    copied.add("X-Tag", "third")
    assert headers.get_all("x-tag") == ["replacement", "second"]
    assert copied.get_all("x-tag") == ["replacement", "second", "third"]


def test_headers_dict_mutations_keep_duplicate_metadata_consistent():
    headers = Headers([("X-Tag", "one"), ("x-tag", "two")])
    headers.update({"X-Tag": "updated", "X-Other": "other"})
    assert headers == {"x-tag": "updated", "x-other": "other"}
    assert headers.items_multi() == [("x-tag", "updated"), ("x-other", "other")]
    headers.update([("X-New", "first"), ("x-new", "second")])
    assert headers.get_all("x-new") == ["first", "second"]
    assert headers.items_multi()[-2:] == [("x-new", "first"), ("x-new", "second")]
    assert dict(headers)["x-new"] == "second"
    assert headers.duplicates["x-new"] == ("first", "second")
    headers.update({"X-New": "replacement"})
    assert headers.get_all("x-new") == ["replacement"]
    assert headers.duplicates == {}
    headers.add("X-New", "second")
    assert headers.get_all("x-new") == ["replacement", "second"]
    headers.update([("X-New", "first"), ("x-new", "second")])
    assert headers.get_all("x-new") == ["first", "second"]
    headers.update({"X-Tag": "last"})
    assert headers.items_multi()[0] == ("x-tag", "last")
    assert headers.get_all("x-tag") == ["last"]
    assert headers.duplicates == {"x-new": ("first", "second")}
    headers.update(X_Keyword="value")
    assert headers.get_all("x_keyword") == ["value"]

    headers |= {"X-Tag": "union", "X-New": "new"}
    assert headers == {
        "x-tag": "union",
        "x-other": "other",
        "x-new": "new",
        "x_keyword": "value",
    }
    assert headers.get_all("X-TAG") == ["union"]
    assert headers.setdefault("X-OTHER", "ignored") == "other"
    assert headers.setdefault("X-Default", "default") == "default"
    assert headers.pop("X-TAG") == "union"
    assert headers.get_all("x-tag") == []
    assert headers.duplicates == {}
    assert headers.pop("missing", "fallback") == "fallback"
    headers.clear()
    assert headers == {}
    assert headers.items_multi() == []

    read_only = Headers([("X-Tag", "one")], _read_only=True)
    for operation in (
        lambda: read_only.update({"X-Tag": "two"}),
        lambda: read_only.__ior__({"X-Tag": "two"}),
        lambda: read_only.setdefault("X-New", "new"),
        lambda: read_only.pop("X-Tag"),
        lambda: read_only.popitem(),
        read_only.clear,
    ):
        with pytest.raises(TypeError, match="read-only"):
            operation()


def test_headers_copy_and_pickle_preserve_duplicates_and_mutability():
    for headers in (
        Headers([("X-Tag", "one"), ("x-tag", "two")]),
        Headers([("X-Tag", "one"), ("x-tag", "two")], _read_only=True),
    ):
        for restored in (
            copy.copy(headers),
            copy.deepcopy(headers),
            pickle.loads(pickle.dumps(headers)),
        ):
            assert isinstance(restored, Headers)
            assert restored == headers
            assert restored.items_multi() == headers.items_multi()
            assert restored.get_all("X-TAG") == ["one", "two"]
            assert restored.duplicates == {"x-tag": ("one", "two")}
            assert restored._read_only is headers._read_only
            if headers._read_only:
                with pytest.raises(TypeError, match="read-only"):
                    restored.add("X-New", "new")
            else:
                restored.add("X-New", "new")
                assert headers.get_all("x-new") == []


def test_request_raw_path_and_root_path_defaults():
    request = Request("GET", "/decoded path", "", {}, b"", ("127.0.0.1", 0))
    assert request.path == "/decoded path"
    assert request.raw_path == "/decoded path"
    assert request.root_path == ""


@pytest.mark.asyncio
async def test_duplicate_headers_and_raw_path_over_real_tcp_socket():
    app = App()

    @app.get("/echo")
    async def echo(request: Request):
        return {
            "path": request.path,
            "raw_path": request.raw_path,
            "root_path": request.root_path,
            "last": request.headers["x-tag"],
            "all": request.headers.get_all("X-Tag"),
            "items": request.headers.items_multi(),
            "duplicates": dict(request.headers.duplicates),
            "query": request.query_string,
        }

    running = await _composition_start(app)
    try:
        assert running.app.port not in (None, 0)
        response = await _composition_request(
            app,
            "/echo?x=1&x=2",
            headers=b"X-Tag: one\r\nX-Tag: two\r\nX-Other: kept\r\n",
        )
        assert response.status == 200
        assert response.json() == {
            "path": "/echo",
            "raw_path": "/echo",
            "root_path": "",
            "last": "two",
            "all": ["one", "two"],
            "items": [
                ["host", "test"],
                ["x-tag", "one"],
                ["x-tag", "two"],
                ["x-other", "kept"],
                ["connection", "close"],
            ],
            "duplicates": {"x-tag": ["one", "two"]},
            "query": "x=1&x=2",
        }
    finally:
        await running.stop()


@pytest.mark.asyncio
async def test_repeated_connection_close_header_wins_over_keep_alive():
    app = App()

    @app.get("/")
    async def index(request: Request):
        return {"ok": True}

    running = await _composition_start(app)
    reader, writer = await asyncio.open_connection(app.host, app.port)
    try:
        writer.write(
            b"GET / HTTP/1.1\r\nHost: test\r\n"
            b"Connection: close\r\nConnection: keep-alive\r\n\r\n"
        )
        await writer.drain()
        response = await _composition_read_response(reader)
        assert response.status == 200
        assert ("connection", "close") in response.headers
        assert await asyncio.wait_for(reader.read(), timeout=5) == b""
    finally:
        writer.close()
        await writer.wait_closed()
        await running.stop()


@pytest.mark.asyncio
async def test_raw_path_preserves_percent_encoding_on_a_dynamic_route():
    app = App()

    @app.get("/files/<path:name>")
    async def file(request: Request, name: str):
        return {"path": request.path, "raw_path": request.raw_path, "name": name}

    running = await _composition_start(app)
    try:
        response = await _composition_request(app, "/files/a%20b/%2E%2E")
        assert response.status == 200
        assert response.json() == {
            "path": "/files/a b/..",
            "raw_path": "/files/a%20b/%2E%2E",
            "name": "a b/..",
        }
    finally:
        await running.stop()


def _composition_gateway() -> tuple[
    App, dict[str, list[Request]], list[tuple[str, str]]
]:
    """Build three levels of apps and retain requests for isolation checks."""
    root = App()
    api = App()
    admin = App()
    users = App()
    seen: dict[str, list[Request]] = {"root": [], "api": [], "admin": [], "users": []}
    admin_inputs: list[tuple[str, str]] = []

    @root.get("/apiary")
    async def apiary(request: Request):
        return {"app": "root"}

    @root.before_request
    async def root_before(request: Request):
        seen["root"].append(request)

    @root.after_request
    async def root_after(request: Request, response):
        seen["root"].append(request)
        assert request.path.startswith("/api")
        assert request.root_path == ""
        response.headers["X-Root"] = "yes"

    @api.before_request
    async def api_before(request: Request):
        seen["api"].append(request)
        request.headers.add("X-Child", "api")

    @api.get("/")
    async def api_root(request: Request):
        return {"app": "api", "path": request.path, "root": request.root_path}

    @admin.get("/users/<int:user_id>")
    async def admin_user(request: Request, user_id: int):
        seen["admin"].append(request)
        admin_inputs.append((request.path, request.root_path))
        request.path = "/mutated-by-child"
        request.headers["X-Tag"] = "mutated"
        return {
            "app": "admin",
            "id": user_id,
            "path": request.path,
            "root": request.root_path,
            "raw": request.raw_path,
            "query": request.query_string,
            "tags": request.headers.get_all("x-tag"),
            "child": request.headers.get_all("x-child"),
        }

    @users.get("/")
    async def users_root(request: Request):
        seen["users"].append(request)
        return {"app": "users", "path": request.path, "root": request.root_path}

    @users.route("/upload", methods=["POST"], stream_body=True)
    async def upload(request: Request):
        chunks = [chunk async for chunk in request.body_stream()]
        return {"app": "users", "body": b"".join(chunks).decode()}

    admin.mount("/users/special", users)
    api.mount("/admin", admin)
    root.mount("/api", api)
    return root, seen, admin_inputs


@pytest.mark.asyncio
async def test_nested_mounts_longest_prefix_dynamic_routes_and_isolation():
    app, seen, admin_inputs = _composition_gateway()
    running = await _composition_start(app)
    try:
        exact = await _composition_request(app, "/api")
        assert exact.status == 200
        assert exact.json() == {"app": "api", "path": "/", "root": "/api"}

        nested = await _composition_request(
            app,
            "/api/admin/users/%34%32?expand=full&expand=brief",
            headers=b"X-Tag: one\r\nX-Tag: two\r\n",
        )
        assert nested.status == 200
        assert nested.json() == {
            "app": "admin",
            "id": 42,
            "path": "/mutated-by-child",
            "root": "/api/admin",
            "raw": "/api/admin/users/%34%32",
            "query": "expand=full&expand=brief",
            "tags": ["mutated"],
            "child": ["api"],
        }
        assert nested.headers.count(("x-root", "yes")) == 1
        nested_root = [
            request for request in seen["root"] if request.path.endswith("/42")
        ]
        assert [request.path for request in nested_root] == [
            "/api/admin/users/42",
            "/api/admin/users/42",
        ]
        assert nested_root[-1].headers.get_all("x-tag") == ["one", "two"]
        assert nested_root[-1].headers.get_all("x-child") == []
        assert seen["api"][-1].path == "/admin/users/42"
        assert seen["api"][-1].root_path == "/api"
        assert admin_inputs == [("/users/42", "/api/admin")]

        # /apiary is not inside /api; it must reach the root route, not a child.
        boundary = await _composition_request(app, "/apiary")
        assert boundary.status == 200
        assert boundary.json() == {"app": "root"}

        # A third-level mount strips each prefix exactly once.
        users_response = await _composition_request(app, "/api/admin/users/special/")
        assert users_response.status == 200
        assert users_response.json() == {
            "app": "users",
            "path": "/",
            "root": "/api/admin/users/special",
        }
    finally:
        await running.stop()


@pytest.mark.asyncio
async def test_mounted_streaming_body_uses_stripped_route_and_preserves_body():
    app, _seen, _admin_inputs = _composition_gateway()
    running = await _composition_start(app)
    try:
        body = b"streamed through two mounts"
        response = await _composition_request(
            app,
            "/api/admin/users/special/upload",
            method="POST",
            headers=(
                b"Content-Type: text/plain\r\nContent-Length: "
                + str(len(body)).encode()
                + b"\r\n"
            ),
            body=body,
        )
        assert response.status == 200
        assert response.json() == {"app": "users", "body": body.decode()}
    finally:
        await running.stop()


def _mounted_signal_apps() -> tuple[App, App, App, list[tuple[str, str, Request]]]:
    """Build a three-level mount chain with identical signal registrations."""
    root = App()
    child = App()
    leaf = App()
    events: list[tuple[str, str, Request]] = []

    for name, app in (("root", root), ("child", child), ("leaf", leaf)):

        def started(request: Request, response: Response, name: str = name):
            events.append((name, "started", request))
            assert response.status_code == 200

        def completed(request: Request, response: Response, name: str = name):
            events.append((name, "completed", request))
            assert response.status_code == 200

        def disconnected(request: Request, name: str = name):
            events.append((name, "disconnected", request))

        app.on_response_started(started)
        app.on_response_completed(completed)
        app.on_client_disconnect(disconnected)

    @leaf.get("/resource")
    async def resource(request: Request):
        return {"ok": True}

    child.mount("/leaf", leaf)
    root.mount("/child", child)
    return root, child, leaf, events


def test_mounted_response_signals_fire_once_with_each_apps_request():
    root, child, leaf, events = _mounted_signal_apps()

    @root.get("/outside")
    async def outside(request: Request):
        return {"ok": True}

    async def run():
        await root._handle_connection(
            _mock_reader(b"GET /child/leaf/resource HTTP/1.1\r\nHost: test\r\n\r\n"),
            _TrackingWriter(),
        )
        assert [(name, event) for name, event, _request in events] == [
            ("root", "started"),
            ("child", "started"),
            ("leaf", "started"),
            ("root", "completed"),
            ("child", "completed"),
            ("leaf", "completed"),
        ]
        requests = {
            name: request for name, event, request in events if event == "started"
        }
        assert requests["root"].app is root
        assert requests["child"].app is child
        assert requests["leaf"].app is leaf
        assert len({id(request) for request in requests.values()}) == 3
        assert (requests["root"].path, requests["root"].root_path) == (
            "/child/leaf/resource",
            "",
        )
        assert (requests["child"].path, requests["child"].root_path) == (
            "/leaf/resource",
            "/child",
        )
        assert (requests["leaf"].path, requests["leaf"].root_path) == (
            "/resource",
            "/child/leaf",
        )

        events.clear()
        await root._handle_connection(
            _mock_reader(b"GET /outside HTTP/1.1\r\nHost: test\r\n\r\n"),
            _TrackingWriter(),
        )
        assert [(name, event) for name, event, _request in events] == [
            ("root", "started"),
            ("root", "completed"),
        ]

    asyncio.run(run())


def test_mounted_client_disconnect_signals_fire_once_with_each_request():
    root, _child, _leaf, events = _mounted_signal_apps()

    async def run():
        await root._handle_connection(
            _mock_reader(b"GET /child/leaf/resource HTTP/1.1\r\nHost: test\r\n\r\n"),
            _DisconnectWriter(),
        )
        assert [(name, event) for name, event, _request in events] == [
            ("root", "started"),
            ("child", "started"),
            ("leaf", "started"),
            ("root", "disconnected"),
            ("child", "disconnected"),
            ("leaf", "disconnected"),
        ]
        requests = [request for _name, event, request in events if event == "started"]
        disconnected = [
            request for _name, event, request in events if event == "disconnected"
        ]
        assert disconnected == requests

    asyncio.run(run())


@pytest.mark.asyncio
async def test_longest_mount_prefix_wins():
    root = App()
    api = App()
    admin = App()

    @api.get("/")
    async def api_root(request: Request):
        return {"app": "api", "root": request.root_path}

    @admin.get("/")
    async def admin_root(request: Request):
        return {"app": "admin", "root": request.root_path}

    root.mount("/api", api)
    root.mount("/api/admin", admin)
    running = await _composition_start(root)
    try:
        response = await _composition_request(root, "/api/admin")
        assert response.status == 200
        assert response.json() == {"app": "admin", "root": "/api/admin"}
        response = await _composition_request(root, "/api")
        assert response.json() == {"app": "api", "root": "/api"}
        response = await _composition_request(root, "/api/other")
        assert response.status == 404
    finally:
        await running.stop()


@pytest.mark.asyncio
async def test_mount_prefix_validation():
    app = App()
    for prefix in ("", "api", "/", "///"):
        with pytest.raises(ValueError):
            app.mount(prefix, App())
    with pytest.raises(TypeError):
        app.mount("/api", object())  # type: ignore[arg-type]


@pytest.mark.asyncio
async def test_mount_rejects_direct_and_indirect_cycles():
    root = App()
    child = App()
    grandchild = App()

    @grandchild.get("/health")
    async def health(request: Request):
        return {"ok": True}

    with pytest.raises(ValueError, match="cycle"):
        root.mount("/self", root)

    root.mount("/child", child)
    child.mount("/grandchild", grandchild)
    with pytest.raises(ValueError, match="cycle"):
        grandchild.mount("/root", root)
    with pytest.raises(ValueError, match="cycle"):
        child.mount("/root", root)

    # Repeating an acyclic mount remains valid and still serves over TCP.
    other = App()
    other.mount("/child", child)
    assert other._mounts[-1].app is child
    running = await _composition_start(root)
    try:
        response = await _composition_request(root, "/child/grandchild/health")
        assert response.status == 200
        assert response.json() == {"ok": True}
    finally:
        await running.stop()


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "framing",
    [
        b"Content-Length: 3\r\nContent-Length: 4\r\n",
        b"Content-Length: 3\r\nContent-Length: 3\r\n",
        b"Content-Length: 3, 3\r\n",
        b"Content-Length: 3\r\nTransfer-Encoding: chunked\r\n",
        b"Transfer-Encoding: chunked\r\nContent-Length: 3\r\n",
    ],
)
async def test_ambiguous_request_framing_gets_400_before_body_read(framing):
    app = App()
    handled = False
    rejections = []

    @app.on_request_rejected
    async def record(rejection):
        rejections.append(rejection)

    @app.post("/upload", stream_body=True)
    async def upload(request: Request):
        nonlocal handled
        handled = True
        return {"unexpected": True}

    running = await _composition_start(app)
    reader, writer = await asyncio.open_connection(app.host, app.port)
    try:
        writer.write(
            b"POST /upload HTTP/1.1\r\nHost: test\r\n"
            + framing
            + b"\r\n"
            + b"0\r\n\r\nGET /upload HTTP/1.1\r\nHost: test\r\n\r\n"
        )
        await writer.drain()
        response = await _composition_read_response(reader)
        assert response.status == 400
        assert not handled
        assert len(rejections) == 1
        assert rejections[0].bytes_received == 0
        assert await asyncio.wait_for(reader.read(), timeout=5) == b""
    finally:
        writer.close()
        await writer.wait_closed()
        await running.stop()


@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("framing", "body", "reason", "bytes_received"),
    [
        (b"Transfer-Encoding: chunked\r\n", b"zz\r\n", "bad_request", 0),
        (b"Content-Length: 10\r\n", b"abc", "incomplete_body", 3),
    ],
)
async def test_malformed_streamed_body_matches_buffered_rejection(
    framing, body, reason, bytes_received
):
    """Body parser failures use one rejection path in both body modes."""
    app = App()
    rejections = []

    @app.on_request_rejected
    async def record(rejection):
        rejections.append(rejection)

    @app.post("/buffered")
    async def buffered(request: Request):
        return {"body": request.body.decode()}

    @app.post("/stream", stream_body=True)
    async def streamed(request: Request):
        async for _chunk in request.body_stream():
            pass
        return {"ok": True}

    running = await _composition_start(app)
    responses = {}
    try:
        for target in ("/buffered", "/stream"):
            reader, writer = await asyncio.open_connection(app.host, app.port)
            try:
                writer.write(
                    f"POST {target} HTTP/1.1\r\nHost: test\r\n".encode()
                    + framing
                    + b"Connection: close\r\n\r\n"
                    + body
                )
                await writer.drain()
                writer.write_eof()
                responses[target] = await _composition_read_response(reader)
                assert await asyncio.wait_for(reader.read(), timeout=5) == b""
            finally:
                writer.close()
                await writer.wait_closed()
    finally:
        await running.stop()

    assert responses["/buffered"].status == responses["/stream"].status == 400
    assert responses["/buffered"].body == responses["/stream"].body
    assert [
        (rejection.status_code, rejection.reason, rejection.bytes_received)
        for rejection in rejections
    ] == [(400, reason, bytes_received)] * 2
    assert [rejection.path for rejection in rejections] == ["/buffered", "/stream"]


@pytest.mark.asyncio
async def test_final_route_after_rewrite_and_mount_controls_body_mode():
    root = App()
    child = App()
    observed = []

    @root.before_request
    async def rewrite(request: Request):
        if request.path == "/buffered":
            request.path = "/api/upload"
        elif request.path == "/api/upload" and request.headers.get("x-rewrite"):
            request.path = "/buffered"

    @child.post("/upload", stream_body=True)
    async def upload(request: Request):
        first = await anext(request.body_stream())
        observed.append(("stream", first))
        return {"body": first.decode()}

    @root.post("/buffered")
    async def buffered(request: Request):
        observed.append(("buffered", request.body))
        return {"body": request.text()}

    root.mount("/api", child)
    running = await _composition_start(root)
    try:
        body = b"chosen after hooks"
        response = await _composition_request(
            root,
            "/buffered",
            method="POST",
            headers=b"Content-Length: " + str(len(body)).encode() + b"\r\n",
            body=body,
        )
        assert response.status == 200
        assert response.json() == {"body": body.decode()}
        assert observed == [("stream", body)]

        response = await _composition_request(
            root,
            "/api/upload",
            method="POST",
            headers=(
                b"Content-Length: "
                + str(len(body)).encode()
                + b"\r\nX-Rewrite: yes\r\n"
            ),
            body=body,
        )
        assert response.status == 200
        assert observed[-1] == ("buffered", body)
    finally:
        await running.stop()


@pytest.mark.asyncio
async def test_before_request_short_circuit_uses_buffered_body_not_stream():
    app = App()
    observed = []

    @app.before_request
    async def reject(request: Request):
        observed.append(("before", request.body))
        return JSONResponse({"rejected": True}, status_code=403)

    @app.after_request
    async def observe(request: Request, response: Response):
        observed.append(("after", request.body))

    @app.post("/upload", stream_body=True)
    async def upload(request: Request):
        raise AssertionError("short-circuited handler ran")

    running = await _composition_start(app)
    try:
        body = b"buffered for rejection"
        response = await _composition_request(
            app,
            "/upload",
            method="POST",
            headers=b"Content-Length: " + str(len(body)).encode() + b"\r\n",
            body=body,
        )
        assert response.status == 403
        assert observed == [("before", b""), ("after", body)]
    finally:
        await running.stop()


@pytest.mark.asyncio
async def test_before_request_sees_preloaded_buffered_body():
    app = App()
    observed = []

    @app.before_request
    async def observe(request: Request):
        observed.append(request.body)

    @app.post("/upload")
    async def upload(request: Request):
        return {"body": request.body.decode()}

    running = await _composition_start(app)
    try:
        response = await _composition_request(
            app,
            "/upload",
            method="POST",
            headers=b"Content-Length: 7\r\n",
            body=b"payload",
        )
        assert response.status == 200
        assert observed == [b"payload"]
    finally:
        await running.stop()


@pytest.mark.asyncio
@pytest.mark.parametrize("stream_body", [False, True])
async def test_overlong_decimal_content_length_gets_controlled_413(stream_body):
    app = App(max_body_size=10)
    rejections = []

    @app.on_request_rejected
    async def record(rejection):
        rejections.append(rejection)

    @app.post("/upload", stream_body=stream_body)
    async def upload(request: Request):
        raise AssertionError("overlong Content-Length reached the handler")

    running = await _composition_start(app)
    reader, writer = await asyncio.open_connection(app.host, app.port)
    try:
        writer.write(
            b"POST /upload HTTP/1.1\r\nHost: test\r\nContent-Length: "
            + b"9" * 4301
            + b"\r\n\r\n"
        )
        await writer.drain()
        response = await _composition_read_response(reader)
        assert response.status == 413
        assert len(rejections) == 1
        assert rejections[0].reason == "too_large"
    finally:
        writer.close()
        await writer.wait_closed()
        await running.stop()


@pytest.mark.asyncio
@pytest.mark.parametrize("stream_body", [False, True])
async def test_overlong_chunk_size_line_gets_controlled_400(stream_body):
    app = App()
    rejections = []

    @app.on_request_rejected
    async def record(rejection):
        rejections.append(rejection)

    @app.post("/upload", stream_body=stream_body)
    async def upload(request: Request):
        if stream_body:
            async for _chunk in request.body_stream():
                pass
        return {"unexpected": True}

    running = await _composition_start(app)
    reader, writer = await asyncio.open_connection(app.host, app.port)
    try:
        writer.write(
            b"POST /upload HTTP/1.1\r\nHost: test\r\n"
            b"Transfer-Encoding: chunked\r\n\r\n" + b"1" * 65537 + b"\r\n"
        )
        await writer.drain()
        response = await _composition_read_response(reader)
        assert response.status == 400
        assert len(rejections) == 1
        assert rejections[0].reason == "bad_request"
    finally:
        writer.close()
        await writer.wait_closed()
        await running.stop()


@pytest.mark.asyncio
async def test_shutdown_deadline_survives_cancellation_suppressing_handler():
    app = App(shutdown_grace_timeout=0.1)
    entered = asyncio.Event()
    cancelled = asyncio.Event()
    release = asyncio.Event()

    @app.get("/stuck")
    async def stuck(request: Request):
        entered.set()
        try:
            await asyncio.Event().wait()
        except asyncio.CancelledError:
            cancelled.set()
            # Keep suppression active until cleanup; the old gather hangs here.
            await release.wait()
            return {"too_late": True}

    running = await _composition_start(app)
    reader, writer = await asyncio.open_connection(app.host, app.port)
    try:
        writer.write(b"GET /stuck HTTP/1.1\r\nHost: test\r\n\r\n")
        await writer.drain()
        await asyncio.wait_for(entered.wait(), timeout=2)
        started = asyncio.get_running_loop().time()
        app.shutdown()
        await asyncio.wait_for(running.task, timeout=1)
        elapsed = asyncio.get_running_loop().time() - started
        assert cancelled.is_set()
        assert elapsed < 0.8
        assert await asyncio.wait_for(reader.read(), timeout=1) == b""
    finally:
        release.set()
        writer.close()
        await writer.wait_closed()
        if not running.task.done():
            running.task.cancel()
        await asyncio.gather(running.task, return_exceptions=True)
        pending = list(app._tasks)
        if pending:
            await asyncio.wait_for(
                asyncio.gather(*pending, return_exceptions=True), timeout=1
            )


@pytest.mark.asyncio
async def test_external_serve_cancellation_closes_active_socket_promptly():
    app = App(shutdown_grace_timeout=30)
    entered = asyncio.Event()
    release = asyncio.Event()

    @app.get("/stuck")
    async def stuck(request: Request):
        entered.set()
        try:
            await asyncio.Event().wait()
        except asyncio.CancelledError:
            await release.wait()

    running = await _composition_start(app)
    reader, writer = await asyncio.open_connection(app.host, app.port)
    try:
        writer.write(b"GET /stuck HTTP/1.1\r\nHost: test\r\n\r\n")
        await writer.drain()
        await asyncio.wait_for(entered.wait(), timeout=2)
        running.task.cancel()
        started = asyncio.get_running_loop().time()
        with pytest.raises(asyncio.CancelledError):
            await asyncio.wait_for(running.task, timeout=0.5)
        assert asyncio.get_running_loop().time() - started < 0.5
        assert await asyncio.wait_for(reader.read(), timeout=0.5) == b""
    finally:
        release.set()
        writer.close()
        await writer.wait_closed()
        if not running.task.done():
            running.task.cancel()
        await asyncio.gather(running.task, return_exceptions=True)
        pending = list(app._tasks)
        if pending:
            await asyncio.wait_for(
                asyncio.gather(*pending, return_exceptions=True), timeout=1
            )


@pytest.mark.asyncio
async def test_external_cancellation_does_not_wait_for_stuck_handler():
    app = App(shutdown_grace_timeout=30)
    task = asyncio.create_task(app._drain_connection_tasks())
    release = asyncio.Event()
    cancel_requested = asyncio.Event()

    async def stuck():
        try:
            await asyncio.Event().wait()
        except asyncio.CancelledError:
            cancel_requested.set()
            await release.wait()

    connection = asyncio.create_task(stuck())
    app._tasks.add(connection)
    await asyncio.sleep(0)
    started = asyncio.get_running_loop().time()
    task.cancel()
    with pytest.raises(asyncio.CancelledError):
        await asyncio.wait_for(task, timeout=0.2)
    assert asyncio.get_running_loop().time() - started < 0.2
    assert cancel_requested.is_set()
    release.set()
    await asyncio.gather(connection, return_exceptions=True)


@pytest.mark.asyncio
async def test_async_serve_port_zero_startup_callback_and_clean_shutdown():
    app = App()
    events: list[str] = []
    callback_addresses: list[tuple[str | None, int | None]] = []

    @app.on_startup
    async def startup():
        events.append("startup")
        assert app.port is None

    @app.on_shutdown
    async def shutdown():
        events.append("shutdown")

    @app.get("/health")
    async def health(request: Request):
        return {"ok": True}

    async def on_started(running: App):
        events.append("started")
        callback_addresses.append((running.host, running.port))
        assert running.port not in (None, 0)

    running = await _composition_start(app, on_started=on_started)
    try:
        assert events == ["startup", "started"]
        assert callback_addresses == [(app.host, app.port)]
        response = await _composition_request(app, "/health")
        assert response.status == 200
        assert response.json() == {"ok": True}

        # An idle keep-alive connection must not hold cleanup open.
        reader, writer = await asyncio.open_connection(app.host, app.port)
        writer.write(b"GET /health HTTP/1.1\r\nHost: test\r\n\r\n")
        await writer.drain()
        await _composition_read_response(reader)
        app.shutdown()
        await asyncio.wait_for(running.task, timeout=5)
        assert await asyncio.wait_for(reader.read(), timeout=5) == b""
        writer.close()
        await writer.wait_closed()
        assert events == ["startup", "started", "shutdown"]
        assert app._server is None

        # A closed listening socket refuses new connections.
        with pytest.raises(OSError):
            await asyncio.open_connection(app.host, app.port)
    finally:
        if not running.task.done():
            await running.stop()


@pytest.mark.asyncio
async def test_shutdown_finishes_in_flight_request():
    app = App(shutdown_grace_timeout=2)
    entered = asyncio.Event()
    release = asyncio.Event()

    @app.get("/slow")
    async def slow(request: Request):
        entered.set()
        await release.wait()
        return {"finished": True}

    running = await _composition_start(app)
    reader, writer = await asyncio.open_connection(app.host, app.port)
    try:
        writer.write(b"GET /slow HTTP/1.1\r\nHost: test\r\n\r\n")
        await writer.drain()
        await asyncio.wait_for(entered.wait(), timeout=2)
        app.shutdown()
        await asyncio.sleep(0)  # Let shutdown begin while the handler is blocked.
        release.set()
        response = await _composition_read_response(reader)
        assert response.status == 200
        assert response.json() == {"finished": True}
        await asyncio.wait_for(running.task, timeout=2)
    finally:
        release.set()
        writer.close()
        await writer.wait_closed()
        if not running.task.done():
            await running.stop()


@pytest.mark.asyncio
async def test_shutdown_grace_timeout_cancels_stuck_handler():
    app = App(shutdown_grace_timeout=0.1)
    entered = asyncio.Event()
    cancelled = asyncio.Event()

    @app.get("/stuck")
    async def stuck(request: Request):
        entered.set()
        try:
            await asyncio.Event().wait()
        except asyncio.CancelledError:
            cancelled.set()
            raise

    running = await _composition_start(app)
    reader, writer = await asyncio.open_connection(app.host, app.port)
    try:
        writer.write(b"GET /stuck HTTP/1.1\r\nHost: test\r\n\r\n")
        await writer.drain()
        await asyncio.wait_for(entered.wait(), timeout=2)
        app.shutdown()
        await asyncio.wait_for(running.task, timeout=2)
        assert cancelled.is_set()
        assert await asyncio.wait_for(reader.read(), timeout=2) == b""
    finally:
        writer.close()
        await writer.wait_closed()
        if not running.task.done():
            await running.stop()


@pytest.mark.asyncio
async def test_startup_failure_does_not_bind_or_skip_shutdown():
    app = App()
    events: list[str] = []

    @app.on_startup
    async def fail_startup():
        raise RuntimeError("startup failed")

    @app.on_shutdown
    def shutdown():
        events.append("shutdown")

    with pytest.raises(RuntimeError, match="startup failed"):
        await app.serve("127.0.0.1", 0)
    assert events == ["shutdown"]
    assert app.host is None
    assert app.port is None
    assert app._server is None
    assert not app._serving


@pytest.mark.asyncio
async def test_on_started_failure_closes_bound_socket_and_runs_shutdown():
    app = App()
    events: list[str] = []

    @app.on_shutdown
    def shutdown():
        events.append("shutdown")

    async def fail_started(running: App):
        assert running.port not in (None, 0)
        raise RuntimeError("notification failed")

    with pytest.raises(RuntimeError, match="notification failed"):
        await app.serve("127.0.0.1", 0, on_started=fail_started)
    assert events == ["shutdown"]
    assert app._server is None
    with pytest.raises(OSError):
        await asyncio.open_connection("127.0.0.1", app.port)


@pytest.mark.asyncio
@pytest.mark.skipif(sys.platform == "win32", reason="Unix sockets unavailable")
async def test_public_serve_unix_socket_and_cleanup(tmp_path):
    socket_path = str(tmp_path / "gateway.sock")
    app = App()

    @app.get("/health")
    async def health(request: Request):
        return {"transport": "uds"}

    started = asyncio.Event()

    def on_started(running: App):
        assert running.socket_path == os.path.realpath(socket_path)
        started.set()

    task = asyncio.create_task(serve(app, socket=socket_path, on_started=on_started))
    await asyncio.wait_for(started.wait(), timeout=5)
    running = _CompositionRunningApp(app, task)
    try:
        assert app.socket_path == await asyncio.to_thread(os.path.realpath, socket_path)
        mode = (await asyncio.to_thread(os.stat, socket_path)).st_mode
        assert stat.S_ISSOCK(mode)
        assert stat.S_IMODE(mode) == 0o600
        response = await _composition_request(app, "/health", unix_socket=socket_path)
        assert response.status == 200
        assert response.json() == {"transport": "uds"}
    finally:
        await running.stop()
    assert not await asyncio.to_thread(os.path.exists, socket_path)


@pytest.mark.asyncio
async def test_serve_rejects_concurrent_start_on_same_app():
    app = App()
    running = await _composition_start(app)
    try:
        with pytest.raises(RuntimeError, match="already serving"):
            await app.serve("127.0.0.1", 0)
    finally:
        await running.stop()


@pytest.mark.asyncio
@pytest.mark.skipif(sys.platform == "win32", reason="POSIX signal semantics")
async def test_public_serve_restores_previous_signal_handlers():
    previous = {sig: signal.getsignal(sig) for sig in (signal.SIGINT, signal.SIGTERM)}

    def host_handler(signum, frame):
        pass

    app = App()
    started = asyncio.Event()

    async def run_server():
        task = asyncio.create_task(
            serve(app, "127.0.0.1", 0, on_started=lambda _app: started.set())
        )
        await asyncio.wait_for(started.wait(), timeout=5)
        assert signal.getsignal(signal.SIGINT) is not host_handler
        assert signal.getsignal(signal.SIGTERM) is not host_handler
        app.shutdown()
        await asyncio.wait_for(task, timeout=5)

    try:
        for sig in previous:
            signal.signal(sig, host_handler)
        await run_server()
        assert signal.getsignal(signal.SIGINT) is host_handler
        assert signal.getsignal(signal.SIGTERM) is host_handler
    finally:
        app.shutdown()
        for sig, handler in previous.items():
            signal.signal(sig, handler)


@pytest.mark.asyncio
@pytest.mark.skipif(sys.platform == "win32", reason="POSIX signal semantics")
async def test_public_serve_restores_handlers_when_started_callback_fails():
    previous = {sig: signal.getsignal(sig) for sig in (signal.SIGINT, signal.SIGTERM)}

    def host_handler(signum, frame):
        pass

    app = App()

    def fail_started(_app):
        raise RuntimeError("started failed")

    try:
        for sig in previous:
            signal.signal(sig, host_handler)
        with pytest.raises(RuntimeError, match="started failed"):
            await serve(app, "127.0.0.1", 0, on_started=fail_started)
        assert signal.getsignal(signal.SIGINT) is host_handler
        assert signal.getsignal(signal.SIGTERM) is host_handler
    finally:
        for sig, handler in previous.items():
            signal.signal(sig, handler)


@pytest.mark.asyncio
@pytest.mark.skipif(sys.platform == "win32", reason="POSIX signal semantics")
async def test_public_serve_rolls_back_all_handlers_when_registration_fails(
    monkeypatch,
):
    """A later registration failure restores every earlier host handler."""
    previous = {sig: signal.getsignal(sig) for sig in (signal.SIGINT, signal.SIGTERM)}

    def host_handler(signum, frame):
        pass

    app = App()
    loop = asyncio.get_running_loop()
    real_add_signal_handler = loop.add_signal_handler
    real_remove_signal_handler = loop.remove_signal_handler
    removed = []

    def fail_sigterm(sig, callback):
        if sig == signal.SIGTERM:
            raise RuntimeError("injected SIGTERM registration failure")
        return real_add_signal_handler(sig, callback)

    def track_removal(sig):
        removed.append(sig)
        return real_remove_signal_handler(sig)

    try:
        for sig in previous:
            signal.signal(sig, host_handler)
        with monkeypatch.context() as patches:
            patches.setattr(loop, "add_signal_handler", fail_sigterm)
            patches.setattr(loop, "remove_signal_handler", track_removal)
            with pytest.raises(RuntimeError, match="injected SIGTERM"):
                await serve(app, "127.0.0.1", 0)
            assert removed == [signal.SIGTERM, signal.SIGINT]
            assert signal.getsignal(signal.SIGINT) is host_handler
            assert signal.getsignal(signal.SIGTERM) is host_handler
    finally:
        app.shutdown()
        for sig, handler in previous.items():
            loop.remove_signal_handler(sig)
            signal.signal(sig, handler)


@pytest.mark.parametrize("entrypoint", ["serve", "run"])
@pytest.mark.parametrize("sig", [signal.SIGINT, signal.SIGTERM])
@pytest.mark.skipif(sys.platform == "win32", reason="POSIX signal semantics")
def test_real_signals_stop_public_entrypoints_in_subprocess(entrypoint, sig):
    """Verify actual process signal behavior without signaling the test runner."""
    module_dir = os.path.dirname(__file__)
    program = r"""
import asyncio
import os
import signal
import sys
import threading

sys.path.insert(0, sys.argv[1])
from httpserver import App, serve

entrypoint = sys.argv[2]
sig = int(sys.argv[3])
app = App(keep_alive_timeout=30)

@app.get("/health")
async def health(request):
    return {"ok": True}

ready = threading.Event()

def started(running):
    print(running.port, flush=True)
    ready.set()
    if entrypoint == "run":
        timer = threading.Timer(0.05, lambda: os.kill(os.getpid(), sig))
        timer.start()

if entrypoint == "serve":
    async def main():
        started_async = asyncio.Event()

        def notify(running):
            started(running)
            started_async.set()

        task = asyncio.create_task(
            serve(app, "127.0.0.1", 0, on_started=notify)
        )
        await started_async.wait()
        os.kill(os.getpid(), sig)
        await asyncio.wait_for(task, timeout=2)

    asyncio.run(main())
else:
    original_serve = app.serve

    async def notifying_serve(*args, **kwargs):
        kwargs["on_started"] = started
        await original_serve(*args, **kwargs)

    app.serve = notifying_serve
    app.run("127.0.0.1", 0)
    assert ready.is_set()
"""
    completed = subprocess.run(
        [sys.executable, "-c", program, module_dir, entrypoint, str(sig.value)],
        capture_output=True,
        text=True,
        timeout=10,
        check=False,
    )
    assert completed.returncode == 0, completed.stderr
    assert int(completed.stdout.strip()) > 0


@pytest.mark.asyncio
async def test_streaming_disconnect_bounds_cancellation_resistant_cleanup():
    cancelled = asyncio.Event()
    release_cleanup = asyncio.Event()
    generator_closed = asyncio.Event()
    background_started = asyncio.Event()
    release_background = asyncio.Event()
    background_closed = asyncio.Event()

    class ClosingWriter(_TrackingWriter):
        closing = False

        def is_closing(self):
            return self.closing

    writer = ClosingWriter()

    async def generate():
        try:
            yield b"first"
            writer.closing = True
            await asyncio.Event().wait()
        except asyncio.CancelledError:
            cancelled.set()
            await release_cleanup.wait()
            raise
        finally:
            generator_closed.set()

    async def background():
        background_started.set()
        try:
            await release_background.wait()
        finally:
            background_closed.set()

    response = StreamingResponse(
        generate(),
        background=background,
        disconnect_check_interval=0.01,
        disconnect_cleanup_timeout=0.05,
    )
    started = asyncio.get_running_loop().time()
    with pytest.raises(BrokenPipeError):
        await response._write(writer)
    elapsed = asyncio.get_running_loop().time() - started
    assert cancelled.is_set()
    assert background_started.is_set()
    assert elapsed < 0.3
    release_cleanup.set()
    release_background.set()
    await asyncio.wait_for(generator_closed.wait(), timeout=1)
    await asyncio.wait_for(background_closed.wait(), timeout=1)


@pytest.mark.asyncio
async def test_detached_anext_late_yield_is_closed_exactly_once():
    writer = _TrackingWriter()
    writer.closing = False
    writer.is_closing = lambda: writer.closing
    release = asyncio.Event()
    finalized = asyncio.Event()
    events = []

    async def generate():
        try:
            yield b"first"
            writer.closing = True
            await asyncio.Event().wait()
        except asyncio.CancelledError:
            events.append("cancelled")
            await release.wait()
            events.append("late-yield")
            yield b"late"
        finally:
            events.append("finally")
            finalized.set()

    response = StreamingResponse(
        generate(), disconnect_check_interval=0.01, disconnect_cleanup_timeout=0.03
    )
    with pytest.raises(BrokenPipeError):
        await response._write(writer)
    assert events == ["cancelled"]
    release.set()
    await asyncio.wait_for(finalized.wait(), timeout=1)
    assert events == ["cancelled", "late-yield", "finally"]


@pytest.mark.asyncio
async def test_direct_opted_in_route_disconnects_during_blocking_before_hook():
    app = App(shutdown_grace_timeout=0.2)
    entered = asyncio.Event()
    cancelled = asyncio.Event()

    @app.before_request
    async def block(request: Request):
        entered.set()
        try:
            await asyncio.Event().wait()
        except asyncio.CancelledError:
            cancelled.set()
            raise

    @app.post("/upload", disconnect_on_eof=True, disconnect_check_interval=0.01)
    async def upload(request: Request):
        return {"ok": True}

    running = await _composition_start(app)
    reader, writer = await asyncio.open_connection(app.host, app.port)
    try:
        writer.write(
            b"POST /upload HTTP/1.1\r\nHost: test\r\nContent-Length: 0\r\n\r\n"
        )
        await writer.drain()
        await asyncio.wait_for(entered.wait(), timeout=1)
        writer.write_eof()
        await asyncio.wait_for(cancelled.wait(), timeout=1)
        assert await asyncio.wait_for(reader.read(), timeout=1) == b""
    finally:
        writer.close()
        await writer.wait_closed()
        await running.stop()


@pytest.mark.asyncio
async def test_initial_opt_in_rewritten_to_final_mounted_opt_out_keeps_half_close():
    root = App()
    child = App()
    entered = asyncio.Event()
    release = asyncio.Event()
    cancelled = asyncio.Event()
    finished = asyncio.Event()

    @root.before_request
    async def rewrite(request: Request):
        if request.path == "/initial":
            request.path = "/api/final"

    @root.post("/initial", disconnect_on_eof=True, disconnect_check_interval=0.01)
    async def initial(request: Request):
        raise AssertionError("initial handler ran")

    @child.before_request
    async def hold(request: Request):
        entered.set()
        try:
            await release.wait()
        except asyncio.CancelledError:
            cancelled.set()
            raise

    @child.post("/final")
    async def final(request: Request):
        finished.set()
        return {"ok": True}

    root.mount("/api", child)
    running = await _composition_start(root)
    reader, writer = await asyncio.open_connection(root.host, root.port)
    try:
        writer.write(
            b"POST /initial HTTP/1.1\r\nHost: test\r\nContent-Length: 0\r\n\r\n"
        )
        await writer.drain()
        await asyncio.wait_for(entered.wait(), timeout=1)
        writer.write_eof()
        await asyncio.sleep(0.1)
        assert not cancelled.is_set()
        release.set()
        response = await _composition_read_response(reader)
        assert response.status == 200
        assert response.json() == {"ok": True}
        assert finished.is_set()
        assert not cancelled.is_set()
    finally:
        release.set()
        writer.close()
        await writer.wait_closed()
        await running.stop()


@pytest.mark.asyncio
async def test_mounted_disconnect_policy_and_half_close_over_real_socket():
    root = App()
    child = App()
    started = asyncio.Event()
    cancelled = asyncio.Event()
    release = asyncio.Event()

    @child.post(
        "/events",
        disconnect_on_eof=True,
        disconnect_check_interval=0.01,
        disconnect_cleanup_timeout=0.03,
    )
    async def events(request: Request):
        started.set()
        try:
            await asyncio.Event().wait()
        except asyncio.CancelledError:
            cancelled.set()
            await release.wait()
            raise
        return {"unreachable": True}

    @child.get("/half-close")
    async def half_close(request: Request):
        await asyncio.sleep(0.05)
        return {"finished": True}

    root.mount("/api", child)
    running = await _composition_start(root)
    writer = None
    try:
        reader, writer = await asyncio.open_connection(root.host, root.port)
        writer.write(
            b"POST /api/events HTTP/1.1\r\nHost: test\r\nContent-Length: 0\r\n\r\n"
        )
        await writer.drain()
        await asyncio.wait_for(started.wait(), timeout=1)
        writer.close()
        await writer.wait_closed()
        writer = None
        await asyncio.wait_for(cancelled.wait(), timeout=1)

        reader, writer = await asyncio.open_connection(root.host, root.port)
        writer.write(b"GET /api/half-close HTTP/1.1\r\nHost: test\r\n\r\n")
        await writer.drain()
        writer.write_eof()
        response = await _composition_read_response(reader)
        assert response.status == 200
        assert response.json() == {"finished": True}
    finally:
        release.set()
        if writer is not None:
            writer.close()
            await writer.wait_closed()
        await running.stop()


@pytest.mark.asyncio
async def test_short_circuit_drain_returns_when_source_resists_cancellation():
    app = App()
    release = asyncio.Event()
    installed = asyncio.Event()
    observed = []
    original_iter = httpserver._iter_exact_body

    def resistant_iter(*args, **kwargs):
        async def generate():
            try:
                yield b"abc"
                installed.set()
                await asyncio.Event().wait()
            except asyncio.CancelledError:
                await release.wait()
                raise

        return generate()

    httpserver._iter_exact_body = resistant_iter

    @app.before_request
    async def short(request: Request):
        observed.append(("before", request.body))
        return {"rejected": True}

    @app.after_request
    async def after(request: Request, response: Response):
        observed.append(("after", request.body))

    @app.post("/upload", stream_body=True)
    async def upload(request: Request):
        raise AssertionError("handler ran")

    running = await _composition_start(app)
    reader, writer = await asyncio.open_connection(app.host, app.port)
    try:
        writer.write(
            b"POST /upload HTTP/1.1\r\nHost: test\r\nContent-Length: 10\r\n\r\nabc"
        )
        await writer.drain()
        await asyncio.wait_for(installed.wait(), timeout=1)
        started = asyncio.get_running_loop().time()
        response = await _composition_read_response(reader)
        elapsed = asyncio.get_running_loop().time() - started
        assert response.status == 200
        assert 1.8 <= elapsed < 3.0
        assert observed == [("before", b""), ("after", b"abc")]
    finally:
        release.set()
        httpserver._iter_exact_body = original_iter
        writer.close()
        await writer.wait_closed()
        await running.stop()


@pytest.mark.asyncio
async def test_external_cancellation_closes_active_stream_generator():
    app = App()
    started = asyncio.Event()
    cancelled = asyncio.Event()
    closed = asyncio.Event()

    @app.get("/stream")
    async def stream(request: Request):
        async def generate():
            try:
                yield b"first"
                started.set()
                await asyncio.Event().wait()
            except asyncio.CancelledError:
                cancelled.set()
                raise
            finally:
                closed.set()

        return StreamingResponse(generate(), disconnect_check_interval=0.01)

    running = await _composition_start(app)
    reader, writer = await asyncio.open_connection(app.host, app.port)
    try:
        writer.write(b"GET /stream HTTP/1.1\r\nHost: test\r\n\r\n")
        await writer.drain()
        await asyncio.wait_for(started.wait(), timeout=1)
        running.task.cancel()
        await asyncio.gather(running.task, return_exceptions=True)
        await asyncio.wait_for(cancelled.wait(), timeout=1)
        await asyncio.wait_for(closed.wait(), timeout=1)
    finally:
        writer.close()
        await writer.wait_closed()
        if not running.task.done():
            running.task.cancel()
            await asyncio.gather(running.task, return_exceptions=True)


def test_blocking_run_in_thread_shuts_down_without_signal_registration():
    """A threaded run supports programmatic shutdown; POSIX signals stay main-only."""
    app = App(keep_alive_timeout=30)

    @app.get("/health")
    async def health(request: Request):
        return {"ok": True}

    ready = threading.Event()
    original_serve = app.serve

    async def notify_started(*args, **kwargs):
        async def on_started(running: App):
            ready.set()

        kwargs["on_started"] = on_started
        await original_serve(*args, **kwargs)

    app.serve = notify_started  # type: ignore[method-assign]
    thread = threading.Thread(target=app.run, kwargs={"port": 0}, daemon=True)
    thread.start()
    assert ready.wait(timeout=5)
    try:
        assert app.port not in (None, 0)
        app.shutdown()
        thread.join(timeout=2)
        assert not thread.is_alive()
    finally:
        app.shutdown()
        thread.join(timeout=5)
