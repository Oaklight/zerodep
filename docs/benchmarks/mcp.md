# MCP 基准测试

zerodep MCP 与官方 [`mcp`](https://pypi.org/project/mcp/) Python SDK 的 MCP 消息解析对比。

!!! info "测试环境"
    - **CPU:** x86_64 Linux
    - **Python:** 3.10.20
    - **工具:** pytest-benchmark 5.2.3（报告均值）
    - **参考库:** mcp 2.3.0
    - **最后更新:** 2026-11-28

## 实现

| 实现 | 文件/包 | 说明 |
|------|---------|------|
| **zerodep** | `mcp.py` | 仅标准库 dataclass，提供 `from_dict()` / `to_dict()` |
| **mcp** | *(参考)* | 官方 SDK，使用 Pydantic 模型 |

## 测试用例

| 用例 | 说明 |
|------|------|
| 工具解析 | 一个包含 schema、注解、图标与执行元数据的工具 |
| 工具往返 | 解析一个工具后再序列化 |
| 工具列表解析 | 含 50 个工具的 `tools/list` 页 |
| 调用结果解析 | 文本、图片、资源链接内容与结构化输出 |
| 初始化解析 | 协议版本、嵌套能力与服务器信息 |

## 结果（均值）

| 用例 | zerodep | mcp SDK | 比例 |
|------|---------|---------|------|
| 工具解析 | 2.91 μs | 4.67 μs | **快 1.6x** |
| 工具往返 | 2.69 μs | 7.28 μs | **快 2.7x** |
| 工具列表解析（50 个工具） | 128.9 μs | 143.1 μs | **快 1.1x** |
| 调用结果解析 | 7.65 μs | 8.56 μs | **快 1.1x** |
| 初始化解析 | 4.75 μs | 2.84 μs | 慢 1.7x |

## 关键结论

- **工具解析快 1.6x** -- 普通 dataclass 避免了 Pydantic 校验开销。
- **往返快 2.7x** -- 自定义 `to_dict()` 快于 `model_dump()`，同时仍保留未知字段。
- **50 工具页快 1.1x** -- 在真实 `tools/list` 页大小下仍有优势。
- **初始化解析慢 1.7x** -- 客户端会立即构建嵌套能力与服务器信息对象。绝对开销不到 2 μs，且每个连接只发生一次。
- **零依赖** -- 与参考库不同，本模块是单文件，只使用标准库和同级 zerodep 模块。

## stdio 传输层对比

除消息解析外，`mcp/test_mcp_stdio_benchmark.py` 还对比了 zerodep 的 stdio 传输与官方 `mcp` SDK（`mcp==2.3.0`）的端到端表现。所有用例都通过真实子进程和换行分隔的 JSON-RPC 通信（内置一个模拟的 echo 服务器）。

| 测试 | 说明 |
|------|------|
| stdio round-trip | zerodep `StdioTransport` / SDK stdio 会话各一次 `tools/list` 往返 |
| ping over transport | zerodep `StdioTransport` 上的一次原始请求/响应（`debug/ping`） |
| throughput | 每次测量发出 8 个并发 `tools/list` 请求 |
| initialize handshake | 启动子进程、initialize 握手、list tools、关闭（zerodep 与 SDK 各一例） |
| tools/list encode/parse | 解码、校验并重新编码 50 个工具的列表（zerodep 与 SDK 各一例） |

对应用例名：`test_bench_stdio_round_trip_zerodep`、`test_bench_stdio_round_trip_sdk`、`test_bench_stdio_transport_ping_zerodep`、`test_bench_stdio_throughput_zerodep`、`test_bench_stdio_start_initialize_shutdown_zerodep`、`test_bench_stdio_start_initialize_shutdown_sdk`、`test_bench_tools_list_encode_parse_zerodep`、`test_bench_tools_list_encode_parse_sdk`。另有 `test_stdio_round_trip_ratio_vs_sdk` 作为对比校验（zerodep 往返耗时须在 SDK 的 8 倍以内）。

## 自行运行

```bash
pip install pytest pytest-benchmark mcp==2.3.0
pytest mcp/test_mcp_benchmark.py --benchmark-only -v
pytest mcp/test_mcp_stdio_benchmark.py --benchmark-only -v
```

---

## 最新 CI 结果

<iframe loading="lazy" title="Benchmark: mcp"
  src="https://oaklight.github.io/zerodep/dev/bench/modules/mcp.html"
  width="100%" height="600" frameborder="0"
  style="border: 1px solid #dee2e6; border-radius: 8px;">
</iframe>

> 每次发版时通过 [Benchmark CI](https://github.com/Oaklight/zerodep/actions/workflows/benchmark.yml) 自动更新。

该 iframe 同时涵盖消息解析基准（`test_mcp_benchmark.py`）与 stdio 传输基准（`test_mcp_stdio_benchmark.py`）。
