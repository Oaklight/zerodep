"""Run the predeclared mcp E1 operations against the shared reference server
using zerodep's own MCPClient. Prints one JSON object per line to stdout:
{"pair_id": ..., "ok": bool, "payload": <to_dict() result> or None, "error": str or None}
"""

from __future__ import annotations

import asyncio
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "mcp"))

from mcp import HANDSHAKE_PROTOCOL_VERSIONS, MCPClient  # noqa: E402


async def run(url: str) -> list[dict]:
    out = []
    async with MCPClient(
        url, protocol_version=HANDSHAKE_PROTOCOL_VERSIONS[0], allow_legacy=False
    ) as client:
        try:
            result = client.initialize_result
            out.append({"pair_id": "mcp/TestInitialize", "ok": True, "payload": result.to_dict(), "error": None})
        except Exception as exc:  # noqa: BLE001
            out.append({"pair_id": "mcp/TestInitialize", "ok": False, "payload": None, "error": repr(exc)})

        try:
            tools = await client.list_tools()
            out.append(
                {
                    "pair_id": "mcp/TestListTools",
                    "ok": True,
                    "payload": [t.to_dict() for t in tools],
                    "error": None,
                }
            )
        except Exception as exc:  # noqa: BLE001
            out.append({"pair_id": "mcp/TestListTools", "ok": False, "payload": None, "error": repr(exc)})

        try:
            call_result = await client.call_tool("echo", {"text": "hello operation contract"})
            out.append(
                {"pair_id": "mcp/TestCallTool", "ok": True, "payload": call_result.to_dict(), "error": None}
            )
        except Exception as exc:  # noqa: BLE001
            out.append({"pair_id": "mcp/TestCallTool", "ok": False, "payload": None, "error": repr(exc)})
    return out


if __name__ == "__main__":
    url = sys.argv[1]
    results = asyncio.run(run(url))
    for r in results:
        print(json.dumps(r))
