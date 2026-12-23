"""Correctness tests: zerodep jsonrpc."""

from __future__ import annotations

import asyncio
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

from jsonrpc import (
    INTERNAL_ERROR,
    INVALID_PARAMS,
    INVALID_REQUEST,
    JSONRPC_VERSION,
    METHOD_NOT_FOUND,
    PARSE_ERROR,
    AsyncJSONRPCDispatcher,
    JSONRPCDispatcher,
    JSONRPCError,
    JSONRPCException,
    JSONRPCInvalidParams,
    JSONRPCInvalidRequest,
    JSONRPCParseError,
    JSONRPCRequest,
    JSONRPCResponse,
    JSONRPCTransport,
    get_current_context,
    next_id,
    parse_message,
    parse_request,
)

# ── Constants ──


class TestConstants:
    def test_version(self):
        assert JSONRPC_VERSION == "2.0"

    def test_error_codes(self):
        assert PARSE_ERROR == -32700
        assert INVALID_REQUEST == -32600
        assert METHOD_NOT_FOUND == -32601
        assert INVALID_PARAMS == -32602
        assert INTERNAL_ERROR == -32603


# ── JSONRPCError ──


class TestJSONRPCError:
    def test_defaults(self):
        err = JSONRPCError()
        assert err.code == INTERNAL_ERROR
        assert err.message == "Internal error"
        assert err.data is None

    def test_custom(self):
        err = JSONRPCError(code=-32001, message="Not found", data={"id": "t1"})
        assert err.code == -32001
        assert err.message == "Not found"
        assert err.data == {"id": "t1"}

    def test_to_dict_without_data(self):
        err = JSONRPCError(code=-32600, message="Invalid")
        d = err.to_dict()
        assert d == {"code": -32600, "message": "Invalid"}
        assert "data" not in d

    def test_to_dict_with_data(self):
        err = JSONRPCError(code=-32600, message="Invalid", data="details")
        d = err.to_dict()
        assert d == {"code": -32600, "message": "Invalid", "data": "details"}

    def test_from_dict(self):
        raw = {"code": -32700, "message": "Parse error", "data": [1, 2]}
        err = JSONRPCError.from_dict(raw)
        assert err.code == -32700
        assert err.message == "Parse error"
        assert err.data == [1, 2]

    def test_from_dict_no_data(self):
        raw = {"code": -32700, "message": "Parse error"}
        err = JSONRPCError.from_dict(raw)
        assert err.data is None

    def test_round_trip(self):
        err = JSONRPCError(code=-32001, message="Custom", data={"key": "val"})
        restored = JSONRPCError.from_dict(err.to_dict())
        assert restored.code == err.code
        assert restored.message == err.message
        assert restored.data == err.data


# ── JSONRPCRequest ──


class TestJSONRPCRequest:
    def test_defaults(self):
        req = JSONRPCRequest()
        assert req.method == ""
        assert req.params is None
        assert req.id is None
        assert req.jsonrpc == "2.0"

    def test_is_notification(self):
        assert JSONRPCRequest(method="notify").is_notification is True
        assert JSONRPCRequest(method="call", id=1).is_notification is False

    def test_to_dict_minimal(self):
        req = JSONRPCRequest(method="ping")
        d = req.to_dict()
        assert d == {"jsonrpc": "2.0", "method": "ping"}
        assert "id" not in d
        assert "params" not in d

    def test_to_dict_full(self):
        req = JSONRPCRequest(method="add", params={"a": 1}, id=42)
        d = req.to_dict()
        assert d == {"jsonrpc": "2.0", "method": "add", "id": 42, "params": {"a": 1}}

    def test_from_dict(self):
        raw = {"jsonrpc": "2.0", "method": "sub", "id": "abc", "params": {"x": 10}}
        req = JSONRPCRequest.from_dict(raw)
        assert req.method == "sub"
        assert req.id == "abc"
        assert req.params == {"x": 10}

    def test_from_dict_defaults(self):
        req = JSONRPCRequest.from_dict({})
        assert req.method == ""
        assert req.jsonrpc == "2.0"

    def test_round_trip(self):
        req = JSONRPCRequest(method="echo", params={"msg": "hi"}, id=7)
        restored = JSONRPCRequest.from_dict(req.to_dict())
        assert restored.method == req.method
        assert restored.params == req.params
        assert restored.id == req.id


