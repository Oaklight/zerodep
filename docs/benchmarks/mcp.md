# MCP Benchmark

Apple-to-apple comparison of MCP message parsing between zerodep MCP and the official [`mcp`](https://pypi.org/project/mcp/) Python SDK.

!!! info "Test Environment"
    - **CPU:** x86_64 Linux
    - **Python:** 3.10.20
    - **Tool:** pytest-benchmark 5.2.3 (mean values reported)
    - **Reference:** mcp 2.3.0
    - **Last Updated:** 2026-11-28

## Implementations

| Implementation | File/Package | Description |
|----------------|--------------|-------------|
| **zerodep** | `mcp.py` | stdlib-only dataclasses with `from_dict()` / `to_dict()` |
| **mcp** | *(reference)* | Official SDK using Pydantic models |

## Cases Tested

| Case | Description |
|------|-------------|
| Tool parse | One tool with schemas, annotations, icons and execution metadata |
| Tool round-trip | Parse one tool, then serialize it back |
| Tool list parse | A `tools/list` page with 50 tools |
| Call result parse | Text, image and resource-link content plus structured output |
| Initialize parse | Protocol version, nested capabilities and server info |

## Results (Mean)

| Case | zerodep | mcp SDK | Ratio |
|------|---------|---------|-------|
| Tool parse | 2.91 μs | 4.67 μs | **1.6x faster** |
| Tool round-trip | 2.69 μs | 7.28 μs | **2.7x faster** |
| Tool list parse (50 tools) | 128.9 μs | 143.1 μs | **1.1x faster** |
| Call result parse | 7.65 μs | 8.56 μs | **1.1x faster** |
| Initialize parse | 4.75 μs | 2.84 μs | 1.7x slower |

## Key Takeaways

- **Tool parsing is 1.6x faster** -- plain dataclasses avoid Pydantic validation overhead.
- **Round-trips are 2.7x faster** -- custom `to_dict()` beats `model_dump()`, and unknown fields are still preserved.
- **A 50-tool page is 1.1x faster** -- the advantage holds at realistic `tools/list` page sizes.
- **Initialize parsing is 1.7x slower** -- the client eagerly builds nested capability and server-info objects. The absolute cost is under 2 μs and happens once per connection.
- **Zero dependencies** -- unlike the reference, the module is a single file that uses only the standard library plus sibling zerodep modules.

## Stdio Transport Benchmark

A second benchmark file, `mcp/test_mcp_stdio_benchmark.py`, compares zerodep's stdio transport against the official `mcp` SDK (pinned as `mcp==2.3.0`) over a real child-process, newline-delimited JSON-RPC channel. Every case spawns a local fake stdio server (`bench-stdio`); the zerodep cases run without the SDK, and the comparison cases skip when `mcp` is not importable.

| Test | Description |
|------|-------------|
| `test_bench_stdio_round_trip_zerodep` | One `tools/list` round trip through zerodep `StdioTransport` |
| `test_bench_stdio_round_trip_sdk` | One `tools/list` round trip through the official SDK stdio session |
| `test_bench_stdio_transport_ping_zerodep` | One raw request/response (`debug/ping`) through zerodep `StdioTransport` |
| `test_bench_stdio_throughput_zerodep` | Eight concurrent `tools/list` requests per measured round trip |
| `test_bench_stdio_start_initialize_shutdown_zerodep` | Spawn, initialize, list tools and shut down with zerodep (cold start) |
| `test_bench_stdio_start_initialize_shutdown_sdk` | Spawn, initialize, list tools and shut down with the SDK (cold start) |
| `test_bench_tools_list_encode_parse_zerodep` | Decode, validate and re-encode a 50-tool list with zerodep |
| `test_bench_tools_list_encode_parse_sdk` | Decode, validate and re-encode a 50-tool list with the SDK |

The stdio benchmark also ships a non-benchmark guard, `test_stdio_round_trip_ratio_vs_sdk`, which asserts zerodep's round trip stays within a generous factor (8x) of the SDK's. The transport ping isolates raw request/response latency, the throughput case measures pipelined `tools/list` requests, the cold-start cases cover the full spawn → initialize → list → shutdown path, and the encode/parse cases compare `ListToolsResult` handling of a realistic 50-tool payload (zerodep `from_dict()`/`to_dict()` vs the SDK's Pydantic `model_validate()`/`model_dump()`).

## Run It Yourself

```bash
pip install pytest pytest-benchmark mcp==2.3.0
pytest mcp/test_mcp_benchmark.py --benchmark-only -v
pytest mcp/test_mcp_stdio_benchmark.py --benchmark-only -v
```

---

## Latest CI Results

<iframe loading="lazy" title="Benchmark: mcp"
  src="https://oaklight.github.io/zerodep/dev/bench/modules/mcp.html"
  width="100%" height="600" frameborder="0"
  style="border: 1px solid #dee2e6; border-radius: 8px;">
</iframe>

The benchmark workflow publishes the current run for every release.
