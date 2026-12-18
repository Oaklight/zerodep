"""Standards-compliant reference MCP server used as the shared fixture for the
mcp E1 contract. Built entirely from the reference `mcp` SDK (2.3.0) so
neither client talks to zerodep-authored server code -- both clients
negotiate against the same independent implementation.

Exposes one tool ("echo") with a fixed, deterministic implementation so both
clients' tools/call results are directly comparable.
"""

from __future__ import annotations

import sys

from mcp.server.mcpserver import MCPServer

server = MCPServer(name="e1-mcp-fixture", version="1.0.0")


@server.tool()
def echo(text: str) -> str:
    """Return *text* unchanged."""
    return text


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    server.run(
        transport="streamable-http",
        host="127.0.0.1",
        port=port,
        streamable_http_path="/mcp",
    )