# ── JSONRPCResponse ──


class TestJSONRPCResponse:
    def test_success_factory(self):
        resp = JSONRPCResponse.success(1, {"status": "ok"})
        assert resp.id == 1
        assert resp.result == {"status": "ok"}
        assert resp.error is None

    def test_to_dict_success(self):
        resp = JSONRPCResponse.success(1, "done")
        d = resp.to_dict()
        assert d == {"jsonrpc": "2.0", "id": 1, "result": "done"}
        assert "error" not in d

    def test_to_dict_error(self):
        err = JSONRPCError(code=-32600, message="Bad")
        resp = JSONRPCResponse(id=2, error=err)
        d = resp.to_dict()
        assert d["error"] == {"code": -32600, "message": "Bad"}
        assert "result" not in d

    def test_from_dict_success(self):
        raw = {"jsonrpc": "2.0", "id": 1, "result": [1, 2, 3]}
        resp = JSONRPCResponse.from_dict(raw)
        assert resp.result == [1, 2, 3]
        assert resp.error is None

    def test_from_dict_error(self):
        raw = {
            "jsonrpc": "2.0",
            "id": 1,
            "error": {"code": -32700, "message": "Parse"},
        }
        resp = JSONRPCResponse.from_dict(raw)
        assert resp.error is not None
        assert resp.error.code == -32700

    def test_from_error_with_jsonrpc_error(self):
        err = JSONRPCError(code=-32001, message="Nope")
        resp = JSONRPCResponse.from_error(5, err)
        assert resp.id == 5
        assert resp.error is err

    def test_from_error_with_exception(self):
        exc = JSONRPCException(JSONRPCError(code=-32002, message="Exc"))
        resp = JSONRPCResponse.from_error(6, exc)
        assert resp.id == 6
        assert resp.error.code == -32002

    def test_from_error_with_duck_typed(self):
        class FakeError:
            code = -32010
            rpc_message = "Duck"
            data = {"x": 1}

        resp = JSONRPCResponse.from_error(7, FakeError())
        assert resp.error.code == -32010
        assert resp.error.message == "Duck"
        assert resp.error.data == {"x": 1}

    def test_round_trip_success(self):
        resp = JSONRPCResponse.success(10, {"key": "val"})
        raw = json.dumps(resp.to_dict())
        restored = JSONRPCResponse.from_dict(json.loads(raw))
        assert restored.id == 10
        assert restored.result == {"key": "val"}

    def test_round_trip_error(self):
        resp = JSONRPCResponse(
            id=11, error=JSONRPCError(code=-32600, message="Bad", data="info")
        )
        raw = json.dumps(resp.to_dict())
        restored = JSONRPCResponse.from_dict(json.loads(raw))
        assert restored.error.code == -32600
        assert restored.error.data == "info"


# ── JSONRPCException ──


class TestJSONRPCException:
    def test_wraps_error(self):
        err = JSONRPCError(code=-32001, message="Oops")
        exc = JSONRPCException(err)
        assert exc.error is err
        assert str(exc) == "Oops"

    def test_is_exception(self):
        exc = JSONRPCException(JSONRPCError())
        assert isinstance(exc, Exception)


# ── next_id ──


class TestNextId:
    def test_monotonic(self):
        a = next_id()
        b = next_id()
        c = next_id()
        assert b == a + 1
        assert c == b + 1

    def test_returns_int(self):
        assert isinstance(next_id(), int)


