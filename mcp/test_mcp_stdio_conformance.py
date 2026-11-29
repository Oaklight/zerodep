"""Rule-based conformance tests for the MCP stdio and legacy SSE transports.

The stdio cases use a generated Python subprocess server.  The SSE cases use
an in-process ``http.server`` fake.  No test opens an external network
connection.
"""

from __future__ import annotations

import asyncio
import importlib.util
import json
import os
import queue
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Mapping

import pytest

_THIS_DIR = Path(__file__).resolve().parent
_REPO_ROOT = _THIS_DIR.parent


def _load_zerodep_mcp():
    """Load ``mcp/mcp.py`` under a private name."""
    spec = importlib.util.spec_from_file_location(
        "zerodep_mcp_stdio_conformance", _THIS_DIR / "mcp.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


zd = _load_zerodep_mcp()


def run(coro):
    """Run an async test body on a fresh event loop."""
    return asyncio.run(coro)


def _require_attr(owner: Any, name: str) -> Any:
    value = getattr(owner, name, None)
    if value is None:
        pytest.fail(f"{owner!r} does not expose {name}", pytrace=False)
    return value


def _stdio_class():
    return _require_attr(zd, "StdioTransport")


def _stdio_transport(server, **kwargs: Any):
    cls = _stdio_class()
    kwargs.setdefault("timeout", 5.0)
    return cls(
        server.command,
        server.args,
        env=server.env,
        cwd=server.cwd,
        **kwargs,
    )


def _stdio_client(server, **kwargs: Any):
    factory = _require_attr(zd.MCPClient, "from_stdio")
    kwargs.setdefault("timeout", 5.0)
    return factory(
        server.command,
        server.args,
        env=server.env,
        cwd=server.cwd,
        **kwargs,
    )


def _sse_client(server, **kwargs: Any):
    factory = _require_attr(zd.MCPClient, "from_sse")
    kwargs.setdefault("timeout", 5.0)
    kwargs.setdefault("io_timeout", 5.0)
    return factory(server.url, **kwargs)


def _sse_client_with_transport(server, **kwargs: Any):
    kwargs.setdefault("timeout", 5.0)
    kwargs.setdefault("io_timeout", 5.0)
    try:
        return zd.MCPClient(server.url, transport="sse", **kwargs)
    except TypeError as exc:
        pytest.fail(f"MCPClient(transport='sse') is not accepted: {exc}", pytrace=False)


# ── stdio fake server ──


_STDIO_SERVER_SCRIPT = r"""
import json
import os
import select
import signal
import subprocess
import sys
import threading
import time

SCENARIO = os.environ.get("FAKE_STDIO_SCENARIO", "legacy")
CAPTURE = os.environ.get("FAKE_STDIO_CAPTURE")
GRANDCHILD_PID = os.environ.get("FAKE_STDIO_GRANDCHILD")
STDIN = os.fdopen(0, "rb", buffering=0)
STDOUT = sys.stdout.buffer
STOP = False


def _stop(signum, frame):
    global STOP
    STOP = True


for _signal in (signal.SIGTERM, signal.SIGINT):
    try:
        signal.signal(_signal, _stop)
    except (ValueError, OSError):
        pass

if SCENARIO == "grandchild" and GRANDCHILD_PID:
    _grandchild = subprocess.Popen(
        [sys.executable, "-c", "import time; time.sleep(300)"]
    )
    with open(GRANDCHILD_PID, "w", encoding="utf-8") as _handle:
        _handle.write(str(_grandchild.pid))


def capture(raw):
    if not CAPTURE:
        return
    with open(CAPTURE, "ab") as handle:
        handle.write(raw)


def send(payload):
    data = json.dumps(payload, separators=(",", ":")) + "\n"
    STDOUT.write(data.encode("utf-8"))
    STDOUT.flush()


def send_raw(text):
    STDOUT.write(text.encode("utf-8"))
    STDOUT.flush()


def read_line(timeout):
    # select() works on pipes only on POSIX, so Windows uses a reader thread.
    if os.name == "nt":
        result = []

        def _read():
            result.append(STDIN.readline())

        thread = threading.Thread(target=_read, daemon=True)
        thread.start()
        thread.join(timeout)
        return result[0] if result else b""
    ready, _, _ = select.select([STDIN], [], [], timeout)
    return STDIN.readline() if ready else b""


def result(message, payload):
    return {
        "jsonrpc": "2.0",
        "id": message.get("id"),
        "result": payload,
    }


def error(message, code=-32601, text="method not found"):
    return {
        "jsonrpc": "2.0",
        "id": message.get("id"),
        "error": {"code": code, "message": text},
    }


TOOLS = [
    {
        "name": "echo",
        "description": "Echo text",
        "inputSchema": {
            "type": "object",
            "properties": {"text": {"type": "string"}},
            "required": ["text"],
        },
    }
]


def initialize_result(message):
    params = message.get("params") or {}
    version = params.get("protocolVersion") or "2025-11-25"
    return {
        "protocolVersion": version,
        "capabilities": {"tools": {"listChanged": True}},
        "serverInfo": {"name": "fake-stdio", "version": "1.0.0"},
        "instructions": "fake stdio server",
    }


def tool_result(message):
    params = message.get("params") or {}
    name = params.get("name")
    arguments = params.get("arguments") or {}
    if name == "env":
        text = json.dumps({"env": dict(os.environ), "cwd": os.getcwd()})
        return {"content": [{"type": "text", "text": text}], "isError": False}
    if name == "mrtr":
        if params.get("inputResponses"):
            return {
                "content": [{"type": "text", "text": "mrtr complete"}],
                "isError": False,
                "resultType": "complete",
            }
        return {
            "resultType": "input_required",
            "inputRequests": {
                "req-1": {
                    "method": "elicitation/create",
                    "params": {"message": "continue?"},
                }
            },
            "requestState": "state-1",
        }
    if name == "fail":
        return {
            "content": [{"type": "text", "text": "failed"}],
            "isError": True,
        }
    return {
        "content": [{"type": "text", "text": str(arguments.get("text", ""))}],
        "isError": False,
        "structuredContent": {"ok": True},
    }


def handle(message):
    method = message.get("method")
    if method is None:
        return
    if SCENARIO == "strict" and method not in (
        "initialize",
        "notifications/initialized",
        "tools/list",
    ):
        sys.exit(1)
    if method == "initialize":
        send(result(message, initialize_result(message)))
        return
    if method == "notifications/initialized":
        if SCENARIO == "ping":
            send({"jsonrpc": "2.0", "id": "srv-ping-1", "method": "ping"})
        if SCENARIO == "unknown_request":
            send(
                {
                    "jsonrpc": "2.0",
                    "id": "srv-x",
                    "method": "sampling/createMessage",
                }
            )
        return
    if method == "tools/list":
        if SCENARIO == "slow_first_list" and not getattr(handle, "listed", False):
            handle.listed = True
            time.sleep(0.6)
        if SCENARIO == "notify_on_list":
            send({"jsonrpc": "2.0", "method": "notifications/tools/list_changed"})
            send({"jsonrpc": "2.0", "id": 987654, "result": {"tools": []}})
        if SCENARIO == "multi_object":
            unexpected = {
                "jsonrpc": "2.0",
                "id": 987654,
                "result": {"tools": []},
            }
            real = result(message, {"tools": TOOLS})
            chunk = json.dumps(unexpected) + "\n" + json.dumps(real) + "\n"
            send_raw(chunk)
            return
        if SCENARIO == "blank_lines":
            send_raw("\n   \n\t\n")
        send(result(message, {"tools": TOOLS}))
        return
    if method == "tools/call":
        send(result(message, tool_result(message)))
        return
    if method == "debug/ping":
        send(result(message, {"ok": True, "id": message.get("id")}))
        return
    if method == "debug/env":
        send(result(message, {"env": dict(os.environ), "cwd": os.getcwd()}))
        return
    if method == "debug/slow":
        time.sleep(0.6)
        send(result(message, {"ok": True, "id": message.get("id")}))
        return
    if method == "debug/out_of_order":
        second_raw = read_line(2)
        if second_raw:
            capture(second_raw)
            second = json.loads(second_raw)
            send(result(second, {"ok": True, "id": second.get("id")}))
        send(result(message, {"ok": True, "id": message.get("id")}))
        return
    if method == "debug/malformed":
        send_raw("{not-json}\n")
        return
    if method == "debug/batch":
        send_raw(
            '[{"jsonrpc":"2.0","id":1,"method":"x"},'
            '{"jsonrpc":"2.0","id":2,"method":"y"}]\n'
        )
        return
    if method == "debug/huge":
        send_raw('"' + ("x" * 20000) + '"\n')
        return
    if method == "debug/no_response":
        return
    send(error(message))


def main():
    if SCENARIO == "blocked":
        while not STOP:
            time.sleep(0.05)
        return
    while not STOP:
        line = STDIN.readline()
        if not line:
            if SCENARIO == "ignore_stdin_eof":
                time.sleep(0.05)
                continue
            return
        capture(line)
        try:
            message = json.loads(line)
        except Exception:
            continue
        if isinstance(message, list):
            continue
        handle(message)


main()
"""


@pytest.fixture
def stdio_server(tmp_path):
    """Write a fake stdio server and return a factory for launches."""
    script = tmp_path / "fake_stdio_server.py"
    script.write_text(_STDIO_SERVER_SCRIPT, encoding="utf-8")
    counter = 0

    def make(
        scenario: str = "legacy",
        *,
        capture: bool = False,
        env: dict[str, str] | None = None,
        cwd: Path | None = None,
    ) -> SimpleNamespace:
        nonlocal counter
        child_env = {"FAKE_STDIO_SCENARIO": scenario}
        capture_path = None
        if capture:
            capture_path = tmp_path / f"capture-{counter}.jsonl"
            counter += 1
            child_env["FAKE_STDIO_CAPTURE"] = str(capture_path)
        if env:
            child_env.update(env)
        return SimpleNamespace(
            command=sys.executable,
            args=[str(script)],
            env=child_env,
            cwd=str(cwd) if cwd is not None else None,
            capture_path=capture_path,
        )

    return make


def _captured_lines(server: SimpleNamespace) -> list[dict[str, Any]]:
    assert server.capture_path is not None
    raw = server.capture_path.read_bytes()
    assert raw.endswith(b"\n")
    assert b"Content-Length" not in raw
    lines = raw.splitlines()
    assert lines
    assert all(line.strip() for line in lines)
    return [json.loads(line.decode("utf-8")) for line in lines]


# ── stdio framing ──


def test_stdio_framing_one_json_object_per_line(stdio_server) -> None:
    """Rule MCP-STDIO-FRAMING: one UTF-8 JSON-RPC object per newline."""
    server = stdio_server("legacy", capture=True)
    client = _stdio_client(server, protocol_version=zd.HANDSHAKE_PROTOCOL_VERSIONS[0])

    async def body():
        async with client:
            await client.list_tools()

    run(body())
    messages = _captured_lines(server)
    assert all(isinstance(message, dict) for message in messages)
    assert all(message.get("jsonrpc") == "2.0" for message in messages)
    assert [message["method"] for message in messages[:2]] == [
        "initialize",
        "notifications/initialized",
    ]


def test_stdio_multiple_objects_in_one_chunk(stdio_server) -> None:
    """Rule MCP-STDIO-CHUNK: several lines in one read chunk stay separate."""
    server = stdio_server("multi_object")
    client = _stdio_client(server, protocol_version=zd.HANDSHAKE_PROTOCOL_VERSIONS[0])

    async def body():
        async with client:
            return await client.list_tools()

    tools = run(body())
    assert [tool.name for tool in tools] == ["echo"]


def test_stdio_skips_blank_and_whitespace_lines(stdio_server) -> None:
    """Rule MCP-STDIO-BLANK: empty and whitespace-only lines are skipped."""
    server = stdio_server("blank_lines")
    client = _stdio_client(server, protocol_version=zd.HANDSHAKE_PROTOCOL_VERSIONS[0])

    async def body():
        async with client:
            return await client.list_tools()

    tools = run(body())
    assert [tool.name for tool in tools] == ["echo"]


def test_stdio_message_size_bound(stdio_server) -> None:
    """Rule MCP-STDIO-SIZE: an oversized line fails instead of buffering."""
    server = stdio_server("legacy")
    transport = _stdio_transport(server, max_message_size=1024)

    async def body():
        await transport.start()
        try:
            with pytest.raises(zd.MCPError) as excinfo:
                await transport.request(
                    {"jsonrpc": "2.0", "id": 1, "method": "debug/huge"},
                    timeout=2,
                )
            assert not isinstance(excinfo.value, zd.MCPTimeoutError)
        finally:
            await transport.close()

    run(body())


def test_stdio_malformed_json_is_an_error(stdio_server) -> None:
    """Rule MCP-STDIO-MALFORMED: malformed server JSON is surfaced."""
    server = stdio_server("legacy")
    transport = _stdio_transport(server)

    async def body():
        await transport.start()
        try:
            with pytest.raises((zd.MCPProtocolError, zd.MCPStreamError)):
                await transport.request(
                    {"jsonrpc": "2.0", "id": 1, "method": "debug/malformed"},
                    timeout=2,
                )
        finally:
            await transport.close()

    run(body())


def test_stdio_batch_array_is_not_accepted(stdio_server) -> None:
    """Rule MCP-STDIO-BATCH: a JSON-RPC batch array is rejected, not dropped."""
    server = stdio_server("legacy")
    transport = _stdio_transport(server)

    async def body():
        await transport.start()
        try:
            with pytest.raises((zd.MCPProtocolError, zd.MCPStreamError)):
                await transport.request(
                    {"jsonrpc": "2.0", "id": 1, "method": "debug/batch"},
                    timeout=2,
                )
        finally:
            await transport.close()

    run(body())


# ── stdio lifecycle ──


def test_stdio_initialize_handshake(stdio_server) -> None:
    """Rule MCP-STDIO-INIT: initialize, initialized, then tools work."""
    server = stdio_server("legacy", capture=True)
    client = _stdio_client(server, protocol_version=zd.HANDSHAKE_PROTOCOL_VERSIONS[0])

    async def body():
        async with client:
            tools = await client.list_tools()
            result = await client.call_tool("echo", {"text": "hi"})
            return tools, result

    tools, result = run(body())
    messages = _captured_lines(server)
    assert [message["method"] for message in messages] == [
        "initialize",
        "notifications/initialized",
        "tools/list",
        "tools/call",
    ]
    params = messages[0]["params"]
    assert params["protocolVersion"] == zd.HANDSHAKE_PROTOCOL_VERSIONS[0]
    assert "capabilities" in params
    assert params["clientInfo"]["name"]
    assert [tool.name for tool in tools] == ["echo"]
    assert result.text == "hi"


def test_stdio_initialize_only(stdio_server) -> None:
    """Rule MCP-STDIO-INIT-ONLY: stdio sends initialize, never discover."""
    server = stdio_server("legacy", capture=True)
    client = _stdio_client(server)

    async def body():
        try:
            await client.initialize()
            return await client.list_tools()
        finally:
            await client.close()

    tools = run(body())
    messages = _captured_lines(server)
    methods = [message["method"] for message in messages]
    assert methods == [
        "initialize",
        "notifications/initialized",
        "tools/list",
    ]
    assert "server/discover" not in methods
    assert client.is_modern is False
    assert client.protocol_version == zd.HANDSHAKE_PROTOCOL_VERSIONS[0]
    assert [tool.name for tool in tools] == ["echo"]


def test_stdio_rejects_modern_protocol_version(stdio_server) -> None:
    """Rule MCP-STDIO-INIT-ONLY: stdio rejects the modern protocol version."""
    server = stdio_server("legacy")
    with pytest.raises(ValueError):
        _stdio_client(server, protocol_version=zd.LATEST_PROTOCOL_VERSION)


def test_stdio_strict_server(stdio_server) -> None:
    """Rule MCP-STDIO-STRICT-SERVER: no unknown methods reach a strict child."""
    server = stdio_server("strict", capture=True)
    client = _stdio_client(server)

    async def body():
        async with client:
            return await client.list_tools()

    tools = run(body())
    messages = _captured_lines(server)
    methods = [message["method"] for message in messages]
    assert methods == [
        "initialize",
        "notifications/initialized",
        "tools/list",
    ]
    assert "server/discover" not in methods
    assert [tool.name for tool in tools] == ["echo"]


def test_stdio_out_of_order_responses(stdio_server) -> None:
    """Rule MCP-STDIO-CORRELATE: concurrent requests match out-of-order ids."""
    server = stdio_server("legacy")
    transport = _stdio_transport(server)

    async def body():
        await transport.start()
        try:
            first = asyncio.create_task(
                transport.request(
                    {"jsonrpc": "2.0", "id": 101, "method": "debug/out_of_order"},
                    timeout=3,
                )
            )
            await asyncio.sleep(0.02)
            second = asyncio.create_task(
                transport.request(
                    {"jsonrpc": "2.0", "id": 102, "method": "debug/out_of_order"},
                    timeout=3,
                )
            )
            return await asyncio.wait_for(asyncio.gather(first, second), 3)
        finally:
            await transport.close()

    replies = run(body())
    assert [reply["id"] for reply in replies] == [101, 102]
    assert all(reply["result"]["ok"] is True for reply in replies)


def test_stdio_notification_and_unknown_response(stdio_server) -> None:
    """Rule MCP-STDIO-NOTIFY: notifications dispatch; unknown ids are ignored."""
    server = stdio_server("notify_on_list")
    seen: list[str] = []
    client = _stdio_client(
        server,
        protocol_version=zd.HANDSHAKE_PROTOCOL_VERSIONS[0],
        on_tools_changed=lambda: seen.append("changed"),
    )

    async def body():
        async with client:
            return await client.list_tools()

    tools = run(body())
    assert seen == ["changed"]
    assert client.tools_changed is True
    assert [tool.name for tool in tools] == ["echo"]


def test_stdio_timeout_leaves_transport_usable(stdio_server) -> None:
    """Rule MCP-STDIO-TIMEOUT: a timed-out request does not poison the pipe."""
    server = stdio_server("legacy")
    transport = _stdio_transport(server)

    async def body():
        await transport.start()
        try:
            with pytest.raises(zd.MCPTimeoutError):
                await transport.request(
                    {"jsonrpc": "2.0", "id": 1, "method": "debug/slow"},
                    timeout=0.1,
                )
            reply = await transport.request(
                {"jsonrpc": "2.0", "id": 2, "method": "debug/ping"},
                timeout=2,
            )
            return reply
        finally:
            await transport.close()

    reply = run(body())
    assert reply["id"] == 2
    assert reply["result"]["ok"] is True


def test_stdio_close_terminates_and_is_idempotent(stdio_server) -> None:
    """Rule MCP-STDIO-CLOSE: close terminates a stubborn child and is idempotent."""
    server = stdio_server("ignore_stdin_eof")
    transport = _stdio_transport(server)

    async def body():
        await transport.start()
        assert transport.is_running is True
        assert isinstance(transport.process_id, int)
        await asyncio.wait_for(transport.close(), 5)
        assert transport.is_running is False
        await transport.close()
        with pytest.raises(zd.MCPError):
            await asyncio.wait_for(
                transport.request(
                    {"jsonrpc": "2.0", "id": 1, "method": "debug/ping"},
                    timeout=1,
                ),
                2,
            )

    run(body())


def test_stdio_blocked_write_times_out(stdio_server) -> None:
    """Rule MCP-STDIO-BLOCKED-WRITE: a full stdin pipe times out, then closes."""
    server = stdio_server("blocked")
    transport = _stdio_transport(
        server, timeout=0.5, termination_timeout=0.2, kill_timeout=0.2
    )
    payload = {
        "jsonrpc": "2.0",
        "method": "debug/fill",
        "params": {"data": "x" * 8192},
    }

    async def fill_pipe():
        for _ in range(64):
            await transport.notify(payload, timeout=0.5)
        raise AssertionError("stdin pipe never blocked")

    async def body():
        await transport.start()
        try:
            with pytest.raises(zd.MCPTimeoutError):
                await asyncio.wait_for(fill_pipe(), 3)
            with pytest.raises(zd.MCPTimeoutError):
                await asyncio.wait_for(
                    transport.request(
                        {"jsonrpc": "2.0", "id": 999, "method": "debug/fill"},
                        timeout=0.5,
                    ),
                    2,
                )
        finally:
            await asyncio.wait_for(transport.close(), 5)
        assert transport.is_running is False

    run(body())


def test_stdio_close_is_bounded_with_a_blocked_child(stdio_server) -> None:
    """Rule MCP-STDIO-CLOSE-BOUNDED: close bounds every wait for a stuck child."""
    server = stdio_server("blocked")
    transport = _stdio_transport(
        server, timeout=0.2, termination_timeout=0.2, kill_timeout=0.2
    )
    payload = {
        "jsonrpc": "2.0",
        "method": "debug/fill",
        "params": {"data": "x" * 8192},
    }

    async def body():
        await transport.start()
        for _ in range(64):
            try:
                await transport.notify(payload, timeout=0.2)
            except zd.MCPTimeoutError:
                break
        started = time.monotonic()
        await asyncio.wait_for(transport.close(), 2)
        elapsed = time.monotonic() - started
        assert elapsed < 2
        assert transport.is_running is False
        await transport.close()

    run(body())


def test_stdio_era_consistency(stdio_server) -> None:
    """Rule MCP-STDIO-ERA-CONSISTENCY: legacy and modern are complementary."""
    server = stdio_server("legacy")
    client = _stdio_client(server)

    async def body():
        async with client:
            transport = client._transport
            assert transport.supports_discover is False
            assert transport.is_legacy is True
            assert transport.is_modern is False
            assert transport.is_legacy is not transport.is_modern
            assert client.is_modern is False
            assert client.protocol_version in zd.HANDSHAKE_PROTOCOL_VERSIONS

    run(body())


def test_stdio_missing_command_is_transport_error() -> None:
    """Rule MCP-STDIO-MISSING: a missing executable is an MCP transport error."""
    cls = _stdio_class()

    async def body():
        with pytest.raises(zd.MCPTransportError):
            transport = cls("/definitely/not/a/real/zerodep-command")
            await transport.start()

    run(body())


@pytest.mark.skipif(os.name != "posix", reason="POSIX default environment")
def test_stdio_env_and_cwd(stdio_server, tmp_path) -> None:
    """Rule MCP-STDIO-ENV: inherited defaults plus caller env, and cwd."""
    work = tmp_path / "work"
    work.mkdir()
    server = stdio_server(
        "legacy",
        env={"ZD_STDIO_TEST": "yes"},
        cwd=work,
    )
    transport = _stdio_transport(server)

    async def body():
        await transport.start()
        try:
            return await transport.request(
                {"jsonrpc": "2.0", "id": 1, "method": "debug/env"},
                timeout=3,
            )
        finally:
            await transport.close()

    reply = run(body())
    payload = reply["result"]
    child_env = payload["env"]
    assert child_env["ZD_STDIO_TEST"] == "yes"
    for name in ("HOME", "LOGNAME", "PATH", "SHELL", "TERM", "USER"):
        value = os.environ.get(name)
        if value is None or value.startswith("()"):
            assert name not in child_env
        else:
            assert child_env[name] == value
    assert Path(payload["cwd"]).resolve() == work.resolve()


def test_stdio_mrtr_input_required(stdio_server) -> None:
    """Rule MCP-STDIO-MRTR: input_required is retried through call_tool."""
    server = stdio_server("legacy", capture=True)
    client = _stdio_client(server, protocol_version=zd.HANDSHAKE_PROTOCOL_VERSIONS[0])

    async def body():
        async with client:
            return await client.call_tool(
                "mrtr",
                {},
                input_handler=lambda request: {"req-1": {"action": "accept"}},
            )

    result = run(body())
    messages = _captured_lines(server)
    calls = [message for message in messages if message["method"] == "tools/call"]
    assert len(calls) == 2
    assert calls[1]["params"]["inputResponses"] == {"req-1": {"action": "accept"}}
    assert calls[1]["params"]["requestState"] == "state-1"
    assert result.text == "mrtr complete"
    assert result.result_type == "complete"


def test_stdio_ping(stdio_server) -> None:
    """Rule MCP-STDIO-PING: a server ping gets an empty-result reply."""
    server = stdio_server("ping", capture=True)
    client = _stdio_client(server)

    async def body():
        async with client:
            await client.list_tools()

    run(body())
    replies = [
        message
        for message in _captured_lines(server)
        if message.get("id") == "srv-ping-1"
    ]
    assert replies
    assert replies[-1]["result"] == {}
    assert "error" not in replies[-1]


def test_stdio_unknown_request(stdio_server) -> None:
    """Rule MCP-STDIO-UNKNOWN-REQUEST: unknown server requests get -32601."""
    server = stdio_server("unknown_request", capture=True)
    client = _stdio_client(server)

    async def body():
        async with client:
            await client.list_tools()

    run(body())
    replies = [
        message for message in _captured_lines(server) if message.get("id") == "srv-x"
    ]
    assert replies
    assert replies[-1]["error"]["code"] == -32601
    assert "result" not in replies[-1]


def _pid_is_alive(pid: int) -> bool:
    """Return whether *pid* is still running, without signalling it."""
    if os.name == "nt":
        listed = subprocess.run(
            ["tasklist", "/FI", f"PID eq {pid}", "/NH"],
            capture_output=True,
            text=True,
            check=False,
        )
        return str(pid) in listed.stdout
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    return True


def _force_kill(pid: int) -> None:
    """Kill *pid* and ignore a process that is already gone."""
    if os.name == "nt":
        subprocess.run(
            ["taskkill", "/F", "/PID", str(pid)],
            capture_output=True,
            check=False,
        )
        return
    try:
        os.kill(pid, 9)
    except (ProcessLookupError, PermissionError):
        pass


def test_stdio_clean_exit_reaps_grandchild(stdio_server, tmp_path) -> None:
    """Rule MCP-STDIO-CLEAN-EXIT-REAPS-GRANDCHILD: close reaps the group."""
    pid_path = tmp_path / "grandchild.pid"
    server = stdio_server(
        "grandchild",
        env={"FAKE_STDIO_GRANDCHILD": str(pid_path)},
    )
    transport = _stdio_transport(server, termination_timeout=0.5, kill_timeout=0.5)

    async def body():
        await transport.start()
        pid = None
        try:
            deadline = time.monotonic() + 3
            while (  # noqa: ASYNC110 - polling a file the child writes
                not pid_path.exists() and time.monotonic() < deadline
            ):
                await asyncio.sleep(0.02)
            assert pid_path.exists()
            pid = int(pid_path.read_text())
            await asyncio.wait_for(transport.close(), 5)
            deadline = time.monotonic() + 2
            while time.monotonic() < deadline:
                if not _pid_is_alive(pid):
                    return
                await asyncio.sleep(0.02)
            pytest.fail(f"grandchild {pid} survived close()")
        finally:
            if pid is not None:
                _force_kill(pid)
            if transport.is_running:
                await asyncio.wait_for(transport.close(), 5)

    run(body())


def test_stdio_subscription_rejected(stdio_server) -> None:
    """Rule MCP-STDIO-SUBSCRIPTION: subscriptions/listen is HTTP-only."""
    server = stdio_server("legacy")
    client = _stdio_client(server)

    async def body():
        async with client:
            with pytest.raises(zd.MCPProtocolError):
                await client.subscribe({"toolsListChanged": True})

    run(body())


def test_stdio_windows_command_resolution(monkeypatch) -> None:
    """Rule MCP-STDIO-WIN-RESOLVE: Windows finds npx.cmd behind a bare npx."""
    mapping = {
        "npx.cmd": r"C:\Program Files\nodejs\npx.cmd",
        "uvx.exe": r"C:\tools\uvx.exe",
    }
    monkeypatch.setattr(zd.shutil, "which", mapping.get)
    resolve = _require_attr(zd, "_windows_executable")
    assert resolve("npx") == r"C:\Program Files\nodejs\npx.cmd"
    assert resolve("uvx") == r"C:\tools\uvx.exe"
    assert resolve("python") == "python"


def test_stdio_windows_command_prefers_an_exact_match(monkeypatch) -> None:
    """Rule MCP-STDIO-WIN-RESOLVE: a resolved bare name beats an extension."""

    def probe(name: str) -> str | None:
        return rf"C:\bin\{name}" if name in ("tool", "tool.exe") else None

    monkeypatch.setattr(zd.shutil, "which", probe)
    resolve = _require_attr(zd, "_windows_executable")
    assert resolve("tool") == r"C:\bin\tool"


def test_stdio_windows_command_survives_a_probe_failure(monkeypatch) -> None:
    """Rule MCP-STDIO-WIN-RESOLVE: a failing probe leaves the command intact."""

    def refuse(_name: str) -> None:
        raise OSError("executable probing is blocked")

    monkeypatch.setattr(zd.shutil, "which", refuse)
    resolve = _require_attr(zd, "_windows_executable")
    assert resolve("npx") == "npx"


def test_stdio_spawn_options_posix(monkeypatch) -> None:
    """Rule MCP-STDIO-SPAWN: POSIX children start in their own session."""
    transport = _stdio_class()("npx", ["-y", "@scope/server"])
    monkeypatch.setattr(zd.sys, "platform", "linux")
    command, options = transport._spawn_options()
    assert command == "npx"
    assert options == {"start_new_session": True}


def test_stdio_spawn_options_windows(monkeypatch) -> None:
    """Rule MCP-STDIO-SPAWN: Windows resolves the command and hides the console."""
    flag = 0x08000000
    monkeypatch.setattr(zd.subprocess, "CREATE_NO_WINDOW", flag, raising=False)
    monkeypatch.setattr(
        zd.shutil,
        "which",
        lambda name: r"C:\nodejs\npx.cmd" if name == "npx.cmd" else None,
    )
    monkeypatch.setattr(zd.sys, "platform", "win32")
    transport = _stdio_class()("npx", ["-y", "@scope/server"])
    command, options = transport._spawn_options()
    assert command == r"C:\nodejs\npx.cmd"
    assert options == {"creationflags": flag}


# ── legacy HTTP+SSE fake server ──


SSE_TOOL = {
    "name": "echo",
    "description": "Echo text",
    "inputSchema": {
        "type": "object",
        "properties": {"text": {"type": "string"}},
        "required": ["text"],
    },
}


def _sse_message(message: Mapping[str, Any], payload: Any) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": message.get("id"), "result": payload}


class SseServer:
    """Legacy HTTP+SSE server with resume, retry, keep-alive and error modes."""

    def __init__(self, scenario: str = "normal") -> None:
        self.scenario = scenario
        self.requests: list[dict[str, Any]] = []
        self.lock = threading.Lock()
        self.messages: queue.Queue[Any] = queue.Queue()
        self.stop_event = threading.Event()
        self.get_count = 0
        self.stream_closed = threading.Event()
        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), _SseHandler)
        self.httpd.daemon_threads = True
        self.httpd.fake = self  # type: ignore[attr-defined]
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)

    @property
    def url(self) -> str:
        host, port = self.httpd.server_address[:2]
        return f"http://{host}:{port}/mcp"

    def start(self) -> None:
        self.thread.start()

    def stop(self) -> None:
        self.stop_event.set()
        self.messages.put(None)
        self.httpd.shutdown()
        self.httpd.server_close()
        self.thread.join(timeout=2)

    def record(self, handler: BaseHTTPRequestHandler, body: bytes) -> None:
        try:
            parsed = json.loads(body) if body else None
        except json.JSONDecodeError:
            parsed = None
        entry = {
            "method": handler.command,
            "path": handler.path,
            "headers": {name.lower(): value for name, value in handler.headers.items()},
            "body": parsed,
        }
        with self.lock:
            self.requests.append(entry)

    def requests_for(self, method: str) -> list[dict[str, Any]]:
        with self.lock:
            return [entry for entry in self.requests if entry["method"] == method]

    def posts_for(self, method: str) -> list[dict[str, Any]]:
        return [
            entry
            for entry in self.requests_for("POST")
            if isinstance(entry["body"], dict) and entry["body"].get("method") == method
        ]

    def start_stream(self, handler: BaseHTTPRequestHandler) -> None:
        handler.send_response(200)
        handler.send_header("Content-Type", "text/event-stream")
        handler.send_header("Cache-Control", "no-cache")
        handler.send_header("Connection", "close")
        handler.end_headers()
        handler.wfile.flush()
        handler.close_connection = True

    def send_event(
        self,
        handler: BaseHTTPRequestHandler,
        data: str,
        *,
        event: str | None = None,
        event_id: str | None = None,
        retry: int | None = None,
    ) -> None:
        lines: list[str] = []
        if event is not None:
            lines.append(f"event: {event}")
        if event_id is not None:
            lines.append(f"id: {event_id}")
        if retry is not None:
            lines.append(f"retry: {retry}")
        for line in data.split("\n") if data else [""]:
            lines.append(f"data: {line}")
        handler.wfile.write(("\n".join(lines) + "\n\n").encode("utf-8"))
        handler.wfile.flush()

    def handle_get(self, handler: BaseHTTPRequestHandler) -> None:
        if self.scenario == "cross_origin":
            self.start_stream(handler)
            port = handler.server.server_address[1]
            self.send_event(
                handler,
                f"http://localhost:{port}/messages",
                event="endpoint",
            )
            return
        self.start_stream(handler)
        self.send_event(handler, "/messages", event="endpoint")
        with self.lock:
            self.get_count += 1
            connection = self.get_count
        if self.scenario == "multi_resume" and connection <= 2:
            return
        if self.scenario in ("resume", "retry") and connection == 1:
            self.send_event(
                handler,
                "",
                event_id="prime-1",
                retry=200 if self.scenario == "retry" else None,
            )
            return
        if self.scenario in ("keepalive", "keepalive_unknown", "unknown_id"):
            self.send_event(handler, "")
        self.stream_messages(handler)

    def stream_messages(self, handler: BaseHTTPRequestHandler) -> None:
        while not self.stop_event.is_set():
            try:
                message = self.messages.get(timeout=0.05)
            except queue.Empty:
                if self.scenario == "close_stream":
                    try:
                        handler.wfile.write(b": ping\n\n")
                        handler.wfile.flush()
                    except OSError:
                        self.stream_closed.set()
                        break
                continue
            if message is None:
                break
            if isinstance(message, tuple) and message[0] == "raw":
                data = message[1]
            else:
                data = json.dumps(message, separators=(",", ":"))
            self.send_event(handler, data, event="message")

    def respond_empty(
        self,
        handler: BaseHTTPRequestHandler,
        status: int,
        *,
        headers: Mapping[str, str] | None = None,
    ) -> None:
        handler.send_response(status)
        if headers:
            for name, value in headers.items():
                handler.send_header(name, value)
        handler.send_header("Content-Length", "0")
        handler.send_header("Connection", "close")
        handler.end_headers()
        handler.wfile.flush()
        handler.close_connection = True

    def handle_post(self, handler: BaseHTTPRequestHandler, body: bytes) -> None:
        message = json.loads(body) if body else {}
        method = message.get("method")
        if method is None:
            self.respond_empty(handler, 202)
            return
        if method == "initialize":
            result = {
                "protocolVersion": zd.LEGACY_PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": True}},
                "serverInfo": {"name": "sse-fake", "version": "1.0.0"},
            }
            self.messages.put(_sse_message(message, result))
            self.respond_empty(handler, 202)
            return
        if method == "notifications/initialized":
            self.respond_empty(handler, 202)
            return
        if method == "tools/list":
            if self.scenario == "post_202_no_response":
                self.respond_empty(handler, 202)
                return
            if self.scenario == "malformed_then_ok":
                self.messages.put(("raw", "{not-json}"))
            if self.scenario == "ping":
                self.messages.put(
                    {
                        "jsonrpc": "2.0",
                        "id": "srv-ping-1",
                        "method": "ping",
                    }
                )
            if self.scenario in ("keepalive_unknown", "unknown_id"):
                self.messages.put(
                    {"jsonrpc": "2.0", "id": 987654, "result": {"tools": []}}
                )
            self.messages.put(_sse_message(message, {"tools": [SSE_TOOL]}))
            self.respond_empty(handler, 202)
            return
        if method == "tools/call":
            result = {
                "content": [{"type": "text", "text": "sse ok"}],
                "isError": False,
            }
            self.messages.put(_sse_message(message, result))
            self.respond_empty(handler, 202)
            return
        self.messages.put(
            {
                "jsonrpc": "2.0",
                "id": message.get("id"),
                "error": {"code": -32601, "message": "method not found"},
            }
        )
        self.respond_empty(handler, 202)

    def handle_delete(self, handler: BaseHTTPRequestHandler, body: bytes) -> None:
        self.respond_empty(handler, 204)


