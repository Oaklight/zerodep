"""Benchmark: zerodep mcp type parsing vs the official MCP SDK."""

from __future__ import annotations

import importlib.util
import json
import os
import sys

import pytest

# Every case takes the ``benchmark`` fixture.  Without the plugin they would
# be errors rather than skips.
pytest.importorskip("pytest_benchmark")

_this_dir = os.path.dirname(os.path.abspath(__file__))
_repo_root = os.path.dirname(_this_dir)

# Our ``mcp`` module shadows the installed package while this directory is on
# sys.path.  Import the reference package first, then load our module by path.
_saved_path = sys.path[:]
sys.path = [
    path for path in sys.path if os.path.abspath(path) not in (_this_dir, _repo_root)
]
_saved_mcp = {
    name: module
    for name, module in sys.modules.items()
    if name == "mcp" or name.startswith("mcp.")
}
for name in list(sys.modules):
    if name == "mcp" or name.startswith("mcp."):
        sys.modules.pop(name, None)

try:
    from mcp import types as mcp_ref
except ImportError:
    pytest.skip("official mcp SDK is not installed", allow_module_level=True)
finally:
    sys.path = _saved_path
    for name in list(sys.modules):
        if name == "mcp" or name.startswith("mcp."):
            sys.modules.pop(name, None)
    sys.modules.update(_saved_mcp)

_spec = importlib.util.spec_from_file_location(
    "zerodep_mcp_bench", os.path.join(_this_dir, "mcp.py")
)
if _spec is None or _spec.loader is None:
    pytest.skip("could not load mcp.py", allow_module_level=True)
mcp_zd = importlib.util.module_from_spec(_spec)
sys.modules["zerodep_mcp_bench"] = mcp_zd
_spec.loader.exec_module(mcp_zd)

# ── Data ──

TOOL = {
    "name": "get_weather",
    "title": "Weather Information Provider",
    "description": "Get current weather information for a location",
    "inputSchema": {
        "type": "object",
        "properties": {
            "location": {"type": "string", "description": "City name or zip code"}
        },
        "required": ["location"],
    },
    "outputSchema": {"type": "object"},
    "annotations": {"readOnlyHint": True},
    "icons": [{"src": "https://example.test/weather.png", "mimeType": "image/png"}],
    "execution": {"taskSupport": "optional"},
}

TOOL_LIST = {
    "tools": [
        {**TOOL, "name": f"tool-{index}", "title": f"Tool {index}"}
        for index in range(50)
    ],
    "nextCursor": "next-page",
}

CALL_RESULT = {
    "content": [
        {"type": "text", "text": "Current weather in New York: 72F"},
        {"type": "image", "data": "iVBORw0KGgo=", "mimeType": "image/png"},
        {"type": "resource_link", "uri": "https://example.test/weather", "name": "w"},
    ],
    "structuredContent": {"temperature": 72, "conditions": "Partly cloudy"},
    "isError": False,
}

INIT_RESULT = {
    "protocolVersion": mcp_zd.LATEST_PROTOCOL_VERSION,
    "capabilities": {
        "tools": {"listChanged": True},
        "resources": {"subscribe": True, "listChanged": True},
    },
    "serverInfo": {"name": "bench", "version": "1.0.0"},
    "instructions": "Benchmark server",
}


# ── Tool parsing ──


def test_tool_parse_zerodep(benchmark):
    benchmark(mcp_zd.MCPTool.from_dict, TOOL)


def test_tool_parse_reference(benchmark):
    benchmark(mcp_ref.Tool.model_validate, TOOL)


def test_tool_list_parse_zerodep(benchmark):
    benchmark(mcp_zd.ListToolsResult.from_dict, TOOL_LIST)


def test_tool_list_parse_reference(benchmark):
    benchmark(mcp_ref.ListToolsResult.model_validate, TOOL_LIST)


def test_call_result_parse_zerodep(benchmark):
    benchmark(mcp_zd.CallToolResult.from_dict, CALL_RESULT)


def test_call_result_parse_reference(benchmark):
    benchmark(mcp_ref.CallToolResult.model_validate, CALL_RESULT)


def test_initialize_parse_zerodep(benchmark):
    benchmark(mcp_zd.InitializeResult.from_dict, INIT_RESULT)


def test_initialize_parse_reference(benchmark):
    benchmark(mcp_ref.InitializeResult.model_validate, INIT_RESULT)


def test_tool_round_trip_zerodep(benchmark):
    benchmark(lambda: mcp_zd.MCPTool.from_dict(TOOL).to_dict())


def test_tool_round_trip_reference(benchmark):
    benchmark(
        lambda: mcp_ref.Tool.model_validate(TOOL).model_dump(
            by_alias=True, exclude_none=True
        )
    )


def test_json_serialize_zerodep(benchmark):
    tool = mcp_zd.MCPTool.from_dict(TOOL)
    benchmark(lambda: json.dumps(tool.to_dict(), separators=(",", ":")))