# ── JSONRPCDispatcher ──


class TestJSONRPCDispatcher:
    def test_register_and_dispatch(self):
        d = JSONRPCDispatcher()

        @d.register("echo")
        def handle_echo(params):
            return params

        req = JSONRPCRequest(method="echo", params={"msg": "hi"}, id=1)
        resp = d.dispatch(req)
        assert isinstance(resp, JSONRPCResponse)
        assert resp.result == {"msg": "hi"}

    def test_method_not_found(self):
        d = JSONRPCDispatcher()
        req = JSONRPCRequest(method="missing", id=1)
        resp = d.dispatch(req)
        assert resp.error is not None
        assert resp.error.code == METHOD_NOT_FOUND

    def test_handler_raises_jsonrpc_exception(self):
        d = JSONRPCDispatcher()

        @d.register("fail")
        def handle_fail(params):
            raise JSONRPCException(JSONRPCError(code=-32001, message="Custom"))

        resp = d.dispatch(JSONRPCRequest(method="fail", id=1))
        assert resp.error.code == -32001

    def test_handler_raises_generic_exception(self):
        d = JSONRPCDispatcher()

        @d.register("crash")
        def handle_crash(params):
            raise ValueError("boom")

        resp = d.dispatch(JSONRPCRequest(method="crash", id=1))
        assert resp.error.code == INTERNAL_ERROR
        assert resp.error.message == "Internal error"
        assert "boom" not in resp.error.message

    def test_legacy_notification_dispatch_keeps_original_return_contract(self):
        d = JSONRPCDispatcher()

        @d.register("notice")
        def notice(params):
            return "legacy response"

        resp = d.dispatch(JSONRPCRequest(method="notice"))
        assert isinstance(resp, JSONRPCResponse)
        assert resp.result == "legacy response"

    def test_legacy_method_not_found_message_is_preserved(self):
        d = JSONRPCDispatcher()
        resp = d.dispatch(JSONRPCRequest(method="missing", id=1))
        assert resp.error.code == METHOD_NOT_FOUND
        assert resp.error.message == "Method not found: missing"

    def test_streaming_dispatch(self):
        d = JSONRPCDispatcher()

        @d.register("stream")
        def handle_stream(params):
            yield {"chunk": 1}
            yield {"chunk": 2}

        req = JSONRPCRequest(method="stream", id=1)
        result = d.dispatch(req)
        responses = list(result)
        assert len(responses) == 2
        assert responses[0].result == {"chunk": 1}
        assert responses[1].result == {"chunk": 2}

    def test_streaming_error(self):
        d = JSONRPCDispatcher()

        @d.register("stream_fail")
        def handle_stream_fail(params):
            yield {"ok": True}
            raise JSONRPCException(JSONRPCError(code=-32099, message="Mid-stream"))

        req = JSONRPCRequest(method="stream_fail", id=1)
        responses = list(d.dispatch(req))
        assert len(responses) == 2
        assert responses[0].result == {"ok": True}
        assert responses[1].error.code == -32099


# ── JSONRPCTransport ──