class _SseHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *args: Any) -> None:
        pass

    @property
    def fake(self) -> SseServer:
        return self.server.fake  # type: ignore[attr-defined]

    def _read_body(self) -> bytes:
        length = int(self.headers.get("Content-Length") or 0)
        return self.rfile.read(length) if length else b""

    def do_GET(self) -> None:
        self.fake.record(self, b"")
        try:
            self.fake.handle_get(self)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def do_POST(self) -> None:
        body = self._read_body()
        self.fake.record(self, body)
        try:
            self.fake.handle_post(self, body)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def do_DELETE(self) -> None:
        body = self._read_body()
        self.fake.record(self, body)
        try:
            self.fake.handle_delete(self, body)
        except (BrokenPipeError, ConnectionResetError):
            pass


@pytest.fixture
def sse_server():
    servers: list[SseServer] = []

    def make(scenario: str = "normal") -> SseServer:
        server = SseServer(scenario)
        server.start()
        servers.append(server)
        return server

    yield make
    for server in servers:
        server.stop()


# ── legacy HTTP+SSE rules ──


@pytest.mark.parametrize(
    "kind",
    ["from_sse", "transport_kwarg"],
    ids=["MCP-SSE-FROM-SSE", "MCP-SSE-TRANSPORT-KWARG"],
)
def test_sse_forces_legacy_get(sse_server, kind: str) -> None:
    """Rule MCP-SSE-CONNECT: GET text/event-stream, then POST the endpoint."""
    server = sse_server("normal")
    client = (
        _sse_client(server)
        if kind == "from_sse"
        else _sse_client_with_transport(server)
    )

    async def body():
        async with client:
            return await client.list_tools()

    tools = run(body())
    assert [tool.name for tool in tools] == ["echo"]
    first = server.requests[0]
    assert first["method"] == "GET"
    assert "text/event-stream" in first["headers"]["accept"]
    assert server.posts_for("initialize")
    assert server.posts_for("tools/list")


