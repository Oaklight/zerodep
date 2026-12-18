"""Run the predeclared mcp E1 operations against the shared reference server
using the reference mcp SDK's ClientSession. Prints one JSON object per line,
same schema as run_zerodep.py.
"""

from __future__ import annotations

import asyncio
import json
import sys

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client


async def run(url: str) -> list[dict]:
    out = []
    async with streamable_http_client(url) as (read, write):
        async with ClientSession(read, write) as session:
            try:
                result = await session.initialize()
                out.append(
                    {
                        "pair_id": "mcp/TestInitialize",
                        "ok": True,
                        "payload": result.model_dump(mode="json", by_alias=True, exclude_none=True),
                        "error": None,
                    }
                )
            except Exception as exc:  # noqa: BLE001
                out.append({"pair_id": "mcp/TestInitialize", "ok": False, "payload": None, "error": repr(exc)})

            try:
                tools_result = await session.list_tools()
                out.append(
                    {
                        "pair_id": "mcp/TestListTools",
                        "ok": True,
                        "payload": [
                            t.model_dump(mode="json", by_alias=True, exclude_none=True) for t in tools_result.tools
                        ],
                        "error": None,
                    }
                )
            except Exception as exc:  # noqa: BLE001
                out.append({"pair_id": "mcp/TestListTools", "ok": False, "payload": None, "error": repr(exc)})

            try:
                call_result = await session.call_tool("echo", {"text": "hello operation contract"})
                out.append(
                    {
                        "pair_id": "mcp/TestCallTool",
                        "ok": True,
                        "payload": call_result.model_dump(mode="json", by_alias=True, exclude_none=True),
                        "error": None,
                    }
                )
            except Exception as exc:  # noqa: BLE001
                out.append({"pair_id": "mcp/TestCallTool", "ok": False, "payload": None, "error": repr(exc)})
    return out


if __name__ == "__main__":
    url = sys.argv[1]
    results = asyncio.run(run(url))
    for r in results:
        print(json.dumps(r))