class TestJSONRPCTransport:
    @pytest.fixture
    def transport_pair(self):
        """Create a transport connected to an in-memory stream pair."""
        loop = asyncio.new_event_loop()
        reader = asyncio.StreamReader()
        # Create a mock writer
        protocol = asyncio.StreamReaderProtocol(reader)
        transport_mock = type("MockTransport", (), {"is_closing": lambda self: False})()
        writer = asyncio.StreamWriter(transport_mock, protocol, reader, loop)
        t = JSONRPCTransport(reader, writer)
        yield t, reader
        loop.close()

    def test_read_message(self):
        async def _test():
            reader = asyncio.StreamReader()
            msg = {"jsonrpc": "2.0", "method": "ping", "id": 1}
            reader.feed_data((json.dumps(msg) + "\n").encode())
            reader.feed_eof()

            asyncio.StreamReaderProtocol(reader)
            t = JSONRPCTransport(reader, None)  # type: ignore[arg-type]
            result = await t.read_message()
            assert result == msg

            eof = await t.read_message()
            assert eof is None

        asyncio.run(_test())

    def test_read_skips_blank_lines(self):
        async def _test():
            reader = asyncio.StreamReader()
            reader.feed_data(b"\n\n")
            reader.feed_data(b'{"method":"x"}\n')
            reader.feed_eof()

            t = JSONRPCTransport(reader, None)  # type: ignore[arg-type]
            result = await t.read_message()
            assert result == {"method": "x"}

        asyncio.run(_test())

    def test_read_skips_malformed_json(self):
        async def _test():
            reader = asyncio.StreamReader()
            reader.feed_data(b"not json\n")
            reader.feed_data(b'{"ok":true}\n')
            reader.feed_eof()

            t = JSONRPCTransport(reader, None)  # type: ignore[arg-type]
            result = await t.read_message()
            assert result == {"ok": True}

        asyncio.run(_test())

    def test_write_message(self):
        async def _test():
            reader = asyncio.StreamReader()
            writer_reader = asyncio.StreamReader()

            class FakeTransport:
                def is_closing(self):
                    return False

                def write(self, data):
                    writer_reader.feed_data(data)

                def get_extra_info(self, *a, **kw):
                    return None

                def close(self):
                    return None

            ft = FakeTransport()
            protocol = asyncio.StreamReaderProtocol(reader)
            writer = asyncio.StreamWriter(
                ft, protocol, reader, asyncio.get_event_loop()
            )

            t = JSONRPCTransport(reader, writer)
            await t.write_message({"jsonrpc": "2.0", "id": 1, "result": "ok"})

            written = writer_reader._buffer  # noqa: SLF001
            lines = bytes(written).decode().strip().split("\n")
            assert len(lines) == 1
            parsed = json.loads(lines[0])
            assert parsed["result"] == "ok"

        asyncio.run(_test())

    def test_write_message_rejects_non_finite(self):
        """NaN/Infinity are not JSON; nothing may reach the stream."""

        async def _test():
            reader = asyncio.StreamReader()
            writer_reader = asyncio.StreamReader()

            class FakeTransport:
                def is_closing(self):
                    return False

                def write(self, data):
                    writer_reader.feed_data(data)

                def get_extra_info(self, *a, **kw):
                    return None

                def close(self):
                    return None

            ft = FakeTransport()
            protocol = asyncio.StreamReaderProtocol(reader)
            writer = asyncio.StreamWriter(
                ft, protocol, reader, asyncio.get_event_loop()
            )

            t = JSONRPCTransport(reader, writer)
            with pytest.raises(ValueError, match="JSON compliant"):
                await t.write_message(
                    {"jsonrpc": "2.0", "id": 1, "result": float("nan")}
                )
            assert bytes(writer_reader._buffer) == b""  # noqa: SLF001

        asyncio.run(_test())

    def test_close(self):
        async def _test():
            reader = asyncio.StreamReader()

            class FakeTransport:
                closed = False

                def is_closing(self):
                    return self.closed

                def close(self):
                    self.closed = True

                def get_extra_info(self, *a, **kw):
                    return None

            ft = FakeTransport()
            protocol = asyncio.StreamReaderProtocol(reader)
            writer = asyncio.StreamWriter(
                ft, protocol, reader, asyncio.get_event_loop()
            )

            t = JSONRPCTransport(reader, writer)
            assert not t.is_closed
            await t.close()
            assert t.is_closed
            # Idempotent
            await t.close()
            assert t.is_closed

        asyncio.run(_test())


# ── Strict message parsing ──