def test_sse_keepalive_and_unknown_ids(sse_server) -> None:
    """Rule MCP-SSE-ID-KEEPALIVE: empty data is ignored; ids still match."""
    server = sse_server("keepalive_unknown")
    client = _sse_client(server)

    async def body():
        async with client:
            return await client.list_tools()

    tools = run(body())
    assert [tool.name for tool in tools] == ["echo"]


def test_sse_cross_origin_endpoint_refused(sse_server) -> None:
    """Rule MCP-SSE-ORIGIN: an endpoint on another origin is refused."""
    server = sse_server("cross_origin")
    client = _sse_client(server)

    async def body():
        async with client:
            await client.list_tools()

    with pytest.raises(zd.MCPProtocolError) as excinfo:
        run(body())
    assert "different origin" in str(excinfo.value)
    assert server.posts_for("initialize") == []


def test_sse_resume_with_last_event_id(sse_server) -> None:
    """Rule MCP-SSE-RESUME: a closed stream resumes with Last-Event-ID."""
    server = sse_server("resume")
    client = _sse_client(server, sse_reconnect_delay=0.05)

    async def body():
        async with client:
            return await client.list_tools()

    tools = run(body())
    gets = server.requests_for("GET")
    assert [tool.name for tool in tools] == ["echo"]
    assert len(gets) >= 2
    assert "last-event-id" not in gets[0]["headers"]
    resumed = [entry for entry in gets if "last-event-id" in entry["headers"]]
    assert resumed
    assert resumed[-1]["headers"]["last-event-id"] == "prime-1"


