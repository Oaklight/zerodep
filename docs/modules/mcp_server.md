# MCP 服务端

Model Context Protocol 服务端 -- 零依赖，仅标准库，Python 3.10+。

> **可替代:** `mcp`（官方 SDK，服务端部分）

## 概述

`mcp_server` 模块实现了 [Model Context Protocol](https://modelcontextprotocol.io/specification/2026-07-28) 的服务端。`MCPServer` 是与传输无关的分发器：它负责信封校验、版本协商、工具、ping 与订阅，再挂接到内置的某一种传输上。

| 文件 | 说明 | 依赖 |
|------|------|------|
| `mcp_server.py` | MCP 服务端：协议分发器、stdio、Streamable HTTP 与旧版 HTTP+SSE 传输 | `httpserver`、`jsonrpc`、`sse` |

- **现代协议（`2026-07-28`）** -- 无状态发现、工具与订阅。
- **握手兼容** -- `2025-11-25` 至 `2024-11-05` 的 `initialize` 流程。
- **传输方式** -- `StdioServer`、`StreamableHTTPServer`，以及已弃用的 `LegacySSEServer`。

认证、授权、主机策略与工具实现都留在模块之外。HTTP 宿主可以把主体信息挂到 `request.state`，并通过 `session_owner` 绑定会话。

## 如何在你的项目中使用

使用 CLI 复制模块及其依赖：

```bash
zerodep add mcp_server
```

或直接复制文件：

```bash
cp mcp_server/mcp_server.py httpserver/httpserver.py jsonrpc/jsonrpc.py sse/sse.py your_project/
```

## 快速开始

```python
import asyncio

from mcp_server import MCPServer, StdioServer

TOOL = {
    "name": "add",
    "inputSchema": {
        "type": "object",
        "properties": {"a": {"type": "integer"}, "b": {"type": "integer"}},
        "required": ["a", "b"],
    },
}


async def list_tools(ctx, params):
    return {"tools": [TOOL]}


async def call_tool(ctx, name, arguments):
    return {
        "content": [{"type": "text", "text": str(arguments["a"] + arguments["b"])}],
        "isError": False,
    }


server = MCPServer(
    "example",
    version="1.0.0",
    list_tools=list_tools,
    call_tool=call_tool,
)


async def main() -> None:
    reader, writer = ...  # 来自管道或子进程
    await StdioServer(server).serve(reader, writer)


asyncio.run(main())
```

工具是异步可调用对象。第一个参数是 `RequestContext`；在嵌套调用中，`get_request_context()` 返回同一个上下文。工具失败应放在结果里返回，而不是抛出异常。

也可以逐个注册处理函数：

```python
server.register_handler("tools/list", list_tools_handler)
server.register_handler("tools/call", call_tool_handler)
server.register_notification_handler("notifications/initialized", on_initialized)
```

## 传输方式

### stdio

```python
await StdioServer(server).serve(reader, writer)
```

`StdioServer` 在 `asyncio.StreamReader`/`StreamWriter` 之上使用换行分隔的 JSON。

### Streamable HTTP

```python
from httpserver import App
from mcp_server import StreamableHTTPServer

app = App()
StreamableHTTPServer(server, path="/mcp").register(app)
```

`register()` 添加 `GET`、`POST`、`DELETE` 路由以及启动/关闭钩子。传入 `json_response=True` 时，普通调用返回一个 JSON 响应体，而不是请求级 SSE 流。`session_owner` 把请求映射到逻辑所有者，从而把握手会话绑定到该所有者；`validate_host` 与 `validate_origin` 用于拒绝不允许的请求。

### 旧版 HTTP+SSE（已弃用）

```python
from mcp_server import LegacySSEServer

LegacySSEServer(server).register(app)
```

这提供 `2024-11-05` 的 HTTP+SSE 传输。新部署请优先使用 Streamable HTTP。

## 订阅

把带 `subscribe` 与 `publish` 方法的总线作为 `subscription_bus` 传入。单进程服务端可直接使用 `InMemorySubscriptionBus`：

```python
from mcp_server import InMemorySubscriptionBus

bus = InMemorySubscriptionBus()
server = MCPServer("example", subscription_bus=bus)
await bus.publish({"method": "notifications/tools/list_changed"})
```

发布方不会等待慢速流；订阅队列满时该流会被关闭。

## 错误

`MCPError` 携带 JSON-RPC 错误 `code`、`message` 与可选 `data`。模块提供标准错误码（`PARSE_ERROR`、`INVALID_REQUEST`、`METHOD_NOT_FOUND`、`INVALID_PARAMS`、`INTERNAL_ERROR`），以及 MCP 专用的 `HEADER_MISMATCH`、`MISSING_REQUIRED_CLIENT_CAPABILITY` 与 `UNSUPPORTED_PROTOCOL_VERSION`。