class TestStrictParsing:
    def test_parse_request_from_text_and_bytes(self):
        raw = b'{"jsonrpc":"2.0","method":"sum","params":[1,2],"id":9}'
        request = parse_request(raw)
        assert request.method == "sum"
        assert request.params == [1, 2]
        assert request.id == 9
        assert request.has_id is True

    def test_absent_id_is_notification(self):
        request = parse_request('{"jsonrpc":"2.0","method":"notify"}')
        assert request.id is None
        assert request.has_id is False
        assert request.is_notification is True
        assert "id" not in request.to_dict()

    def test_explicit_null_id_is_not_notification(self):
        request = parse_request('{"jsonrpc":"2.0","method":"call","id":null}')
        assert request.id is None
        assert request.has_id is True
        assert request.is_notification is False
        assert request.to_dict()["id"] is None

    @pytest.mark.parametrize(
        "payload",
        [
            "{",
            "",
            "null trailing",
            b"\xff",
            '{"jsonrpc":"2.0","method":"x","id":NaN}',
        ],
    )
    def test_malformed_json_is_parse_error(self, payload):
        with pytest.raises(JSONRPCParseError) as caught:
            parse_request(payload)
        assert caught.value.error.code == PARSE_ERROR

    @pytest.mark.parametrize(
        "payload",
        [
            None,
            [],
            json.dumps("text"),
            1,
            True,
            {},
            {"jsonrpc": "1.0", "method": "x"},
            {"method": "x"},
            {"jsonrpc": "2.0"},
            {"jsonrpc": "2.0", "method": 1},
            {"jsonrpc": "2.0", "method": "x", "id": True},
            {"jsonrpc": "2.0", "method": "x", "id": []},
            {"jsonrpc": "2.0", "method": "x", "params": None},
            {"jsonrpc": "2.0", "method": "x", "params": "bad"},
        ],
    )
    def test_invalid_envelope_is_invalid_request(self, payload):
        with pytest.raises(JSONRPCInvalidRequest) as caught:
            parse_message(payload)
        assert caught.value.error.code == INVALID_REQUEST

    def test_parse_error_is_not_reclassified_as_invalid_request(self):
        dispatcher = AsyncJSONRPCDispatcher()

        async def run():
            malformed = await dispatcher.dispatch_message("{")
            invalid = await dispatcher.dispatch_message('{"method":"x"}')
            assert malformed.error.code == PARSE_ERROR
            assert invalid.error.code == INVALID_REQUEST

        asyncio.run(run())

    def test_valid_id_is_retained_on_invalid_envelope(self):
        with pytest.raises(JSONRPCInvalidRequest) as caught:
            parse_request('{"jsonrpc":"2.0","method":1,"id":"abc"}')
        assert caught.value.request_id == "abc"

    def test_invalid_id_has_null_error_response_id(self):
        with pytest.raises(JSONRPCInvalidRequest) as caught:
            parse_request('{"jsonrpc":"2.0","method":"x","id":false}')
        assert caught.value.request_id is None

    def test_fractional_and_negative_ids_are_allowed(self):
        for request_id in (0, -2, 1.5, ""):
            request = parse_request({"jsonrpc": "2.0", "method": "x", "id": request_id})
            assert request.id == request_id
            assert request.has_id is True

    def test_params_must_be_object_or_array(self):
        named = parse_request('{"jsonrpc":"2.0","method":"x","params":{"a":1},"id":1}')
        positional = parse_request('{"jsonrpc":"2.0","method":"x","params":[1],"id":1}')
        assert named.params == {"a": 1}
        assert positional.params == [1]

    def test_batches_rejected_by_default(self):
        payload = '[{"jsonrpc":"2.0","method":"x","id":1}]'
        with pytest.raises(JSONRPCInvalidRequest):
            parse_message(payload)
        with pytest.raises(JSONRPCInvalidRequest):
            parse_request(payload)

    def test_enabled_batch_rejects_empty_and_invalid_members(self):
        with pytest.raises(JSONRPCInvalidRequest):
            parse_message("[]", allow_batches=True)
        payload = '[{"jsonrpc":"2.0","method":"x","id":1},42]'
        with pytest.raises(JSONRPCInvalidRequest):
            parse_message(payload, allow_batches=True)

    def test_enabled_batch_parses_notifications_and_null_ids(self):
        payload = (
            '[{"jsonrpc":"2.0","method":"notice"},'
            '{"jsonrpc":"2.0","method":"call","id":null}]'
        )
        requests = parse_message(payload, allow_batches=True)
        assert requests[0].is_notification is True
        assert requests[1].is_notification is False
        assert requests[1].has_id is True