def test_sse_reconnect_budget_resets_per_break(sse_server) -> None:
    """Rule MCP-SSE-RECONNECT-BUDGET: every break gets a fresh retry budget."""
    server = sse_server("multi_resume")
    client = _sse_client(server, sse_reconnect_attempts=1, sse_reconnect_delay=0.02)

    async def body():
        async with client:
            return await client.list_tools()

    tools = run(body())
    assert [tool.name for tool in tools] == ["echo"]
    assert len(server.requests_for("GET")) >= 3


def test_sse_retry_delay(sse_server) -> None:
    """Rule MCP-SSE-RETRY: retry: overrides the configured reconnect delay."""
    server = sse_server("retry")
    client = _sse_client(server, sse_reconnect_delay=2.5)
    started = time.monotonic()

    async def body():
        async with client:
            return await client.list_tools()

    tools = run(body())
    elapsed = time.monotonic() - started
    assert [tool.name for tool in tools] == ["echo"]
    assert len(server.requests_for("GET")) >= 2
    assert elapsed >= 0.15
    assert elapsed < 2.0


def test_sse_close_releases_stream_and_is_idempotent(sse_server) -> None:
    """Rule MCP-SSE-CLOSE: close releases the GET stream and later calls fail.

    Legacy HTTP+SSE (2024-11-05) has no session id, so close sends no DELETE.
    """
    server = sse_server("close_stream")
    client = _sse_client(server)

    async def body():
        async with client:
            tools = await client.list_tools()
            assert [tool.name for tool in tools] == ["echo"]
        await client.close()
        await client.close()
        with pytest.raises(zd.MCPTransportError):
            await client.list_tools()

    error: Exception | None = None
    try:
        run(body())
    except Exception as exc:
        error = exc
    released = server.stream_closed.wait(3.0)
    assert released, "close did not release the SSE GET stream"
    assert server.requests_for("DELETE") == []
    if error is not None:
        raise error


