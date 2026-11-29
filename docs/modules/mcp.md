# MCP

Model Context Protocol 客户端 -- 零依赖，仅标准库，Python 3.10+。

> **可替代:** `mcp`（官方 SDK，客户端部分）

## 概述

MCP 模块实现了 [Model Context Protocol](https://modelcontextprotocol.io/specification/2026-07-28) 的客户端，用于连接远程 MCP 服务器。它默认使用现代无状态修订版（`2026-07-28`）：客户端调用 `server/discover`，在每个请求的 `_meta` 中发送协议版本、客户端身份与能力，并通过 `MCP-Protocol-Version`、`Mcp-Method` 与 `Mcp-Name` 请求头镜像请求信息。早于现代修订版的服务器通过 `initialize` 握手（`2025-11-25` 及更早）处理，必要时再回退到已弃用的 HTTP+SSE 传输（`2024-11-05`）。

服务器支持现代修订版时，没有会话、没有 `initialize`、没有 `GET` 流，也没有 `DELETE`。每个请求相互独立；请求级 SSE 流提前中断时，客户端会换用新的请求 id 重发一次。

0.2 版本新增多轮往返请求（MRTR）、`x-mcp-header` 工具参数请求头、`subscriptions/listen` 变更流、逐结果服务器信息、逐请求日志级别与显式缓存提示。0.3 版本新增资源、资源模板、提示与 completion。

| 文件 | 说明 | 依赖 |
|------|------|------|
| `mcp.py` | MCP 客户端：协议类型、现代发现、Streamable HTTP 传输、旧版握手与 HTTP+SSE 回退 | `jsonrpc`、`httpclient`、`sse` |

模块由五层组成：

1. **协议类型** -- 容错 dataclass 模型，保留未知字段
2. **Streamable HTTP 传输** -- 每条客户端消息一个 `POST`，支持 JSON 或请求级 SSE 响应
3. **现代发现** -- `server/discover`、逐请求 `_meta`、无会话
4. **旧版兼容** -- `initialize` 握手与 2024-11-05 HTTP+SSE 回退
5. **`MCPClient`** -- 生命周期、工具、资源、提示与 completion

## 如何在你的项目中使用

使用 CLI 复制模块及其依赖：

```bash
zerodep add mcp
```

或直接复制文件：

```bash
cp mcp/mcp.py jsonrpc/jsonrpc.py httpclient/httpclient.py sse/sse.py your_project/
```

然后导入客户端：

```python
from mcp import MCPClient
```

## 快速开始

```python
import asyncio

from mcp import MCPClient


async def main() -> None:
    async with MCPClient(
        "https://example.com/mcp",
        headers={"Authorization": "Bearer ..."},
        timeout=30.0,
    ) as client:
        tools = await client.list_tools()
        for tool in tools:
            print(tool.name, tool.input_schema)

        result = await client.call_tool("get_weather", {"location": "Paris"})
        if result.is_error:
            print("工具失败:", result.text)
        else:
            print(result.text, result.structured_content)


asyncio.run(main())
```

`MCPClient` 在进入上下文时完成初始化。工具级失败通过 `CallToolResult.is_error` 返回，不会抛出异常。协议错误、HTTP 错误和传输失败分别使用不同的异常类型。

### 传输方式

默认使用 Streamable HTTP。另外两种传输通过独立构造函数使用：

```python
# 本地服务器通过 stdin/stdout 通信：每行一个 JSON-RPC 对象，日志走 stderr。
async with MCPClient.from_stdio(
    "python", ["server.py"], env={"TOKEN": token}
) as client:
    tools = await client.list_tools()

# 仅使用旧版 HTTP+SSE：不尝试 Streamable HTTP。
async with MCPClient.from_sse("https://example.com/sse") as client:
    tools = await client.list_tools()
```

stdio 直接使用 `initialize` 握手，与官方 SDK 一致，从不发送 `server/discover`。关闭客户端会关闭子进程 stdin，等待其退出；不退出时先 `terminate()` 再 `kill()`。`MCPClient(url, transport="sse")` 等价于 `from_sse`，该模式默认提供 `2024-11-05`。旧版流中断时，客户端携带 `Last-Event-ID` 重连，最多 `sse_reconnect_attempts` 次（默认 3），并遵循服务器给出的 `retry:` 间隔。`subscriptions/listen` 仅支持 HTTP；在 stdio 上会抛出 `MCPProtocolError`。需要直接操作消息层时可使用导出的 `StdioTransport`。

### 多轮往返请求

服务器可以用 `resultType: "input_required"` 响应 `tools/call`。提供输入处理函数收集所需值；客户端会原样回传 `requestState`，并使用新的 JSON-RPC id 重试：

```python
async def handle_input(required):
    print("服务器需要:", required.input_requests)
    return {
        "login": {"action": "accept", "content": {"name": "octocat"}},
    }


result = await client.call_tool(
    "deploy",
    {"service": "api"},
    input_handler=handle_input,
    max_input_rounds=3,
)
```

未提供处理函数时，客户端抛出 `MCPInputRequiredError`，解析后的结果保存在 `.result`。

`max_input_rounds` 统计首次请求之后的重试次数：`N` 次重试允许 `N + 1` 次请求，默认值为 10。`max_input_rounds=0` 表示首次收到中间结果就抛出，不重试。只携带 `requestState` 的中间结果按轮询处理：客户端不发送 `inputResponses`，不调用处理函数，并在重试之间依次等待 50、100、200、250 毫秒。

### 工具参数请求头

调用 `list_tools()` 后，客户端会读取每个工具 `inputSchema` 中的 `x-mcp-header` 注解。执行 `tools/call` 时，把注解过的字符串、整数与布尔参数镜像到 `Mcp-Param-{Name}` 请求头。缺少参数与显式 `null` 不发送对应请求头；数组与对象没有请求头表示，也不发送。标量按官方 SDK 的规则渲染；非 ASCII、控制字符与首尾空白使用 Base64 哨兵编码。握手时代的调用不携带这些请求头。

注解无效的工具会从 `tools/list` 结果中排除并记录警告。服务器以 `-32020` 拒绝调用时，客户端刷新 `tools/list` 并重试一次。

### 变更订阅

```python
sub = await client.subscribe({"toolsListChanged": True})
async with sub:
    async for notification in sub:
        print(notification["method"])
```

`subscribe()` 在服务器确认过滤器后返回。可以迭代订阅获取通知，也可以把它当作异步上下文管理器。通过 `on_tools_changed` 注册的回调仍会触发。

### 资源

```python
resources = await client.list_resources()
templates = await client.list_resource_templates()
result = await client.read_resource("file:///project/README.md")
print(result.text)
```

`list_resources()` 与 `list_resource_templates()` 会跟随 `nextCursor`。`read_resource()` 返回 `ResourceContents`，每项包含 `text` 或 `blob`；任一项为二进制时 `result.text` 抛出异常。解析时 `blob` 会按 base64 校验。`resources/read` 可能返回 `input_required`，与 `tools/call` 一样传入 `input_handler=`。

### 提示

```python
prompts = await client.list_prompts()
prompt = await client.get_prompt("code_review", {"code": source})
for message in prompt.messages:
    print(message.role, message.content.type)
```

`prompts/get` 同样支持 MRTR。提示参数必须是字符串到字符串的映射。

### Completion

```python
result = await client.complete_prompt("code_review", "language", "py")
print(result.completion.values)

result = await client.complete_resource_template(
    "file:///{path}", "path", "src"
)
```

`complete()` 接受显式的 `ref` 与 `argument`；两个便捷方法负责构造标准引用。`context` 携带已解析的参数。

服务器未声明对应能力时，资源、提示与 completion 方法抛出 `MCPCapabilityError`。`resources/read` 与 `prompts/get` 使用与 `tools/call` 相同的 MRTR 重试语义，包括 `max_input_rounds`。

## API 参考

### 类型

| 类型 | 说明 |
|------|------|
| `MCPTool` | 工具名称、标题、描述、输入/输出 schema 与注解 |
| `ContentBlock` | 工具结果内容块（文本、图片、音频、资源、链接） |
| `CallToolResult` | 内容块、结构化内容、`resultType` 与 `isError` 标志 |
| `InitializeResult` | 协商版本、服务器能力与服务器信息 |
| `DiscoverResult` | 现代 `server/discover` 结果：支持版本、能力、服务器信息、TTL 与缓存范围 |
| `ListToolsResult` | 一页 `tools/list` 结果与 `next_cursor`、`ttlMs`、`cacheScope`、`resultType` |
| `Resource` | 资源 URI、名称、标题、MIME 类型、大小、图标、注解与元数据 |
| `ResourceTemplate` | RFC 6570 URI 模板、名称、MIME 类型、图标与注解 |
| `ResourceContents` | 一项文本或 Base64 `blob` 内容，提供 `is_text` / `is_blob` |
| `ListResourcesResult` | 一页 `resources/list` 结果与游标、缓存提示 |
| `ListResourceTemplatesResult` | 一页 `resources/templates/list` 结果与游标、缓存提示 |
| `ReadResourceResult` | `resources/read` 内容、缓存提示与 `text` 辅助属性 |
| `Prompt` | 提示名称、标题、描述与 `PromptArgument` 列表 |
| `PromptArgument` | 提示参数名称、描述与 `required` 标志 |
| `PromptMessage` | 提示消息角色与 `ContentBlock` |
| `ListPromptsResult` | 一页 `prompts/list` 结果与游标、缓存提示 |
| `GetPromptResult` | `prompts/get` 的描述与消息 |
| `Completion` | completion 值、`total` 与 `has_more` |
| `CompletionArgument` | 待补全参数的名称与当前值 |
| `CompletionContext` | completion 请求中已解析的参数 |
| `CompleteResult` | `completion/complete` 结果包装 |
| `InputRequiredResult` | MRTR 中间结果，含 `input_requests`、不透明 `request_state` 与结果元数据 |
| `SubscriptionAcknowledgment` | 服务器接受的订阅通知子集 |
| `CacheHint` | `ttlMs` 与 `cacheScope`，附带本地新鲜度时钟；`has_known_scope` 标记未知 scope |
| `Implementation` | 客户端或服务器名称、版本及元数据 |
| `ClientCapabilities` / `ServerCapabilities` | 能力对象 |

所有类型都提供 `from_dict()` 与 `to_dict()`。未知字段保存在 `extra` 字典中，因此较新的服务器数据经过客户端时不会丢失。

### 客户端

| 方法 | 说明 |
|------|------|
| `MCPClient.from_stdio(command, args, ...)` | 类方法：启动子进程并使用 stdio 传输 |
| `MCPClient.from_sse(url, ...)` | 类方法：仅使用旧版 HTTP+SSE 传输 |
| `initialize()` | 发现现代服务器或执行 `initialize` 握手；可重复调用 |
| `discover()` | 返回 `server/discover` 结果；服务器使用握手时抛出异常 |
| `list_tools()` | 跟随 `nextCursor` 获取全部工具 |
| `list_tools_page(cursor=None)` | 获取一页工具；`x-mcp-header` 注解无效的工具会被排除 |
| `call_tool(name, arguments, input_handler=..., max_input_rounds=...)` | 调用工具，并按需重试 MRTR `input_required` 结果 |
| `list_resources()` / `list_resources_page(cursor=None)` | 游标分页列出资源 |
| `list_resource_templates()` / `list_resource_templates_page(cursor=None)` | 游标分页列出资源模板 |
| `read_resource(uri, input_handler=..., max_input_rounds=...)` | 读取文本或二进制内容，并按需重试 MRTR 结果 |
| `list_prompts()` / `list_prompts_page(cursor=None)` | 游标分页列出提示 |
| `get_prompt(name, arguments, input_handler=..., max_input_rounds=...)` | 解析提示，并按需重试 MRTR 结果 |
| `complete(ref, argument, context=None)` | 请求提示或模板参数的补全建议 |
| `complete_prompt(name, argument, value, context=None)` | 提示参数补全便捷方法 |
| `complete_resource_template(uri_template, argument, value, context=None)` | 模板参数补全便捷方法 |
| `subscribe(notifications)` | 服务器确认过滤器后打开 `subscriptions/listen` 流 |
| `close()` | 关闭订阅并释放 HTTP 资源；仅对旧版会话发送 `DELETE` |

推荐使用 `async with MCPClient(...)` 管理生命周期。客户端还暴露 `is_modern`、`discover_result`、`server_capabilities`、`server_info`、`protocol_version`、`tools_changed`、`resources_changed` 与 `prompts_changed`。收到对应的 `list_changed` 通知时会置位这些标志；客户端不会自行重新获取列表，可通过 `on_tools_changed`、`on_resources_changed`、`on_prompts_changed` 注册回调。

### 错误

| 错误 | 含义 |
|------|------|
| `MCPJSONRPCError` | 服务器返回 JSON-RPC 错误对象 |
| `MCPHTTPError` | 服务器返回 HTTP 错误状态 |
| `MCPSessionExpired` | 携带会话 id 的旧版请求收到 HTTP 404 |
| `MCPTransportError` | 连接或流传输失败 |
| `MCPStreamError` | 现代请求级 SSE 流在响应到达前关闭 |
| `MCPTimeoutError` | 总请求超时 |
| `MCPProtocolError` | 对端发送了无效或不支持的 MCP 消息 |
| `MCPUnsupportedVersionError` | 服务器报告了客户端不支持的版本，并给出其支持的版本 |
| `MCPCapabilityError` | 请求需要服务器未声明支持的能力 |
| `MCPInputRequiredError` | 服务器需要 MRTR 输入且未提供处理函数；`.result` 保存解析后的中间结果 |
| `MCPSubscriptionError` | 订阅流格式错误、顺序错误或意外关闭 |
| `MCPResponseTooLargeError` | 响应体或 SSE 流超过大小上限 |

### 传输控制

`MCPClient` 将这些控制项传给 `httpclient`：

- `headers` -- 调用方请求头，例如 `Authorization`
- `timeout` -- 单次 MCP 操作的总时间
- `io_timeout` -- 每次 HTTP 读写的时间
- `max_response_size` -- JSON 响应体与 SSE 流的大小上限
- `max_pagination_rounds` -- 列表请求的最大页数
- `follow_redirects`、`max_redirects`、`verify`
- `resolve_to` -- 将 TCP 对端固定到已验证的 IP 地址
- `proxy`、`auth`

## 传输行为

- 每条客户端消息都是发往 MCP 端点的一个 `POST`，带 `Accept: application/json, text/event-stream`。
- 请求可以用一个 JSON 对象或一条请求级 SSE 流响应。最终响应结束该流。
- 现代请求在 `params._meta` 中携带协议版本、客户端身份与能力，并通过 `MCP-Protocol-Version` 与 `Mcp-Method` 请求头重复版本与方法。`tools/call`、`prompts/get` 与 `resources/read` 还会发送 `Mcp-Name`；非 ASCII 值使用规范定义的 Base64 哨兵编码。
- `tools/call` 仅在现代化传输上把带 `x-mcp-header` 注解的参数镜像到 `Mcp-Param-{Name}` 请求头。标量按 SDK 的规则渲染；`null`、数组与对象不产生请求头。非纯 ASCII 值使用同一个 Base64 哨兵编码。
- 工具的 `x-mcp-header` 注解无效时，该工具会从 `tools/list` 结果中排除，其他工具仍可使用。`tools/call` 收到 `-32020` 时会刷新一次 `tools/list` 并重试一次。
- `tools/call` 可能返回 `resultType: "input_required"`。客户端可通过 `input_handler` 重试，原样回传 `requestState` 并发送 `inputResponses`；每次重试使用新的 JSON-RPC id。`max_input_rounds` 限制首次请求之后的重试次数（默认 10）；`0` 表示首次收到中间结果就抛出。只带 `requestState` 的结果按 50 至 250 毫秒退避轮询，不调用处理函数。需要输入但没有处理函数时抛出 `MCPInputRequiredError`。
- `subscriptions/listen` 打开长连接 SSE 流。过滤器必须匹配服务器声明的 `tools`、`prompts` 与 `resources` 能力；URI 订阅还需要 `resources.subscribe`。客户端在返回前先消费 `notifications/subscriptions/acknowledged`，校验每条消息的订阅 id，并在最终响应到达时正常结束。所有终止路径都会关闭 HTTP 响应。关闭流即取消订阅。
- 任意结果 `_meta` 中的 `serverInfo` 会更新 `MCPClient.server_info`。逐请求或客户端级的 `logLevel` 会写入现代 `_meta`。可缓存结果通过 `cache_hint` 暴露 TTL，负值钳制为零。
- 现代请求没有会话 id。客户端不发送 `GET` 流、不发送 `DELETE`、不使用 `Last-Event-ID`；请求级流中断时会换用新的请求 id 重发一次，而不是恢复。
- `server/discover` 返回 `UnsupportedProtocolVersionError`（`-32022`）时，客户端会用最新的共同支持版本重试一次；没有共同版本则抛出异常。`MissingRequiredClientCapabilityError`（`-32021`）与 `HeaderMismatchError`（`-32020`）直接抛出，不触发旧版回退；`tools/call` 对 `-32020` 先刷新 schema 再重试一次。
- 空响应或无法识别的 `400` 表示服务器早于现代修订版。客户端回退到 `initialize` 握手，首先提议 `2025-11-25`。
- 握手路径中，`initialize` 返回的 `MCP-Session-Id` 会出现在后续每个请求中。携带会话 id 的请求收到 `404` 时，客户端会新建会话并重试一次。
- 如果 `initialize` 收到 `400`、`404` 或 `405`，且响应体不是可识别的现代 JSON-RPC 错误，传输层会发送 `GET`，等待 `endpoint` 事件，并切换到已弃用的 HTTP+SSE 传输。
- 握手路径的 SSE 读取器忽略预热事件，遵守 `retry`，在收到对应请求 id 的响应后停止。流提前关闭时，客户端通过 `GET` 带 `Last-Event-ID` 恢复一次。
- `close()` 仅对握手时代的会话发送 `DELETE`，并将 `405 Method Not Allowed` 视为成功。
- 现代修订版没有客户端到服务器的 HTTP 通知。超时会关闭请求流；`notifications/cancelled` 只在握手时代的传输上发送。
- stdio 传输向子进程 stdin 每行写入一个 JSON-RPC 对象，并从其 stdout 读取同样的分帧。stderr 仅承载日志，不作为协议解析。消息使用 UTF-8；单行超过 `max_message_size` 视为错误。
- `from_stdio()` 继承 `HOME`、`LOGNAME`、`PATH`、`SHELL`、`TERM` 与 `USER`（与官方 SDK 相同的集合），并合并 `env`；`cwd` 设置子进程工作目录。并发请求按 id 匹配，通知交给消息处理函数，未知 id 的响应被忽略。
- stdio 的 `close()` 关闭 stdin，等待 `termination_timeout`（2 秒），然后 `terminate()`，最后 `kill()`。每个请求的超时也覆盖阻塞的写入，因此停止读取 stdin 的服务器无法卡死客户端。写入超时表示该行仍在队列中，并未丢弃：子进程恢复读取后仍可能收到它，因此不要盲目重试非幂等的通知。POSIX 上子进程运行在独立会话中，客户端向整个进程组发信号；Windows 上调用 `taskkill /T`，让后代进程随服务器一起退出。未完成的请求以 `MCPTransportError` 失败；关闭后再请求同样抛出该错误。`subscriptions/listen` 仅支持 HTTP，在 stdio 上抛出 `MCPProtocolError`。
- `from_sse()` 与 `transport="sse"` 跳过 Streamable HTTP，直接打开旧版 SSE `GET` 流。旧版流中断时携带 `Last-Event-ID` 重连，最多 `sse_reconnect_attempts` 次（默认 3）；服务器给出 `retry:` 时按其间隔，否则使用 `sse_reconnect_delay`。每次成功重连后预算重置；格式错误的事件会被跳过而不是触发重连；等待响应的时长受 `io_timeout` 限制。旧版 SSE 没有会话 id，因此 `close()` 不发送 `DELETE`。
- 服务器发起的请求由传输层直接应答：`ping` 返回空对象结果，其他方法返回 `-32601 method not found`。通知仍交给消息处理函数。

## 安全

- `Authorization`、`Cookie`、API key 等请求头中的凭据不会出现在 `repr`、日志或异常消息中。URL userinfo 会从显示中移除并转换为 basic auth。
- HTTP 错误中回显的响应体会清除已知凭据值。
- 旧版 `endpoint` 事件指向不同 origin 时会被拒绝，避免把凭据发送到其他主机。
- `x-mcp-header` 名称必须是合法 HTTP 字段名 token。参数会做类型检查，并在包含非 ASCII、控制字符、首尾空白或哨兵模式时进行 Base64 编码，因此工具参数无法注入请求头或换行。
- 地址策略需要检查下一跳时使用 `follow_redirects=False`；使用 `resolve_to` 固定已验证地址。
- 响应体、SSE 流、分页次数与 MRTR 往返次数都有上限。

## 当前范围

本版本仅包含客户端。它覆盖现代无状态协议（`2026-07-28`）、握手时代服务器兼容、Streamable HTTP、stdio 与旧版 HTTP+SSE 三种传输、工具、MRTR、`x-mcp-header`、`subscriptions/listen`、资源、资源模板、提示与 completion。

服务器实现、OAuth 流程以及 MRTR 之外由服务器发起的请求尚未包含。首个使用方是网关：它把 MCP 服务器的工具展开为普通函数工具。