# ── Async dispatcher ──


class TestAsyncJSONRPCDispatcher:
    def test_empty_method_name_is_a_valid_string(self):
        request = parse_request('{"jsonrpc":"2.0","method":"","id":1}')
        assert request.method == ""

    def test_async_handler_receives_params_object_or_array(self):
        dispatcher = AsyncJSONRPCDispatcher()

        @dispatcher.register("add")
        async def add(params):
            await asyncio.sleep(0)
            if isinstance(params, dict):
                return params["a"] + params["b"]
            return params[0] + params[1]

        async def run():
            by_name = await dispatcher.dispatch_message(
                '{"jsonrpc":"2.0","method":"add","params":{"a":2,"b":3},"id":1}'
            )
            by_position = await dispatcher.dispatch_message(
                '{"jsonrpc":"2.0","method":"add","params":[4,5],"id":2}'
            )
            assert by_name.result == 5
            assert by_position.result == 9

        asyncio.run(run())

    def test_method_not_found(self):
        dispatcher = AsyncJSONRPCDispatcher()

        async def run():
            response = await dispatcher.dispatch_message(
                '{"jsonrpc":"2.0","method":"missing","id":1}'
            )
            assert response.error.code == METHOD_NOT_FOUND
            assert response.error.message == "Method not found"

        asyncio.run(run())

    def test_invalid_params_from_signature_binding(self):
        dispatcher = AsyncJSONRPCDispatcher()

        @dispatcher.register("add")
        def add(a, b):
            return a + b

        async def run():
            response = await dispatcher.dispatch_message(
                '{"jsonrpc":"2.0","method":"add","params":{"a":1,"b":2},"id":1}'
            )
            assert response.error.code == INVALID_PARAMS
            assert response.error.message == "Invalid params"

        asyncio.run(run())

    def test_invalid_params_exception_is_preserved(self):
        dispatcher = AsyncJSONRPCDispatcher()

        @dispatcher.register("validate")
        async def validate(params):
            raise JSONRPCInvalidParams()

        async def run():
            response = await dispatcher.dispatch(
                JSONRPCRequest(method="validate", id=1)
            )
            assert response.error.code == INVALID_PARAMS

        asyncio.run(run())

    def test_internal_error_does_not_leak_exception_text(self):
        dispatcher = AsyncJSONRPCDispatcher()
        secret = "database password and stack details"

        @dispatcher.register("crash")
        async def crash(params):
            raise RuntimeError(secret)

        async def run():
            response = await dispatcher.dispatch(JSONRPCRequest(method="crash", id=1))
            assert response.error.code == INTERNAL_ERROR
            assert response.error.message == "Internal error"
            assert secret not in json.dumps(response.to_dict())

        asyncio.run(run())

    def test_unexpected_type_error_is_internal_not_invalid_params(self):
        dispatcher = AsyncJSONRPCDispatcher()

        @dispatcher.register("crash")
        def crash(params):
            raise TypeError("private implementation detail")

        async def run():
            response = await dispatcher.dispatch(JSONRPCRequest(method="crash", id=1))
            assert response.error.code == INTERNAL_ERROR
            assert "private" not in response.error.message

        asyncio.run(run())

    def test_notification_returns_no_response(self):
        dispatcher = AsyncJSONRPCDispatcher()
        called = []

        @dispatcher.register("notice")
        async def notice(params):
            called.append(params)

        async def run():
            result = await dispatcher.dispatch_message(
                '{"jsonrpc":"2.0","method":"notice","params":{"x":1}}'
            )
            assert result is None
            assert called == [{"x": 1}]

        asyncio.run(run())

    def test_failed_notification_returns_no_response(self):
        dispatcher = AsyncJSONRPCDispatcher()

        @dispatcher.register("crash")
        async def crash(params):
            raise RuntimeError("must not escape")

        async def run():
            assert (
                await dispatcher.dispatch_message('{"jsonrpc":"2.0","method":"crash"}')
                is None
            )
            assert (
                await dispatcher.dispatch_message(
                    '{"jsonrpc":"2.0","method":"missing"}'
                )
                is None
            )

        asyncio.run(run())

    def test_explicit_null_id_gets_response(self):
        dispatcher = AsyncJSONRPCDispatcher()

        @dispatcher.register("echo")
        def echo(params):
            return "ok"

        async def run():
            response = await dispatcher.dispatch_message(
                '{"jsonrpc":"2.0","method":"echo","id":null}'
            )
            assert response.id is None
            assert response.result == "ok"
            assert response.to_dict()["id"] is None

        asyncio.run(run())

    def test_context_is_isolated_between_concurrent_handlers(self):
        dispatcher = AsyncJSONRPCDispatcher(
            context_factory=lambda request: {"request_id": request.id}
        )
        entered = asyncio.Event()
        release = asyncio.Event()
        seen = []

        @dispatcher.register("capture")
        async def capture(params, context):
            seen.append(("enter", context, get_current_context()))
            entered.set()
            await release.wait()
            seen.append(("exit", context, get_current_context()))
            return get_current_context()

        async def run():
            first = asyncio.create_task(
                dispatcher.dispatch(JSONRPCRequest(method="capture", id="first"))
            )
            await entered.wait()
            entered.clear()
            second = asyncio.create_task(
                dispatcher.dispatch(JSONRPCRequest(method="capture", id="second"))
            )
            await entered.wait()
            assert get_current_context() is None
            release.set()
            responses = await asyncio.gather(first, second)
            assert [response.result["request_id"] for response in responses] == [
                "first",
                "second",
            ]
            assert all(item[1] is item[2] for item in seen)
            assert get_current_context() is None

        asyncio.run(run())

    def test_sole_context_named_parameter_still_receives_params(self):
        dispatcher = AsyncJSONRPCDispatcher()

        @dispatcher.register("echo")
        def echo(context):
            return context

        async def run():
            response = await dispatcher.dispatch(
                JSONRPCRequest(method="echo", params={"value": 1}, id=1)
            )
            assert response.result == {"value": 1}

        asyncio.run(run())

    def test_explicit_context_and_forced_context_parameter(self):
        dispatcher = AsyncJSONRPCDispatcher()

        @dispatcher.register("ctx", pass_context=True)
        def contextual(params, request_context):
            return params, request_context, get_current_context()

        async def run():
            marker = object()
            response = await dispatcher.dispatch(
                JSONRPCRequest(method="ctx", params={"x": 1}, id=1),
                context=marker,
            )
            assert response.result == ({"x": 1}, marker, marker)
            assert get_current_context() is None

        asyncio.run(run())

    def test_enabled_batch_collects_errors_and_omits_notifications(self):
        dispatcher = AsyncJSONRPCDispatcher(allow_batches=True)

        @dispatcher.register("echo")
        def echo(params):
            return params

        async def run():
            payload = json.dumps(
                [
                    {"jsonrpc": "2.0", "method": "echo", "params": [1], "id": 1},
                    {"jsonrpc": "2.0", "method": "notice"},
                    {"jsonrpc": "2.0", "method": "missing", "id": 2},
                    {"jsonrpc": "2.0", "method": 3, "id": 3},
                    {"jsonrpc": "2.0", "method": "echo", "id": None},
                ]
            )
            responses = await dispatcher.dispatch_message(payload)
            assert [response.id for response in responses] == [1, 2, 3, None]
            assert responses[0].result == [1]
            assert responses[1].error.code == METHOD_NOT_FOUND
            assert responses[2].error.code == INVALID_REQUEST
            assert responses[3].result == {}

        asyncio.run(run())

    def test_empty_batch_and_all_notifications_return_none(self):
        dispatcher = AsyncJSONRPCDispatcher(allow_batches=True)

        @dispatcher.register("notice")
        def notice(params):
            return "ignored"

        async def run():
            empty = await dispatcher.dispatch_message("[]")
            notices = await dispatcher.dispatch_message(
                '[{"jsonrpc":"2.0","method":"notice"},'
                '{"jsonrpc":"2.0","method":"missing"}]'
            )
            assert empty.error.code == INVALID_REQUEST
            assert notices is None

        asyncio.run(run())

    def test_disabled_batch_returns_invalid_request(self):
        dispatcher = AsyncJSONRPCDispatcher()

        async def run():
            response = await dispatcher.dispatch_message(
                '[{"jsonrpc":"2.0","method":"x","id":1}]'
            )
            assert response.error.code == INVALID_REQUEST

        asyncio.run(run())

    def test_async_streaming_and_notification_suppression(self):
        dispatcher = AsyncJSONRPCDispatcher()

        @dispatcher.register("stream")
        async def stream(params):
            yield 1
            await asyncio.sleep(0)
            yield 2

        async def run():
            response = await dispatcher.dispatch(JSONRPCRequest(method="stream", id=1))
            values = [item.result async for item in response]
            assert values == [1, 2]
            notification = await dispatcher.dispatch(JSONRPCRequest(method="stream"))
            assert notification is None

        asyncio.run(run())

    def test_stream_cancellation_closes_async_generator(self):
        dispatcher = AsyncJSONRPCDispatcher()
        started = asyncio.Event()
        closed = asyncio.Event()

        @dispatcher.register("stream")
        async def stream(params):
            try:
                started.set()
                yield 1
                await asyncio.Event().wait()
                yield 2
            finally:
                closed.set()

        async def run():
            response = await dispatcher.dispatch(JSONRPCRequest(method="stream", id=1))
            iterator = response.__aiter__()
            assert (await iterator.__anext__()).result == 1
            await started.wait()
            pending = asyncio.create_task(iterator.__anext__())
            await asyncio.sleep(0)
            pending.cancel()
            with pytest.raises(asyncio.CancelledError):
                await pending
            await asyncio.wait_for(closed.wait(), timeout=1)

        asyncio.run(run())

    def test_closing_stream_early_cleans_up_sync_generator(self):
        dispatcher = AsyncJSONRPCDispatcher()
        closed = []

        @dispatcher.register("stream")
        def stream(params):
            try:
                yield 1
                yield 2
            finally:
                closed.append(True)

        async def run():
            responses = dispatcher.stream(JSONRPCRequest(method="stream", id=1))
            iterator = responses.__aiter__()
            assert (await iterator.__anext__()).result == 1
            await iterator.aclose()
            assert closed == [True]

        asyncio.run(run())

    def test_stream_error_is_safe_and_iterator_closes(self):
        dispatcher = AsyncJSONRPCDispatcher()
        closed = asyncio.Event()

        @dispatcher.register("stream")
        async def stream(params):
            try:
                yield "first"
                raise RuntimeError("private stream failure")
            finally:
                closed.set()

        async def run():
            responses = [
                response
                async for response in dispatcher.stream(
                    JSONRPCRequest(method="stream", id=1)
                )
            ]
            assert responses[0].result == "first"
            assert responses[1].error.code == INTERNAL_ERROR
            assert responses[1].error.message == "Internal error"
            assert closed.is_set()

        asyncio.run(run())