def test_sse_post_202_is_not_a_response(sse_server) -> None:
    """Rule MCP-SSE-202: a bodiless 202 does not resolve a request."""
    server = sse_server("post_202_no_response")
    client = _sse_client(server, timeout=0.3, io_timeout=0.3)

    async def body():
        async with client:
            await client.list_tools()

    with pytest.raises(zd.MCPTimeoutError):
        run(body())


def test_sse_pending_timeout(sse_server) -> None:
    """Rule MCP-SSE-PENDING-TIMEOUT: a missing response times out promptly."""
    server = sse_server("post_202_no_response")
    client = _sse_client(server, timeout=5.0, io_timeout=0.3)

    async def body():
        try:
            await client.initialize()
            started = time.monotonic()
            with pytest.raises(zd.MCPTimeoutError):
                await asyncio.wait_for(client.list_tools(), 2)
            return time.monotonic() - started
        finally:
            await client.close()

    elapsed = run(body())
    assert 0.2 <= elapsed < 1.0


def test_sse_close_fails_waiter(sse_server) -> None:
    """Rule MCP-SSE-CLOSE-FAILS-WAITER: close fails a pending call."""
    server = sse_server("post_202_no_response")
    client = _sse_client(server, timeout=10.0, io_timeout=5.0)

    async def body():
        await client.initialize()
        task = asyncio.create_task(client.list_tools())
        await asyncio.sleep(0.1)
        await asyncio.wait_for(client.close(), 2)
        with pytest.raises(zd.MCPTransportError):
            await asyncio.wait_for(task, 2)

    run(body())


