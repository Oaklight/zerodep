"""Correctness tests for zerodep httpserver module."""

import asyncio
import json
import logging
import os
import sys
import threading
import time

import pytest

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "httpclient"))

from httpclient import delete, get, patch, post, put
from httpserver import (
    App,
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
