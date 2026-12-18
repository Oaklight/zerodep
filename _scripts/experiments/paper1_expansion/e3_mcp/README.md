# E3 closure for mcp (not in the frozen 39-module sibling_closure.csv)

`mcp` postdates the `4e731c6b...` revision `e3/closure.py` and
`e3/sibling_closure.csv` are pinned to (checksum-verified against a frozen
39-module `install_footprint.json` survey), so it has no row there. This
directory computes the same closure methodology
(`closure_mcp.py`, adapted from `e3/closure.py`) at the current
working-tree HEAD instead of appending to the frozen file, to avoid breaking
its checksum invariant with a mixed-revision row.

Result (`closure_mcp.csv`): mcp's sibling closure is 4 modules
(`httpclient`, `jsonrpc`, `mcp`, `sse`) and 447642 bytes total
(238000 bytes for `mcp/mcp.py` itself, 209642 bytes of sibling deps),
at commit `da1852a3a2da28b2e307b7856cab38cd1416285a`.