def test_sse_malformed_event(sse_server) -> None:
    """Rule MCP-SSE-MALFORMED-EVENT: a bad event is skipped without a reconnect."""
    server = sse_server("malformed_then_ok")
    client = _sse_client(server)

    async def body():
        async with client:
            return await client.list_tools()

    tools = run(body())
    assert [tool.name for tool in tools] == ["echo"]
    assert len(server.requests_for("GET")) == 1


def test_sse_ping(sse_server) -> None:
    """Rule MCP-SSE-PING: a stream ping gets a reply POST with the same id."""
    server = sse_server("ping")
    client = _sse_client(server)

    async def body():
        async with client:
            tools = await client.list_tools()
            reply = None
            deadline = time.monotonic() + 2
            while time.monotonic() < deadline:
                replies = [
                    entry["body"]
                    for entry in server.requests_for("POST")
                    if isinstance(entry["body"], dict)
                    and entry["body"].get("id") == "srv-ping-1"
                ]
                if replies:
                    reply = replies[-1]
                    break
                await asyncio.sleep(0.02)
            return tools, reply

    tools, reply = run(body())
    assert [tool.name for tool in tools] == ["echo"]
    assert reply is not None
    assert reply["result"] == {}
    assert "error" not in reply


def test_sse_tools_end_to_end(sse_server) -> None:
    """Rule MCP-SSE-TOOLS: tools/list and tools/call work over from_sse."""
    server = sse_server("normal")
    client = _sse_client(server)

    async def body():
        async with client:
            tools = await client.list_tools()
            result = await client.call_tool("echo", {"text": "hi"})
            return tools, result

    tools, result = run(body())
    assert [tool.name for tool in tools] == ["echo"]
    assert result.text == "sse ok"
    methods = [
        entry["body"]["method"]
        for entry in server.requests_for("POST")
        if isinstance(entry["body"], dict)
    ]
    assert methods[:4] == [
        "initialize",
        "notifications/initialized",
        "tools/list",
        "tools/call",
    ]
