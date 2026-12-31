# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Bug Fixes

- **mcp** (v0.5.1): reap cancelled Streamable HTTP reply tasks before closing the legacy session or HTTP client, preventing reply POSTs from outliving the transport during shutdown. ([#390](https://github.com/Oaklight/zerodep/pull/390))

## [2026.12.25] - 2026-12-25

### Features

- **httpclient** (v0.9.0), **mcp** (v0.5.0): add asynchronous Unix domain socket connections through `uds=`. Cross-origin redirects drop the socket, `uds` and `proxy` are mutually exclusive, and UDS connections do not share TCP pool entries. ([#389](https://github.com/Oaklight/zerodep/pull/389))

## [2026.12.24.1] - 2026-12-24

### Bug Fixes

- **mcp** (v0.4.5): answer server-initiated requests over modern Streamable HTTP. `ping` gets an empty result and any other request gets `-32601`; notifications still reach the existing handler. ([#388](https://github.com/Oaklight/zerodep/pull/388), [#338](https://github.com/Oaklight/zerodep/issues/338))
- **mcp** (v0.4.5), **sse** (v0.4.3), **mcp_server** (v0.1.1): stop mutating the global `sys.path` on import. Sibling modules load by package-relative import, an already-imported module, or by path, so `--bundle` builds and vendored packages no longer leak paths. ([#388](https://github.com/Oaklight/zerodep/pull/388))

## [2026.12.24] - 2026-12-24

### New Modules

- **mcp_server** (v0.1.0): new module. A stdlib-only Model Context Protocol server with a transport-neutral dispatcher for the 2026-07-28 discovery protocol, the 2025-11-25 through 2024-11-05 initialize handshake, tools, ping and subscriptions, plus newline-delimited stdio, Streamable HTTP and legacy HTTP+SSE adapters built on the sibling `httpserver` module. ([#385](https://github.com/Oaklight/zerodep/pull/385))

### Features

- **httpserver** (v0.10.2): add native mounts and async serving, harden the native composition lifecycle, and support cancellation and stream cleanup on Python 3.10. ([#384](https://github.com/Oaklight/zerodep/pull/384))
- **jsonrpc** (v0.5.1): add strict parsing and async dispatch, and harden dispatch and sync stream cleanup. ([#383](https://github.com/Oaklight/zerodep/pull/383))

### Bug Fixes

- **httpserver** (v0.10.2): contain static files by path components, bound disconnect cleanup, and drain the declared body remainder so a short request body cannot desynchronize the connection. ([#382](https://github.com/Oaklight/zerodep/pull/382), [#384](https://github.com/Oaklight/zerodep/pull/384), [#386](https://github.com/Oaklight/zerodep/pull/386))

## [2026.12.23] - 2026-12-23

### Bug Fixes

- **benchmark**: stop cross-operation fallback pairs in the website report, so a missing method no longer pairs with an unrelated operation. ([#380](https://github.com/Oaklight/zerodep/pull/380))

## [2026.12.18] - 2026-12-18

### Features

- **cli**: `zerodep add --trim` and `zerodep update --trim` slice named operations out of copied modules. ([#373](https://github.com/Oaklight/zerodep/pull/373))

### Bug Fixes

- **yaml** (v0.4.6): repair block-scalar parsing (root, own-line and aligned-indicator scalars; folded/keep/chomping, blank and indented lines; sequence-item and nested scalar decoding; malformed header rejection) and multiline dump indentation/whitespace, while retaining later mappings after unsupported anchors.
- **markdown** (v0.4.5): repair ATX heading parsing (up to three spaces of indentation, paragraph interruption, closing hash runs and escapes, empty headings, and paragraph continuation indentation).
- **frontmatter** (v0.3.6): align fenced YAML body whitespace and serialization blank line with python-frontmatter, accept permissive closing fences, and keep JSON/TOML support documented as zerodep extensions.
- **aes** (v0.5.2): reject empty, misaligned or malformed padded ciphertext with a controlled `ValueError` on both pure-Python and OpenSSL paths instead of `IndexError` or `RuntimeError`.
- **protobuf** (v0.4.6): reject truncated nested, packed, map and unknown wire fields, misaligned packed fixed types, zero field numbers and overlong varints with bounds checks.
- **jsonschema** (v0.4.7): preserve and enforce boolean `$ref` targets, `prefixItems`, `contains`, boolean `allOf`/`anyOf`, keep boolean constraints through flatten/simplify, and make `simplify_unions` and `flatten_schema` preserve sibling `anyOf` and `oneOf` constraints instead of dropping one union when both are present.
- **httpclient** (v0.8.3): fix async bodyless streaming/keep-alive, truncation and Content-Length validation, strict chunked/trailer framing and connection reuse, redirect/Digest bodyless handling, and `timeout=None` streaming; synchronous chunked decoding now applies the async strict framing contract (hex-only chunk sizes, CRLF chunk terminators, trailers, final blank line) and raises a controlled `HttpConnectionError` instead of accepting malformed framing or leaking `ValueError`/`IndexError`.

### Infrastructure

- **repo**: move the agent skill to the repository root, add scripts for running tests and benchmarks on a remote test host, ignore paper and correctness-audit scratch artifacts, archive experiment-only scripts to the `experiments/archive` branch, and add the remaining semantic audit checkpoint for 54 pairs. ([#372](https://github.com/Oaklight/zerodep/pull/372), [#374](https://github.com/Oaklight/zerodep/pull/374), [#375](https://github.com/Oaklight/zerodep/pull/375), [#376](https://github.com/Oaklight/zerodep/pull/376), [#377](https://github.com/Oaklight/zerodep/pull/377))

## [2026.12.15] - 2026-12-15

### Features

- **cli**: `zerodep genie <args>` now runs the zerodep-genie pipeline. The command is resolved from `ZERODEP_GENIE_PATH`, the newest installed `zerodep.commands` entry point, or a sibling checkout; arguments and exit codes pass through, and `zerodep --help` reads no plugin metadata. ([#368](https://github.com/Oaklight/zerodep/pull/368))

### Infrastructure

- **benchmark**: benchmark infrastructure reworked so historical comparisons survive renames and the report is safer to consume. Adds an alias table (`_scripts/benchmark_aliases.yaml`), a `pairing_id` fallback for old methods, ref-version capture, and a dedicated data.js migrator (`_scripts/migrate_bench_data.py`) that prunes old entries and rewrites module paths on every benchmark CI run. The report gains a live filter bar, hardened tables (caption, `scope="col"`), iframe titles, docs for `ptyx`, `semantic_search` and `mcp` stdio comparisons, and a Benchmarks overview index. ([#369](https://github.com/Oaklight/zerodep/pull/369))

## [2026.12.13] - 2026-12-13

### Features

- **cli**: fetch module files from jsDelivr, with raw.githubusercontent as fallback. ([#365](https://github.com/Oaklight/zerodep/pull/365))

### Bug Fixes

- **soup** (v0.9.1): track soupsieve 4 folding the legacy attribute set.

### Infrastructure

- **ci**: run a reduced matrix for CI/tooling and docs changes while keeping the full 3.10–3.13 matrix for module or packaging changes; route benchmark and PyPI off preflight outputs and make the preflight failure path run the full matrix. ([#364](https://github.com/Oaklight/zerodep/pull/364), [#367](https://github.com/Oaklight/zerodep/pull/367))
- **deps**: pin a fixed soupsieve on Python 3.11+ for `bench-soup`. ([#366](https://github.com/Oaklight/zerodep/pull/366))

## [2026.12.11] - 2026-12-11

### Infrastructure

- **ci**: choose the PR Python matrix in a preflight job. ([#363](https://github.com/Oaklight/zerodep/pull/363))

## [2026.12.10] - 2026-12-10

### Infrastructure

- **ci**: cut the cost of every run. Pull requests run only the changed module directories and their transitive dependents, install only the matching `bench-*` extras, and fall back to the full suite on any shared-file change; pytest runs under `pytest-xdist` with `--dist loadfile` plus a serial pass for files that cannot be parallelized; pip is cached, superseded PR runs are cancelled, every job has a timeout, lint installs only `ty` (293 s → 21 s per run), and the nightly release decides whether to run before starting the quality gate. Measured on a full PR run: 24.3 → 10.2 job-min; the 3.12 test leg fell from 297 s to 109 s. ([#357](https://github.com/Oaklight/zerodep/issues/357), [#358](https://github.com/Oaklight/zerodep/pull/358), [#359](https://github.com/Oaklight/zerodep/pull/359), [#360](https://github.com/Oaklight/zerodep/pull/360), [#361](https://github.com/Oaklight/zerodep/pull/361))

## [2026.12.8] - 2026-12-08

### Features

- **cdp** (v0.3.1): `CDPClient` and `AsyncCDPClient` accept an optional `headers` mapping for the WebSocket upgrade, so endpoints that authenticate with `Authorization: Bearer` no longer need a token in the URL. Headers are sent only during the handshake; `/json/version` discovery stays header-free. Invalid names or values (CR, LF, NUL), names that are not HTTP tokens, and reserved handshake headers (`Host`, `Upgrade`, `Connection`, `Sec-WebSocket-*`) raise `ValueError`.

### Bug Fixes

- **websocket** (v0.1.1): `AsyncWebSocketClient` now treats a bare TCP close as a normal close in both `close()` and `recv()`. A server that drops the connection without echoing the close frame no longer surfaces `asyncio.IncompleteReadError`; `recv()` raises `WebSocketConnectionError` like the sync client, and `close()` returns cleanly.

### Infrastructure

- **ci**: a scheduled release whose day already has a tag now skips instead of failing. GitHub delivers scheduled events hours late (and can drop them), so the 09:17 UTC run often executes after a manual release cut that day's tag; the no-change guard did not cover the case because a commit had landed since the tag, so run 46292373344 (2026-11-29) died on the tag collision. A schedule run is best-effort, so an existing tag is now a no-op; manual dispatch without an explicit version still errors and an explicit version still re-publishes.

## [2026.12.3] - 2026-12-03

### Features

- **httpserver** (v0.9.0), **httpclient** (v0.8.0): opt-in streaming request bodies, so a large upload no longer has to be buffered whole on either side. `@app.route(..., stream_body=True)` (and the `get`/`post`/`put`/`delete`/`patch` shorthands) skips the framework's eager body read; the handler drains `request.body_stream()` itself instead of reading `request.body`. A handler that returns without draining it gets a best-effort drain up to the existing rejection budget, then the connection closes, mirroring the rule an outbound `StreamingResponse` already follows. A chunked body that exceeds `max_body_size` mid-stream still raises the same `HTTPException(413)` through the normal handler/hook path. `httpclient`'s `data=` now also accepts a file-like object or a sync/async iterable of `bytes`: a known length is sent as `Content-Length`, otherwise as `Transfer-Encoding: chunked`. A redirect or a stale-connection retry replays a seekable source by rewinding it; a one-shot, non-seekable source now raises `HttpBodyNotReplayableError` instead of silently resending an empty body. Benchmarked at 128 MiB: streaming keeps peak RSS flat on both sides instead of growing with the body size.

### Bug Fixes

- **mcp** (v0.4.3): `MCPClient` now refuses a `ClientCapabilities` that advertises `roots`, `sampling` or `elicitation`. The transport already answered every server-initiated request except `ping` with `-32601`, so a caller could declare a capability the client cannot serve; unknown extra capabilities are still sent through. A server that ends a `subscriptions/listen` stream with `notifications/cancelled` now closes the subscription cleanly and exposes `cancelled` / `cancel_reason`, instead of raising `MCPSubscriptionError` for a missing `io.modelcontextprotocol/subscriptionId`.
- **mcp** (v0.4.4): the 0.4.3 capability guard checked `ClientCapabilities`'s named attributes, but `to_dict()` lays `extra` down before them, so `extra={"sampling": {}}` reached the wire with `.sampling is None` -- it now checks `to_dict()`'s actual keys, and the guarded set gained `tasks` (nothing serves it either). A `subscriptions/listen` notification with no subscription id at all (e.g. a server logging notification sharing the transport) no longer tears the stream down -- only a notification claiming a different subscription's id still does. Cancellation id matching now compares `requestId` by value across the int/string JSON-RPC forms, instead of failing a server's string echo of a client-tracked int id. `notifications/cancelled` for a plain in-flight request (not a subscription) now fails that request with `MCPRequestCancelled` instead of leaving the caller waiting out its own timeout, on both the stdio and legacy HTTP+SSE transports.
- **jwt** (v0.2.1): the native `libcrypto` search only checked `<base>\DLLs` on Windows, a python.org build's layout. A conda-forge install (Miniforge/Miniconda) keeps OpenSSL in `<base>\Library\bin` instead, so those installs silently fell back to the pure-Python backend. `<base>\Library\bin` candidates are added alongside `DLLs`, still absolute paths only; verified on a real Windows VM against both a conda-forge and a python.org Python, not just the monkeypatched unit test. ([#318](https://github.com/Oaklight/zerodep/issues/318))
- **httpserver** (v0.9.1): a `stream_body=True` route no longer retains the body it has already handed to the handler. `_iter_exact_body` appended every chunk to a list only to report `IncompleteReadError.partial`, so a streamed upload's peak memory still grew with its size — an 8 MiB upload kept the whole body live on top of whatever the handler did with it, defeating the reason the route streams. The streaming path now keeps no partial (its `partial` is empty; `state.bytes_received` still counts what arrived), while the buffered reader keeps today's exact behaviour. Measured with a draining route: for an 8 MiB body, peak stays flat instead of following the upload, over both `Content-Length` and chunked framing; the chunked iterator was audited too and never retained chunks.

### Infrastructure

- **docs**: the Read the Docs builds failed to collect `aiosqlite`, `profiler` and `s3` because the mkdocstrings `paths` list in `mkdocs.yml` was maintained by hand. `generate_module_index.py --mkdocs` now rewrites that block from `manifest.json`, and the make targets plus `zerodep release-check` use it, so adding a module no longer breaks the docs build.

## [2026.11.29] - 2026-11-29

### New Modules

- **mcp** (v0.4.0): a client-side Model Context Protocol implementation built on `jsonrpc`, `httpclient` and `sse`. It speaks the modern stateless `2026-07-28` revision by default: `server/discover`, per-request `_meta` carrying the protocol version, client identity and capabilities, `MCP-Protocol-Version`, `Mcp-Method` and `Mcp-Name` headers, `resultType`/`ttlMs`/`cacheScope` result fields, `-32022` version negotiation, and request-scoped SSE streams that are re-issued once with a new request id instead of resumed. Modern requests have no session, no `initialize`, no `GET` stream, no `DELETE` and no `Last-Event-ID`. Servers on `2025-11-25` and earlier fall back to the `initialize` handshake; a `400`, `404` or `405` without a recognized modern JSON-RPC error falls back to the deprecated HTTP+SSE transport. Tolerant protocol types (`MCPTool`, `CallToolResult`, `InitializeResult`, `DiscoverResult`, capabilities, content blocks) keep unknown fields. `tools/list` follows cursor pagination and `tools/call` returns the result unchanged. Errors stay distinct for JSON-RPC, HTTP, transport and tool-level failures. Credentials are redacted from `repr`, logs and exception text, legacy endpoints cannot redirect credentials to another origin, response bodies and SSE streams are bounded, and a timeout sends `notifications/cancelled` only on handshake-era transports. Covered by an in-process fake server, a legacy-transport case, credential-redaction tests, modern conformance tests, and comparisons against the official `mcp` SDK (`bench-mcp`). Release 0.2 adds multi round-trip requests: `tools/call` retries `resultType: "input_required"` through an `input_handler`, echoes `requestState` exactly and sends `inputResponses` with a new JSON-RPC id; `max_input_rounds` bounds retries after the first request, and a `requestState`-only result is polled with bounded backoff. Without a handler for input requests it raises `MCPInputRequiredError` carrying the typed interim result. Tools can annotate input properties with `x-mcp-header`, mirrored into `Mcp-Param-{Name}` headers with SDK-compatible scalar rendering and Base64 for non-ASCII values; invalid annotations are excluded from `tools/list`, and a `-32020` reply triggers one schema refresh and retry. `subscriptions/listen` streams are exposed as an async `Subscription` after the server acknowledgment, validate the subscription id on every message, dispatch `list_changed` flags and callbacks, require the advertised capability, and release the HTTP response on every terminal path. Every result's `_meta.serverInfo` updates `MCPClient.server_info`, requests accept a `logLevel`, and cacheable results expose `CacheHint`. Covered by 23 additional conformance tests. Release 0.3 adds resources, resource templates, prompts and completion: `resources/list` and `resources/templates/list` follow cursor pagination, `resources/read` returns text or base64 blob contents with `ttlMs`/`cacheScope` hints, `prompts/list` paginates and `prompts/get` returns messages with embedded resources, and `completion/complete` supports prompt and resource-template references with resolved-argument context. `resources/read` and `prompts/get` reuse the MRTR retry path. Capability checks reject calls when the server did not advertise resources, prompts or completions. Typed models keep unknown fields, and completion values above the spec's 100-item limit are rejected. Blobs are validated as base64 when parsed, completion references carry only the members the spec defines, and `CacheHint.has_known_scope` distinguishes an absent or unrecognized `cacheScope` from `public`/`private`. Covered by 29 further conformance tests. Release 0.4 adds the stdio transport: `MCPClient.from_stdio()` and `StdioTransport` spawn a server and exchange one JSON-RPC object per line over its stdin/stdout, inherit the SDK's default environment set, bound each stdout line, correlate concurrent requests by id, and close with stdin EOF, `terminate()`, then `kill()`. Request and notification timeouts also bound a blocked write, and `close()` stays bounded and reaches the kill path when the child stops reading stdin. Release 0.4 also adds `MCPClient.from_sse()` and `transport="sse"`: the legacy HTTP+SSE client is available without a Streamable HTTP probe, and a broken stream is reopened with `Last-Event-ID` up to `sse_reconnect_attempts` times while honoring `retry:`. Covered by 27 stdio/SSE conformance tests and a stdio benchmark against the official SDK.

### Features

- **cli**: `zerodep add <module> --bundle` writes one self-contained importable file per requested module, embedding its dependency closure under private synthetic module names. The lock records every embedded component, so `status`, `outdated`, and `update --check` detect a changed dependency, and `zerodep update <module>` rebuilds the bundle. Bundles are self-contained: two bundles that share a dependency each keep a private copy.

### Bug Fixes

- **mcp** (v0.4.2): the stdio transport now starts, and stops, Windows servers. `CreateProcess` ignores `PATHEXT`, so a bare `npx` or `uvx` raised `FileNotFoundError`; the command is now resolved through `.cmd`, `.bat`, `.exe` and `.ps1`, an exact match still winning. The child gets `CREATE_NO_WINDOW` so no console window flashes. Shutdown now assigns the child to a kill-on-close Job Object built with `ctypes`, because `taskkill /T` can only walk a live parent and a grandchild survived `close()` once its parent had exited; `taskkill` stays as the fallback when the job cannot be created. A `SelectorEventLoop`, where `create_subprocess_exec` is unavailable, raises `MCPTransportError` with the Proactor hint instead of a bare `NotImplementedError`. The stdio conformance fake server no longer calls `select()` on a Windows pipe, and its grandchild probe uses `sys.executable` instead of `sleep`, so the suite runs on Windows. Validated on Windows 11 22H2 (Python 3.12): 42 passed and 1 skipped for the stdio/SSE suite, 137 passed and 25 skipped for the other conformance suites.

### Infrastructure

- **mcp**: the `test-mcp` target and the module test suite include the 0.2 and 0.3 conformance tests, so `make test-mcp` exercises MRTR, `x-mcp-header`, subscriptions, server info, log levels, cache hints, resources, prompts and completion in one run.

- **ci**: the Release workflow also runs on a daily schedule (09:17 UTC, ~03:17 US Central in winter). A scheduled run releases only what landed since the last tag: with no new commits it exits before the release checks, and a tag that already exists for the day ends the run instead of failing. Manual dispatch keeps its behavior, including the explicit re-publish path.

## [2026.11.28] - 2026-11-28

### Features

- **jsonx** (v2.1.0): `repair()` recovers a value from JSON damaged in transit — truncation at any point, missing commas or colons, stray or missing brackets, spliced tokens — and returns a report of what it fixed. It parses straight into Python objects in one pass, with strings and numbers going through the same C helpers the stdlib decoder uses, so a damaged 200 KB body costs about 6 ms and a clean document still costs the same as `json.loads`. The new `loads(..., repair=True)` falls back to it instead of raising; custom decoders and hooks are rejected in that mode because repaired values bypass them. Bytes that were replaced inside a string cannot be detected, so the result is best-effort, never a validation path. The test suite adds a bounded exhaustive check over short inputs, an agreement property against `json.loads` on generated documents, an every-truncation-point check on a sample document, splice fuzzing and two sanitized bodies taken from real `body_parse` error dumps.
- **skills**: `SkillRegistry.discover()` now accepts a skill directory or a `SKILL.md` file in addition to a root whose children are skill directories, so a caller that already has one skill does not need to scan its parent. Immediate child directories are sorted, making discovery order deterministic. When the module is vendored inside a package, `frontmatter` and `sparse_search` are imported through that package before the flat-layout fallback, which prevents an unrelated top-level module with the same name from winning. `frontmatter` uses the same package-relative yaml import and asserts the lazy handlers are loaded. A collection root that has its own `SKILL.md` now yields its skill children instead of hiding them, and package-relative imports no longer fall back to unrelated top-level modules. `skills` goes to 0.5.1 and `frontmatter` to 0.3.1. ([#324](https://github.com/Oaklight/zerodep/pull/324))

### Bug Fixes

- **sse** (v0.4.2): a `retry:` field is now accepted only when its value is ASCII digits, as WHATWG requires. `str.isdigit()` also accepts superscripts and other scripts' digits; a superscript such as `retry: ²` made `int()` raise `ValueError` out of the parser, and Arabic-Indic or fullwidth digits were silently accepted. Both are now ignored like any other invalid retry value.
- **cli**: `status` and `update` now report `newer-than-upstream` when the installed module version is greater than the resolved upstream version. Any upstream content difference used to be `outdated`, so `update --all` replaced a module vendored from a post-release commit with the older latest release. The new state is skipped without `--force`, which remains the explicit downgrade path, and `status`/`update` print the installed version, upstream version, and resolved ref so the discrepancy is visible even when other modules are updated. Content hashes are still compared independently of version strings, so a same-version content change remains `outdated` and `status` explains that the version matches while the content differs. A version that cannot be parsed is reported as `version-uncomparable` and skipped the same way, instead of silently disabling the downgrade guard. A recorded file that is missing is now reported as `missing` and reinstalled even when its lock version is newer. `outdated --exit-code` treats both protected states as informational and fails only for states that `update` would act on.

## [2026.11.20] - 2026-11-20

### Features

- **yaml**: the PyYAML names `safe_load`, `safe_load_all`, `safe_dump` and `safe_dump_all` are added (and to `__all__`), so code written against PyYAML keeps working when this module is the one `import yaml` resolves to — for example a flat `yaml.py` next to modules that put their own directory on `sys.path`, as `sse` and `acp` do. `safe_load` and `safe_load_all` accept a `str`, UTF-8 `bytes` (a leading BOM is dropped; UTF-16 is not sniffed) or a file-like object; `safe_dump` and `safe_dump_all` are the existing `dump` and `dump_all`. This is not a PyYAML replacement: anchors, aliases, tags and merge keys come back as literal text, a multi-document stream yields its first document, and malformed input (an unclosed bracket or quote, a misindented key, a tab) parses to a partial value instead of raising, where PyYAML raises. `yaml` goes to 0.4.0. ([#323](https://github.com/Oaklight/zerodep/pull/323))

### Bug Fixes

- **ptyx**: the ConPTY reader no longer loses output when the child outruns the consumer. Chunks were fed to the bounded 32-slot queue with `put_nowait` from the event loop, so a full queue raised `QueueFull` inside the callback and that chunk was dropped; the reader now blocks on `put` through `run_coroutine_threadsafe`, reusing one future across its 0.5 s waits so a timeout cannot enqueue the same chunk twice and shutdown still stops it. A `PeekNamedPipe`/`ReadFile` failure while the child is still running is recorded and wakes the blocked `read()`, which raises the new `PtyReadError` (added to `__all__`) instead of returning `b""` as if the child had exited; a failure after the child exits or during teardown is still the normal end of stream, and a zero-byte read before exit is retried rather than ending the stream. POSIX terminal-query answering now replies only to `CSI 6n` (cursor position) with `ESC[1;1R`: DA1/DA2 (`CSI c`, `CSI > c`) previously received a fixed `ESC[?62;c`, which claims capabilities the pseudo-terminal does not have, and a query split across two reads is still answered once. `ptyx` goes to 0.2.0. ([#311](https://github.com/Oaklight/zerodep/issues/311))
- **httpserver**: `_STATUS_REASONS` now includes `421: "Misdirected Request"`, so a handler returning 421 sends a reason phrase instead of an empty one. `after_request` hooks now run for every response produced once the request line has been parsed, not only for routed handler output: static files, `before_request` short-circuits, 404/405, and read rejections whose request line was parsed all pass through the hooks, so headers a hook adds (security headers, correlation ids) appear on those responses too. A rejection is rendered with a `Request` carrying the parsed method, path, query string and headers and an empty body; a request whose request line never parsed has no `Request` and skips the hooks. A hook may replace the rejection response, and `X-Request-Id` is re-applied to the replacement; a hook that raises while handling a rejection produces a `500`, like a hook failure on any other response. `httpserver` goes to 0.8.0. ([#308](https://github.com/Oaklight/zerodep/issues/308))
- **httpclient**: the async transport built `Host: {host}` and dropped the port, while the sync path (through `http.client`) sends `host:port` for a non-default port, as RFC 7230 section 5.4 requires. The async request now includes the port unless it is the scheme default — 80 for `http`, 443 for `https` — brackets IPv6 literals as `http.client` does, and still never overrides a caller-supplied `Host`. The proxy `CONNECT` request line and header are bracketed too. On a direct connection async and sync therefore present the same `Host` to virtual-host routing and header validation; through a forward proxy the sync path keeps the URL netloc verbatim, so an explicit default port can still differ. `httpclient` goes to 0.7.4. ([#310](https://github.com/Oaklight/zerodep/issues/310))

### Developer Experience

- **cli**: `zerodep add` now warns on stderr when a flat copy may shadow an importable top-level module. Before writing anything it runs `importlib.util.find_spec()` on the stem of every file that lands directly in the target directory, dependencies included; when that resolves to a different module or package it names the existing origin and the remedies — `zerodep add <module> --nested -d <target>`, rename the copied file and import it under that name, or, when some of those files are already tracked flat (where the lock keeps the layout), remove the tracked flat files the warning names together with any requested module that is itself tracked flat, then re-add the requested modules with `--nested`; a module already nested is not removed, and an installed module outside the requested set that shared a removed dependency may need to be re-added. A namespace package found only inside the CLI's own checkout is ignored, so `python zerodep.py add …` and an editable install do not warn about the source tree. `zerodep update` runs the same check before it rewrites tracked files. The warning is advisory: it never blocks the copy, and it is printed with `-y` and `--dry-run` too, so a non-interactive install shows it. There is no warning when the stem is not importable or when the spec resolves to the file being written, and a `--nested` layout writes into subdirectories, so it does not warn. This is the CLI-side counterpart of the `jwt` docstring warning: `zerodep add jwt` writes `./jwt.py`, and once that directory is on `sys.path`, `import jwt.exceptions` fails against the real PyJWT. ([#314](https://github.com/Oaklight/zerodep/issues/314))

## [2026.11.11] - 2026-11-11

### Features

- **jwt**: optional native backend. RSA/PS modular exponentiation and ECDSA verification call the system `libcrypto` through `ctypes` when the library loads and exports the needed symbols, the same strategy `aes` uses; otherwise the pure-Python path runs unchanged and produces identical verdicts. The module still installs no Python package, and only public key material crosses the ctypes boundary — HMAC secrets never do. `BACKEND` reports `"openssl"` or `"python"` and is resolved on first access, so an HMAC-only process pays no library-load cost; `ZERODEP_JWT_BACKEND=python` forces the fallback. Measured on the benchmark workload: RS256 164 -> 58 us, PS256 187 -> 77 us, ES256 1,717 -> 102 us; HMAC is unchanged. `jwt` goes to 0.2.0. ([#316](https://github.com/Oaklight/zerodep/issues/316))
- **jwt**: new module for JWS verification and HMAC signing, stdlib only. `decode()` verifies compact JWS tokens with RS256/384/512 (RSASSA-PKCS1-v1_5), PS256/384/512 (RSASSA-PSS) and ES256/ES384 (ECDSA), and checks `exp`, `nbf`, `iat`, `iss`, `aud` (each switchable), `leeway` (seconds or `timedelta`) and a `require` list. The algorithm allowlist is a required keyword, `"none"` is never accepted, and the key type must match the algorithm, so an RS256 token cannot be verified against an HMAC secret or the reverse; RSA moduli under 2048 bits and off-curve EC points are refused. Keys come from JWKs through `key_from_jwk()` (RSA `n`/`e`, EC P-256/P-384 `x`/`y`/`crv`, `oct`), `get_unverified_header()` reads `kid` before verification, `encode()` signs with HS256/384/512 via `hmac.compare_digest`, and the public `ecdsa_p256_verify(pub, msg, sig, *, der=False)` takes raw `r||s` for JWS or DER for WebAuthn. Asymmetric signing stays out of scope: verification uses public data, signing would do private-key big-integer arithmetic in Python and leak the key through timing. Every error derives from `JWTError`. Correctness is checked against `PyJWT[crypto]` (new `bench-jwt` extra) in both directions, and ES256 verification uses Shamir's trick to halve the point doublings. Key material is validated at the boundary: `key_from_jwk()` is the layer that enforces the 2048-bit RSA floor, so a rejected key never reaches `decode()`, which repeats the check for a hand-built `JWKKey`; every malformed JWK, including invalid base64url and non-string members, raises `InvalidKeyError`; and a PEM or OpenSSH public key is refused as an HMAC secret on the raw bytes path as well as the JWK path. A JWS with a non-empty `crit` is refused with the new `UnsupportedCriticalHeaderError` (RFC 7515 section 4.1.11) because the module implements no extensions. A non-finite or out-of-range `exp`, `nbf` or `iat` raises `DecodeError` instead of leaving a token that never expires, and a non-finite `leeway` raises `ValueError` for the same reason, a header or payload nested deeper than the new `MAX_JSON_DEPTH` (100) is rejected with `DecodeError` and any `RecursionError` from the JSON parser is converted to `DecodeError`, and `ecdsa_p256_verify(..., der=True)` returns `False` for a DER integer wider than the P-256 field instead of raising `OverflowError`. The module docstring warns that a flat copy of `jwt.py` shadows PyJWT and breaks `import jwt.exceptions`. ([#312](https://github.com/Oaklight/zerodep/issues/312))
- **httpclient**: `resolve_to` on the request methods, `Client`/`AsyncClient` and the module-level helpers lets a caller that has already resolved and validated a name connect to one of those addresses — tried in order — while the URL host still supplies the `Host` header, TLS SNI and certificate verification, closing the DNS-rebinding window between validation and connect. The caller owns the policy; `httpclient` does not re-check the addresses, but each entry must be an IP literal — a hostname raises `ValueError` instead of being resolved, which would silently downgrade the pin to a normal lookup. It cannot be combined with `proxy` (the proxy resolves the name), which raises `ValueError` at construction and per request, including for an empty list. A redirect that changes scheme, host or port drops the pin for the rest of the chain, the pool is keyed by the pin so a pinned connection is never reused for an unpinned request, and pinned addresses are redacted from transport errors. `httpclient` goes to 0.7.3. ([#305](https://github.com/Oaklight/zerodep/issues/305))
- **httpclient**: `Client`, `AsyncClient` and the request path accept a keyword-only `follow_redirects` (default `True`). With `False`, the first 3xx is returned unchanged — status, headers including `Location`, and body as received — and no connection to the target is opened, so a caller that validates URLs before fetching can validate the next hop and issue its own request. It differs from `max_redirects=0`, which raises `TooManyRedirects` and exposes neither the response nor its `Location`. The switch also covers a redirect reached after a Digest-auth retry; a `stream=True` 3xx is returned unread, and the caller must drain or close it before the connection returns to the pool. The default keeps the previous behaviour, including redirect loops and `max_redirects`. `httpclient` goes to 0.7.2. ([#306](https://github.com/Oaklight/zerodep/issues/306))
- **jsonschema**: `iter_errors()` and `schema_validate()` accept a keyword-only `pattern_matcher` hook, called as `pattern_matcher(pattern, text)` for every `pattern` and `patternProperties` check. The default `None` keeps `re.search` semantics with no behaviour change; passing a bounded matcher — for example `regex.search(pattern, text, timeout=...)` — lets a caller validate untrusted schemas without a schema-supplied pattern hanging the process, because Python's `re` has no timeout. The hook is threaded through nested schemas and composition keywords, `patternProperties` calls it once per pattern to validate the pattern even when the object is empty, then once per (pattern, key), and an exception raised by the matcher propagates unchanged instead of being reported as a validation error. The module stays dependency-free: the caller supplies the hook, and `jsonschema` goes to 0.4.4. ([#294](https://github.com/Oaklight/zerodep/issues/294))
- **httpclient**: `Client`/`AsyncClient` accept `max_response_size` (also per request, like `timeout`) and raise the new `ResponseTooLargeError` above it. A declared `Content-Length` over the cap is refused before any body byte is read; chunked and EOF-delimited bodies are counted as they arrive and a chunk that would cross the cap is not read; redirect and digest-auth drains obey the same cap. Decompression is charged against it too, so a small compressed body that expands past the cap is refused, a truncated stream raises `DecompressionError` instead of returning a prefix, and bodyless responses (HEAD/204/304) are not decompressed. `None` keeps the unbounded behaviour, and `stream=True` responses are not buffered or limited. `httpclient` goes to 0.7.0. ([#293](https://github.com/Oaklight/zerodep/issues/293))

### Bug Fixes

- **httpclient**: `zlib.decompressobj` stops at the first gzip member and leaves the rest of the stream in `unused_data`, so a body assembled from several compressed parts decoded to only its first part. The buffered path now drains `unused_data` through a fresh decompressor until the stream is exhausted, and the streaming iterator does the same when a member boundary falls inside or between chunks. The `max_response_size` budget spans all members, a truncated member raises `DecompressionError`, and bodyless responses still skip decompression. `httpclient` goes to 0.7.1. ([#297](https://github.com/Oaklight/zerodep/issues/297))
- **jsonschema**: a dropped `$ref` is quoted verbatim in the warning, so a pointer such as `https://user:password@host/schema.json` put the credential into stderr and any log or alert handler. The warning now removes userinfo from all three forms (`scheme://user:pass@`, `//user:pass@`, bare `user:pass@`); a bare email address has no colon and is left alone. Resolution behaviour is unchanged. `jsonschema` goes to 0.4.2. ([#289](https://github.com/Oaklight/zerodep/issues/289))
- **jsonschema**: `resolve_refs()` and `flatten_schema()` now bound `$ref` inlining with two budgets — distinct target expansions (default 10 000) and emitted nodes (default 500 000) — and raise the new `RefExpansionLimitError` (a `ValueError`) when either is crossed. Previously `_seen` only stopped a ref from re-entering its own chain, so a definition referenced twice per level expanded exponentially: a 1.7 KB schema could take ~23 s and add ~744 MB RSS, and a remote OpenAPI spec could exhaust the process before registration. Expanded targets are now memoized per `(ref, resolution stack)`, so sibling references share one expansion while each result is still deep-copied; circular and unresolvable refs keep their historical behaviour. Callers with a legitimately larger document can raise the limits per call. The node budget also charges each memo key's resolution-stack size, so a deeply nested but small document can hit `RefExpansionLimitError` earlier than its output size suggests; raise `max_expanded_nodes` for a legitimately deep schema. `jsonschema` goes to 0.4.3. ([#291](https://github.com/Oaklight/zerodep/issues/291))
- **http**: `httpclient` no longer forwards `Authorization`, `Proxy-Authorization` and `Cookie` across a redirect that changes origin. The redirect chain reuses one header set, so a 301/302/303/307/308 to a different scheme, host or port replayed the caller's bearer token, basic credentials or session cookie to the new origin, and an `https` → `http` hop sent them in plaintext. Those three headers are now removed before the next hop and stay removed if the chain returns to the original origin; same-origin redirects keep them, other headers are untouched, and there is no opt-out switch. Digest auth is disabled once the chain leaves the original origin, so a 401 challenge from the new origin cannot harvest the configured credentials. Relative `Location` values are now resolved against the current URL, and scheme-relative (`//host/path`) redirects keep the current scheme instead of being treated as a path. `httpclient` goes to 0.6.5. ([#287](https://github.com/Oaklight/zerodep/issues/287))

### Developer Experience

- **cli**: `zerodep manifest --check` compares `manifest.json` with the module source tree and exits 1 with `manifest.json is stale; run make manifest` without rewriting the file. A new local pre-commit hook (`manifest check`) runs it on every commit, so a stale manifest fails before review instead of in CI. `release-check` and the new command share one comparison helper, so both report the same verdict from the same hashes. ([#298](https://github.com/Oaklight/zerodep/issues/298))

## [2026.10.25] - 2026-10-25

### Features

- **httpserver**: new `App.on_request_rejected` signal and exported `RejectedRequest` dataclass for requests refused while being read, before any `Request` exists: a malformed request line (`400`), a body over `max_body_size` (`413`), a read timeout (`408`), a body shorter than `Content-Length` (`400`) and any other read error (`500`). The handler receives a stable `reason` (`bad_request`, `too_large`, `timeout`, `incomplete_body`, `read_error`), the status, the exception and whatever had been parsed (`method`, `path`, `headers`, `content_length`, `bytes_received`). These error responses now carry an `X-Request-Id` (the client's own when usable, otherwise generated; the same id is passed to the signal), and the failures are logged at `warning` instead of `debug`. An invalid `Content-Length` or chunk size now answers `400 Bad Request` (reason `bad_request`) instead of `500`, since it is a client error. Only plain digits are accepted (hex digits for a chunk size), so forms such as `1_0`, `+5` and `0x10` are refused. A client `X-Request-Id` is echoed only when it is a single token of letters, digits and `._~:/+=@-`, up to 128 characters; `RejectedRequest.headers` is a read-only view. Apart from that, applications that register no handler see only the log level and the extra header change. `httpserver` goes to 0.7.0. ([#272](https://github.com/Oaklight/zerodep/issues/272))

## [2026.10.24] - 2026-10-24

### Bug Fixes

- **transport**: `jsonrpc.write_message` and `semantic_search`'s embedding request now refuse `NaN` / `Infinity` instead of putting them on the wire. These were the last two permissive JSON senders once `httpclient`, `httpserver`, `jsonx`, `a2a` and `cdp` were made strict; local stores and log lines stay permissive by design.
- **serialization**: `jsonx.dumps`, `jsonx.dump` and the JSONL helpers now refuse `NaN` / `Infinity` by default instead of writing the bare constants, which are not valid JSON. This is a breaking change for existing callers — a payload that used to serialize now raises — so `jsonx` goes to 2.0.0; pass `allow_nan=True` for the old output. `a2a` encodes its SSE frames, JSON-RPC bodies and agent card, and `cdp` its WebSocket frames, with the same rule, so a non-finite value fails at the call site instead of producing a document a strict peer rejects.
- **http**: `httpserver.JSONResponse` and `httpclient`'s `json=` request body no longer emit or send the non-standard constants `NaN` / `Infinity`. `json.dumps` writes them by default, but `JSON.parse`, Go's `encoding/json`, serde and `json.loads(parse_constant=...)` all reject them, so a server could answer 200 with a body the client cannot parse, and a client could send a request the peer cannot read. `JSONResponse` now raises `ValueError`, as Starlette's does, and `httpclient` raises before opening a socket, naming the value and suggesting `null`; `JSONResponse(..., allow_nan=True)` opts back in. Reading stays lenient: `Response.json()` still accepts non-conforming peers. A `before_request` or `after_request` hook that returns such a body now answers 500, like a handler does, instead of dropping the connection, and an error handler that fails while rendering falls back to the default response.
- **cli**: the commands that read module sources — `manifest`, `bump`, `new`, `version-check`, `dep-graph`, `dep-check` — now resolve the catalog the same way `release-check` does instead of scanning whichever directory the CLI was installed into. With a wheel that is `site-packages`, where every package looks like a zerodep module: `version-check` reported `PIL`, `aiohttp` and every other installed package as needing a version bump, so `--strict` consumers were permanently red. The catalog is now the checkout containing a zerodep `manifest.json` above the current directory, falling back to the one beside the CLI; outside a catalog the command refuses instead of guessing, and `pyproject.toml` alone no longer passes as a catalog. A `manifest.json` that is not a zerodep catalog — a browser extension's, or a stray copy of ours whose modules are not on disk — is never mistaken for one, so `zerodep manifest` cannot overwrite it. Catalogs written before `primary_file` existed (up to `v2026.10.23`) still resolve, via their `files` list.

### Enhancements

- **cli**: with an installed CLI, running a catalog command from inside a checkout — `cd ~/projects/zerodep && zerodep release-check` — now inspects that checkout instead of being refused. When the CLI belongs to a different checkout than the current directory, the command says which tree it used.
- **cli**: `zerodep manifest` creates the catalog again in a checkout that has none, and refuses to write an empty one. `--local` no longer tells an installed CLI to run `zerodep manifest` — advice that pointed at a different tree — and says that `--local` needs a checkout instead.

## [2026.10.23.3] - 2026-10-23

### Features

- **cli**: `zerodep remove <module>` deletes tracked files, drops the lock entry, suggests dependencies that became unused, and warns when another installed module still needs what is being removed. It refuses to delete a file that differs from the lock without `--force`, and supports `--dry-run` and `--json`. ([#252](https://github.com/Oaklight/zerodep/issues/252))
- **cli**: `add` and `update` gain `--dry-run`; `list` gains `--category` and `--json`; new `zerodep search <term> [...]` covers names, descriptions, categories, tiers, and dependencies. ([#252](https://github.com/Oaklight/zerodep/issues/252))
- **cli**: `zerodep release-check` now also verifies that module sources import only the stdlib and sibling modules (imports under `except ImportError` or a `sys.version_info` branch are treated as optional), that frontmatter `deps` match the sibling imports, that every benchmark with a reference library has a `bench-*` extra, and that every test file is wired into the Makefile. `--with-lint` runs the pre-commit hooks and `--with-tests [a,b]` runs correctness tests for the named modules or all of them. ([#258](https://github.com/Oaklight/zerodep/issues/258))

### Infrastructure

- **benchmarks**: `sqlitedict` is no longer installed by the `bench-persistdict` or `dev` extras. It has an unpatched high-severity deserialization advisory (CVE-2024-35515 / GHSA-g4r7-86gm-pgqc) and is unmaintained; the comparison still runs, using trusted in-process data, when you install sqlitedict explicitly.

## [2026.10.23.2] - 2026-10-23

### Features

- **CLI**: `zerodep release-check` runs the pre-release checks in one command — module versions against their declared tags, manifest freshness, CalVer consistency between `pyproject.toml` and `zerodep.py`, the generated docs module index (when the docs worktrees are mounted) and a clean working tree. `--version X` also validates the version that will be tagged (CalVer and not already tagged). The manifest check compares the fields describing the source tree and ignores the commit-derived `generated` / `last_updated` timestamps. The Release workflow now calls it instead of repeating the steps in YAML, so the local check and CI cannot drift apart.

### Infrastructure

- **release**: `release.yml` is now the only PyPI publisher. The separate `pypi.yml` could no longer publish (the trusted publisher is bound to `release.yml`) and its `release: published` trigger only produced red runs. Re-publishing a version whose upload failed is a `workflow_dispatch` with that explicit `version`: the workflow detects the existing tag, skips the manifest bump, commit, tag, release, and benchmark, and runs only the PyPI job, which first checks PyPI and does nothing if the version is already there.

## [2026.10.23.1] - 2026-10-23

### Features

- **cli**: installs now record `zerodep.lock.json` next to the vendored files, with the resolved source ref, each module's version and upstream hash, the sha256 of every installed file, and whether the module was requested or pulled in as a dependency. `add` writes it, `update` refreshes it, and `--no-lock` opts out. ([#249](https://github.com/Oaklight/zerodep/issues/249))
- **cli**: `update` no longer overwrites blindly. It distinguishes `up-to-date`, `outdated`, `locally-modified`, `conflict`, `missing`, `unverified` and `upstream-removed`; modules it will not touch are reported and make the command exit 1. New `--diff` previews the changes, `--check` is a CI gate, and `--force` overwrites a local edit on purpose. ([#250](https://github.com/Oaklight/zerodep/issues/250))
- **cli**: new `zerodep status` command lists every installed module with its installed version, latest version and state, with `--json` and `--exit-code` for automation.
- **cli**: `add`, `update` and `status` install from the latest published release (cached for an hour) instead of the moving `master` branch; the global `--ref` selects a tag, branch, or commit. Every fetched file is verified against the manifest's content hash before anything is written. ([#251](https://github.com/Oaklight/zerodep/issues/251))
- **cli**: `outdated` uses the same state vocabulary as `status`, so a local edit is no longer reported as an upstream change.

### Changed

- **cli**: a lock is only ever written from bytes that match upstream. On a legacy install without a lock, files that differ are reported as `unverified` and are not updated by `update --all`; the one-time migration is `zerodep update --all --force` (or per module: `update <module> --diff`, then `update <module> --force`). This prevents an existing local edit from being adopted as the baseline and later overwritten.
- **manifest**: module entries now include `primary_file`, the file their `content_hash` describes.

### Infrastructure

- **packaging**: the `bench-toon` reference moved from a `pyproject.toml` extra to `requirements-bench-toon.txt`. PyPI rejects direct URLs in published metadata, so the extra made every sdist unuploadable; the lint-test and benchmark jobs now install the pinned file in their required step. The release workflow also builds the PyPI artifact from the new tag and requests `actions: write`, so the benchmark cascade can dispatch.

## [2026.10.23] - 2026-10-23

### Features

- **sse** (v0.4.0): the module now produces event streams as well as consuming them. `encode_event()` formats one `text/event-stream` block from `data`, `event`, `id` and `retry`: multi-line data becomes one `data:` field per line, CRLF and CR are normalized, and a line break in `event` or `id`, NUL in `id`, or a negative/non-integer `retry` raises `ValueError`. `encode_comment()` emits heartbeat comment blocks. Both are pure functions with no network dependency, so they work with `httpserver.StreamingResponse` or any other streaming transport. ([#241](https://github.com/Oaklight/zerodep/issues/241))
- **toon** (v0.6.0): the module now implements TOON 4.4 end-to-end, with the encoder and decoder rebuilt on the reference algorithms. All 564 official conformance fixtures pass (up from 359/564) and `toon/conformance_baseline.json` is empty; `bench-toon` moves to `toon-python@91413d14` (spec 4.4). The pre-4.0 `lengthMarker` option was removed by the specification: encoders never emit `[#N]`, decoders reject it, and passing the option raises `ValueError`. ([#184](https://github.com/Oaklight/zerodep/issues/184))
- **httpclient** (v0.6.0): the module-level helpers now reuse connections. `get()`, `post()` and friends (`async_get()`, …) share a process-wide pool instead of opening a connection per call — measured against the keep-alive server, sequential `get()` went from ~990 to ~1900 requests/s with three connections for 300 requests. Async pools are per event loop, since pooled streams belong to the loop that created them. `close_pools()` / `aclose_pools()` release them. A pooled connection the server closed while idle is detected before use (socket peek, async `at_eof()`), and `GET`/`HEAD`/`OPTIONS`/`PUT`/`DELETE` are retried once on a fresh connection if the race is lost. The pool key now includes `verify`, so a connection built with `verify=False` is never handed to a verifying request. Idle sockets are also bounded: at most `DEFAULT_MAX_TOTAL_CONNECTIONS` (100) are kept across all hosts, the oldest is evicted first, and entries idle beyond the pool timeout are swept on the next release, so talking to many hosts cannot pin one socket each. Both the cap and the idle window are per client (`max_total_connections`, `pool_idle_timeout`).
- **httpclient**: `on_timing` reports request milestones — `request_started`, `headers_received` (time to first byte) and `body_complete` — as `(event, elapsed)` seconds on a monotonic clock. The module-level helpers and `Client` / `AsyncClient` accept it; streaming responses report `body_complete` when the body is consumed rather than when the stream is opened, and redirects report `headers_received` per hop. ([#172](https://github.com/Oaklight/zerodep/issues/172))
- **semantic_search** (v0.1.0): new zero-dependency dense vector search module. Flat, IVF and LSH indexes share cosine, euclidean and inner-product metrics; text queries work through any `list[str] -> list[list[float]]` callable, with OpenAI, Cohere, Voyage and Jina adapters built in. Documents carry JSON metadata for search-time filters, indexes persist as JSON or SQLite, and `rrf()` / `mmr()` cover hybrid reranking. `quantize=True` compresses vectors to SQ8 at build time and releases the float32 copy, so searches reconstruct distances from the quantized data with about a quarter of the memory footprint. ([#171](https://github.com/Oaklight/zerodep/pull/171))

- **httpserver** (v0.6.0): connections now serve more than one request. HTTP/1.1 stays alive unless the request or the response sends `Connection: close` (matched case-insensitively); HTTP/1.0 stays alive only when the request asks for it; an unrecognised protocol version closes; streaming responses still close. New `App(keep_alive=..., keep_alive_timeout=..., max_requests_per_connection=...)` options tune or disable it. `keep_alive_timeout` bounds only the wait for the next request line, so headers and a slow body keep the full `read_timeout`; an idle connection closes quietly after it instead of answering `408`, while a request that stalls after its request line does get `408`. `HEAD` is dispatched to the matching `GET` route and answers with the same headers — `Content-Length` included — and no body, so a kept-alive client is never left with stray bytes. A client that closes between requests is no longer reported as a bad request. ([#210](https://github.com/Oaklight/zerodep/issues/210))

### Bug Fixes

- **httpclient** (v0.6.1): a sync `stream=True` body is now yielded as it arrives. `iter_bytes()` read with `read(4096)`, which blocks until the buffer fills or the stream ends, so five 23-byte SSE events sent 0.4 s apart reached `EventSource` together at 2.0 s — heartbeats, `Last-Event-ID` reconnects and token-by-token output all stalled. `read1()` returns whatever the transport currently has, matching the async path, which already read per chunk.
- **httpserver** (v0.6.1): a streaming generator blocked in `await` can now stop when the client disconnects. `writer.is_closing()` can stay false after a peer FIN while `reader.at_eof()` turns true, so the periodic check missed the disconnect until the generator's own timer — measured at 5 s — leaving the socket in CLOSE_WAIT. `StreamingResponse(disconnect_on_eof=True)` makes the check consult the read side too. Because EOF is indistinguishable from a legal half-close (the client stops sending but keeps reading), the option is off by default; enable it for clients that never half-close, such as browsers and common HTTP libraries. Generators that yield promptly are unaffected; with the default, a peer that only sends FIN and never RST is noticed at the next yield rather than while blocked.
- **sse** (v0.4.1): `encode_event()` raises `TypeError` naming the argument when `data`, `event` or `id` is not a string, instead of failing inside the formatter with `AttributeError` or referring to a bytes-like object. The docs now also state that line sources must be split on CR/LF only: `str.splitlines()` breaks on U+2028, U+2029, U+0085, VT and FF, which the event-stream format treats as data, silently truncating payloads.
- **httpclient**: a streamed body that ends before its declared `Content-Length` now raises `HttpConnectionError` instead of returning the short body as if it were complete. `iter_bytes()`, `iter_lines()`, `read()` and their async equivalents track the bytes received for a fixed-length response and fail when the peer closes early, and `body_complete` is not reported for a truncated body. Responses that never carry a body — `HEAD` requests and `204`/`304` statuses — are exempt. ([#236](https://github.com/Oaklight/zerodep/issues/236))

- **toon** (v0.6.1): `encode()` and `decode()` now reject unknown option keys with `TypeError`, so a porting typo such as the reference's `indent_size` no longer silently emits a different document. `decode()` accepts UTF-8 encoded `bytes`/`bytearray` and raises `ToonDecodeError` for invalid UTF-8, and the `ToonDecodeError` docstring now states the non-`ValueError` contract.
- **jsonx** (v1.0.2): `loads_lines()` now opts out of its batch fast-path when a custom decoder or hook is supplied, matching `loads()`: callbacks run once per value instead of being invoked speculatively up to three times, and a hook's `JSONDecodeError` rejection is not retried. `loads()` rejects `bytes` with an explicit `TypeError` naming the limitation instead of leaking the regex scanner's internal error.
- **toon** (v0.6.0): the list form now round-trips a nested object value. `[{'d': {}}]` encodes as `- d:` and decodes back instead of dropping `d`, and an array of objects with differently-keyed sub-objects decodes its own encoder output instead of raising. The encoder now writes the item header and its first key on one line, matching the reference. ([#188](https://github.com/Oaklight/zerodep/issues/188))
- **jsonx** (v1.0.1): `loads()` tries `json.loads` on the raw text first and runs the comment/trailing-comma scanner only when that fails, since JSON is a subset of JSONC. On comment-free documents this removes two full regex passes that cost about 14× the parse itself (129 KiB document: 65.6 ms → 4.05 ms); a genuinely JSONC document pays one extra failed parse. Hooks and custom decoders opt out of the fast path, so they are never invoked on a speculative parse; when preprocessing leaves the text unchanged there is nothing to retry, so a failure is reported once — a hook that raises `JSONDecodeError` to reject a document is not asked again and its refusal is not overridden. ([#206](https://github.com/Oaklight/zerodep/issues/206), [#208](https://github.com/Oaklight/zerodep/pull/208))
- **toon**: `decode()` raises `ToonDecodeError` for an invalid escape sequence and for a trailing backslash instead of a bare `ValueError`, matching the documented contract and the conformance gate's `shouldError` expectation. Nine fixture IDs move from failing to passing (350 → 359 of 564). `ToonDecodeError` is not a `ValueError` subclass, so a caller's `except ValueError` around `decode()` no longer catches malformed input — that is the intended contract, and `docs/modules/toon.md` now says so. The rest of the gap against the spec is input the decoder silently accepts, not error typing; it stays recorded in the conformance baseline and is tracked by [#184](https://github.com/Oaklight/zerodep/issues/184). ([#198](https://github.com/Oaklight/zerodep/issues/198), [#209](https://github.com/Oaklight/zerodep/pull/209))
- **httpserver**: a connection that was accepted but never sent a request no longer holds a shutdown for `shutdown_grace_timeout`. Waiting for a request line is idle whether it is the first one or the next on a reused connection, so a TCP health probe or load-balancer check is closed immediately instead of being drained as if a request were in flight. The boundary is the end of the wait for that line: as soon as a request line arrives the connection stops being idle, so a body that is still uploading is drained and answered rather than cut off mid-transfer. ([#220](https://github.com/Oaklight/zerodep/issues/220))
- **httpserver**: a shutdown now waits for requests that are already being handled on 3.10/3.11 too. `Server.wait_closed()` returns immediately there, so `_serve` used to exit and `asyncio.run` cancelled the connection handler mid-response; handlers are tracked and drained for up to `shutdown_grace_timeout` (default 5 s) before cancellation, and a response produced after shutdown began carries `Connection: close`. `App.shutdown()` is also a no-op once the loop has closed instead of raising `Event loop is closed`. ([#216](https://github.com/Oaklight/zerodep/issues/216))
- **httpserver**: a graceful shutdown no longer waits out `keep_alive_timeout` for idle clients. Since Python 3.12 `Server.wait_closed()` waits for every open connection, and an idle kept-alive connection stays open until the idle window expires — 5 s by default, longer if configured. Connections waiting for their next request line are now closed when shutdown starts; in-flight requests still finish. ([#215](https://github.com/Oaklight/zerodep/pull/215))
- **httpclient**: a socket timeout now raises `HttpTimeoutError` instead of `HttpConnectionError` — the module's backwards-compatible `TimeoutError = HttpTimeoutError` alias shadowed the builtin, so the generic `OSError` branch won. Timeouts are also never retried, since a retry doubles the caller's wall-clock budget and can reach the server twice; a reused connection takes the current call's timeout; a request that fails mid-body closes its connection instead of returning a half-consumed one to the pool; and an HTTP/1.0 response is pooled only when it sends `Connection: keep-alive` (RFC 7230 §6.3). The async default pool now lives on its event loop, so a finished loop's pool is collected instead of leaking one socket per `asyncio.run()`, and a forked child drops inherited sockets. ([#212](https://github.com/Oaklight/zerodep/issues/212), [#213](https://github.com/Oaklight/zerodep/pull/213))
- **soup** (v0.7.1): a comma inside a quoted attribute value was skipped outright, so a selector list such as `[title="a,b"], [title="c"]` parsed as a descendant selector and returned nothing — discarding the groups that parsed correctly. The list is now split on top-level commas only, tracking quoted strings, brackets and parentheses, and the groups are unioned in document order. An empty group (a trailing or doubled comma) raises instead of widening to every element, and an unsupported pseudo-element raises instead of silently dropping its group. ([#196](https://github.com/Oaklight/zerodep/pull/196))
- **soup** (v0.8.0): attribute selectors now compare values in the HTML Standard's legacy attribute set (`type`, `lang`, `dir`, `rel`, `method` and 41 more) ASCII case-insensitively for `=`, `~=`, `|=`, `^=`, `$=` and `*=`. The other 45 names previously under-matched a case-differing selector. This diverges from soupsieve 2.10 on purpose — it folds `type` only — so `[lang="en"]` now matches `lang="EN"`, as it does in every browser. ([#194](https://github.com/Oaklight/zerodep/pull/194))
- **soup** (v0.8.1): `[attr|=""]` now matches a value that begins with `-` as well as an exactly-empty one. Selectors Level 4 §6.1 defines `|=` with no empty-string exclusion — unlike `~=` in the same section and `^=`, `$=`, `*=` in §6.2, which each have one — so the previous behaviour under-matched. ([#201](https://github.com/Oaklight/zerodep/pull/201))
- **toon** (v0.5.0): empty arrays now encode as `key: []` and never as the legacy `key[0]:` form, per spec §9.1, and an empty-string key no longer disappears when its value is an empty array. ([#195](https://github.com/Oaklight/zerodep/pull/195))

### Infrastructure

- **manifest**: `last_updated` timestamps are canonicalized when the manifest is generated. Git reports a UTC author date as `Z` in some versions and `+00:00` in others, so a tracked manifest regenerated in a different environment showed a spurious diff; regeneration now differs only in the `generated` timestamp. Eight tracked entries are normalized once.
- **Makefile**: `make test` and `make benchmark` now cover every module — 73 test files and 42 benchmarks. The hand-maintained aggregates had left out 24 modules, including `httpserver` and `s3`, while the help text promised "all modules"; `make test` also passes `-rs` so skipped cases are visible. CI was unaffected because it runs `pytest` directly, but the local gate documented in `AGENTS.md` was incomplete.
- **Makefile**: `sse` had no target, so `make test` silently skipped its 67 tests while CI's bare `pytest` ran them. `make test-sse` and `make benchmark-sse` now exist, both are in the `test`/`benchmark` aggregates, and `-rs` reports skip reasons. The httpclient and httpserver pages now cross-link to `sse` for event-stream consumption and server-side encoding. ([#242](https://github.com/Oaklight/zerodep/issues/242))
- **benchmark modules skip without `pytest-benchmark`**: forty of the forty-one `test_*_benchmark.py` modules took the `benchmark` fixture without guarding on the plugin, so a checkout without the benchmark extra reported every case as `fixture 'benchmark' not found` instead of skipping. Each now calls `pytest.importorskip("pytest_benchmark")`.
- **benchmarks**: the benchmark workflow now installs the TOON reference from the `bench-toon` git pin instead of an unpinned `git+` install with `|| true`, and asserts that `toon/` rows are present in the artifact. A failed reference install now fails the job instead of silently dropping the comparison, matching the guard `s3` already had.
- **benchmark extras use Pillow 13 on Python 3.11+**: all 39 open Dependabot advisories against `bench-qr` / `bench-png` (4 critical, 23 high, 12 medium) are fixed in Pillow 13.0.0. That release requires Python 3.11, so the pin is split — 13.0.0 from 3.11, 12.3.0 (the last release supporting it) on 3.10. Only the benchmark reference extras are affected; nothing in the modules themselves depends on Pillow.
- **the suite collects under `python -m pytest` again**: `import qrcode` imports `png`, and with the repository root on `sys.path` — which `python -m` puts there, the `pytest` console script does not — that bound `png/` as an empty namespace package and cached it, so the png tests' own import failed and collection aborted the run. The png test modules drop any cached `png` that is not this directory's own module before importing it — a namespace entry, or the real `pypng` module that `qrcode` binds when it is installed. Full collection is 8805 tests, no errors. ([#223](https://github.com/Oaklight/zerodep/issues/223))
- **dotenv and frontmatter benchmarks now measure the real reference**: both test directories are named like the packages they compare against, and pytest's prepend import mode put them ahead of site-packages, so `pytest.importorskip` bound the repo's own module and the published `test_python_dotenv` / `test_python_frontmatter` columns were the zerodep implementation on both sides. Each benchmark now hides the shadowing entries while importing the reference, restores them afterwards, and raises if the bound module lives inside the repository, so the collision fails loudly instead of producing plausible numbers. ([#205](https://github.com/Oaklight/zerodep/issues/205))
- **tabulate correctness tests are environment-independent again**: the reference switches from `len(s)` to `wcwidth` for column widths when that package is installed, while zerodep's default is `len(s)`. Where `wcwidth` arrives as a transitive dependency, four unicode/CJK comparisons were measuring two different width rules and failed. The test hides `wcwidth` for the reference import and asserts it stayed hidden. `WIDE_CHARS_MODE` now counts zero-width marks (nonspacing, spacing combining, enclosing and format characters) and Hangul medial/final jamo as zero — `café` is four columns and हिन्दी three — matching `wcwidth`'s per-character widths; clusters (emoji presentation sequences, Indic conjuncts) are counted per component and documented as where the two diverge. New tests compare each shape to the per-character `wcwidth` sum, and the `WIDE_CHARS_MODE=True` table output to the wcwidth-backed reference. ([#228](https://github.com/Oaklight/zerodep/issues/228))
- **soup correctness tests use soupsieve only where it is the reference**: the suite compares zerodep's results with soupsieve, but two groups encode behaviour soupsieve gained in 2.10 — the Selectors-4 empty-value guards on `^=`, `$=`, `*=` (#201) and whitespace around selector-list commas (#204). With an older soupsieve (2.8.x is common in pinned environments) those 8 comparisons failed on the reference side even though zerodep follows the spec. The direct assertions still run everywhere; the reference comparisons are skipped below 2.10.
- **CI** runs the test suite for pull requests into any base branch, not only `master`, so a stacked PR no longer needs a manual `workflow_dispatch` to get checks. ([#190](https://github.com/Oaklight/zerodep/pull/190))
- **toon spec conformance gate**: the official TOON spec 4.4 fixtures (564 cases — 160 encode, 404 decode) are vendored under `toon/fixtures/`, pinned to `toon-format/spec` `v4.4.0`, and gated in CI by a ratchet baseline that can only shrink. Current standing: 350/564. Stage 1 of [#184](https://github.com/Oaklight/zerodep/issues/184). ([#195](https://github.com/Oaklight/zerodep/pull/195))
- **s3 benchmarks** now run against a SeaweedFS container instead of MinIO (abandoned upstream). CI provides the endpoint via a GitHub Actions service container and the `S3_TEST_ENDPOINT` convention, so the s3 benchmark comparison is finally published on every run.

## [2026.9.28] - 2026-09-28

### New Modules

- **aiosqlite** (v0.1.0): Async wrapper for Python's built-in `sqlite3` — dedicated worker thread per connection, full `sqlite3.Connection`/`sqlite3.Cursor` API mirror, convenience shortcuts (`execute_fetchall`, `execute_fetchone`, `execute_insert`). ([#180](https://github.com/Oaklight/zerodep/pull/180))

### Bug Fixes

- **httpclient**: Close `StreamReader` in `StreamingResponse.aclose()` and release reader/writer references to prevent CLOSE_WAIT socket leak. Calls `feed_eof()` to unblock pending reads before cleanup. ([#178](https://github.com/Oaklight/zerodep/pull/178))
- **httpserver**: Detect client disconnect during streaming responses to prevent CLOSE_WAIT leak. Adds periodic `is_closing()` checks via `asyncio.shield()` + `wait_for()` when the generator is blocked on slow upstream I/O. Configurable via `StreamingResponse(disconnect_check_interval=...)`. ([#179](https://github.com/Oaklight/zerodep/pull/179))
- **jsonschema**: Preserve genuine multi-branch `anyOf`/`oneOf` unions instead of collapsing them to the first non-null branch. Previously `float | list[float] | None` silently discarded all branches but the first. Now unions with 2+ non-null branches keep the remaining branches under their original keyword (`anyOf` or `oneOf`), with the null branch stripped and `nullable: true` set. ([#173](https://github.com/Oaklight/zerodep/pull/173))

### Documentation

- Register `s3` module in docs index config. ([#174](https://github.com/Oaklight/zerodep/pull/174))

### Infrastructure

- Add measurement scripts under `_scripts/experiments/`: supply-chain attack surface, import memory, cold-start latency, and install footprint. ([abc8d78](https://github.com/Oaklight/zerodep/commit/abc8d78), [77cecc0](https://github.com/Oaklight/zerodep/commit/77cecc0), [499b8c5](https://github.com/Oaklight/zerodep/commit/499b8c5))

## [2026.9.15] - 2026-09-15

### New Modules

- **profiler** (v0.1.0): cProfile wrapper module with text and HTML report output (table, flamegraph, icicle chart styles). Sync + async context managers for easy profiling. ([#161](https://github.com/Oaklight/zerodep/pull/161), [#166](https://github.com/Oaklight/zerodep/pull/166))

### Features

- **profiler**: Add `TracingProfiler` — per-call tracing profiler with thread-aware collection using `sys.monitoring` (PEP 669, Python 3.12+) with `sys.settrace` fallback. Same output interface as `Profiler` plus raw trace access via `traces()`. ([#168](https://github.com/Oaklight/zerodep/issues/168), [#169](https://github.com/Oaklight/zerodep/pull/169))
- **profiler**: Add flamegraph and icicle chart visualization styles with interactive zoom, search, tooltips, and collapsible stacks. ([#166](https://github.com/Oaklight/zerodep/pull/166))
- **ratelimit**: Add `CompositeLimiter` for multi-window rate limit enforcement (e.g., RPM + RPD). ([#159](https://github.com/Oaklight/zerodep/pull/159))
- **ratelimit**: Add `CompositeLimiter` introspection API — `detail()`, `__iter__`, `__repr__` on all limiter classes. ([#163](https://github.com/Oaklight/zerodep/pull/163), [#164](https://github.com/Oaklight/zerodep/pull/164))
- **httpserver**: Add TLS support (`ssl_certfile`/`ssl_keyfile`) and socket tuning parameters (`backlog`, `reuse_port`). ([#165](https://github.com/Oaklight/zerodep/pull/165))
- **httpserver**: Add request lifecycle signals — `on_request_start`, `on_request_end`, `on_error` hooks. ([5356aa4](https://github.com/Oaklight/zerodep/commit/5356aa4))
- **jsonschema**: Add JSON Schema data validation — `schema_validate()` and `iter_errors()` for validating data instances against JSON Schema documents (Draft 2020-12 subset for OpenAPI 3.x). Supports type, enum, const, string/number constraints, object keywords, array keywords, composition (allOf/anyOf/oneOf/not), if/then/else, and boolean schemas. 60-180x faster than `jsonschema` PyPI. Module tier upgraded from `medium` to `subsystem`. ([#131](https://github.com/Oaklight/zerodep/issues/131), [#157](https://github.com/Oaklight/zerodep/pull/157))
- **jsonschema**: Add `resolved=True` flag to `iter_errors()` / `schema_validate()` for resolve-once-validate-many pattern — skip redundant `$ref` resolution when the caller has already called `resolve_refs()`. ~3.4x faster for repeated validation against the same schema. Note: `resolved=False` remains the safe default; passing `resolved=True` on an unresolved schema silently skips `$ref` targets. ([#157](https://github.com/Oaklight/zerodep/pull/157))

### Bug Fixes

- **httpserver**: Guard `_dispatch` against `BrokenPipeError` escalation. ([c0229d1](https://github.com/Oaklight/zerodep/commit/c0229d1))

### Infrastructure

- Add cold-start benchmark for import + first-call overhead. ([#160](https://github.com/Oaklight/zerodep/pull/160))


## [2026.9.12] - 2026-09-12

### Bug Fixes

- **jsonschema**: Position-aware walkers preserve user parameter names that collide with schema keywords (e.g. `title`, `deprecated`, `examples`). Previously these were silently stripped from `properties` maps. Also adds `dependentSchemas` to the property-map key set. ([#153](https://github.com/Oaklight/zerodep/issues/153), [#154](https://github.com/Oaklight/zerodep/pull/154))

### Infrastructure

- **CI**: Inline PyPI publish into `release.yml` as a direct job instead of unreliable `gh workflow run` dispatch via `GITHUB_TOKEN`. ([#152](https://github.com/Oaklight/zerodep/issues/152), [#155](https://github.com/Oaklight/zerodep/pull/155))

## [2026.9.9] - 2026-09-09

### Features

- **CLI**: Add `outdated --json` flag for machine-readable JSON output with module list and `outdated_count`. ([#149](https://github.com/Oaklight/zerodep/pull/149))
- **CLI**: Add `outdated --exit-code` flag — exit 1 when outdated or renamed modules found, following `git diff --exit-code` convention. ([#149](https://github.com/Oaklight/zerodep/pull/149))
- **CLI**: Add `update --all` flag to discover and update all outdated modules without listing them explicitly. ([#149](https://github.com/Oaklight/zerodep/pull/149))
- **CLI**: Add `[tool.zerodep]` config support in `pyproject.toml` — `vendor-dir` key allows omitting `-d` flag in projects that declare their vendor directory. Uses a lightweight regex parser (no `tomllib` dependency, works on Python 3.10+). ([#149](https://github.com/Oaklight/zerodep/pull/149))
- **httpclient**: Add cookie support — `Response.cookies` / `StreamingResponse.cookies` property, `cookies=` kwarg on all request functions, session cookie jar on `Client` / `AsyncClient`. ([#150](https://github.com/Oaklight/zerodep/issues/150))
- **httpserver**: Add cookie support — `Request.cookies` property (lazy-parsed), `Response.set_cookie()` / `delete_cookie()` methods on all response types. ([#150](https://github.com/Oaklight/zerodep/issues/150))

### Bug Fixes

- **httpclient**: Fix multi-`Set-Cookie` header loss where `CaseInsensitiveDict` kept only the last value. ([#150](https://github.com/Oaklight/zerodep/issues/150))

### Infrastructure

- **CLI**: Extract `_scan_outdated()` helper shared by `cmd_outdated` and `cmd_update --all`.
- **CLI**: Add `test_cli.py` with 11 tests covering `--json` output structure, `--exit-code` behavior, `update --all`, and `pyproject.toml` config reading.
- **docs**: Add CI automation section to zerodep skill file documenting the workflow pattern and new CLI flags.

## [2026.9.7] - 2026-09-07

### Bug Fixes

- **validate**: Propagate coerced values in struct field validation — previously coerced values (e.g. string-to-int) were discarded during `create_struct` field processing. ([#148](https://github.com/Oaklight/zerodep/pull/148))
- **validate**: Propagate coerced values in all collection validators (list, set, frozenset, tuple, dict) — coercion results were being dropped in nested collection validation paths. ([#148](https://github.com/Oaklight/zerodep/pull/148))

## [2026.9.6] - 2026-09-06

### Features

- **validate**: Add `Doc` annotation marker for per-field descriptions in JSON Schema. Works with `Annotated[str, Doc("...")]` on both static TypedDict/dataclass fields and dynamically created types. ([#142](https://github.com/Oaklight/zerodep/issues/142), [#143](https://github.com/Oaklight/zerodep/pull/143))
- **validate**: Add `create_struct(name, fields)` for dynamic TypedDict construction at runtime. Fields specified as `(type, default)` tuples where `...` means required. Returns a real TypedDict compatible with `validate()`, `json_schema()`, and `model_validator()`. ([#142](https://github.com/Oaklight/zerodep/issues/142), [#143](https://github.com/Oaklight/zerodep/pull/143))
- **validate**: `json_schema()` now emits `"default"` per property for `create_struct` types and dataclass static defaults. ([#142](https://github.com/Oaklight/zerodep/issues/142), [#143](https://github.com/Oaklight/zerodep/pull/143))

### Bug Fixes

- **validate**: Support PEP 604 unions (`X | Y` syntax) in both `validate()` and `json_schema()`. Previously `types.UnionType` was not recognized, causing PEP 604 unions to silently pass validation and produce empty schemas. Also fix duplicate null in schema when `Optional[X | None]` is double-wrapped by `get_type_hints()`. ([#143](https://github.com/Oaklight/zerodep/pull/143))
- **validate**: Detect `Required`/`NotRequired` from annotation on Python 3.10 where `typing.TypedDict` doesn't populate `__required_keys__`/`__optional_keys__` correctly for these wrappers. ([#141](https://github.com/Oaklight/zerodep/pull/141))
- **httpclient**: Use byte-buffer in `iter_lines()`/`aiter_lines()` to prevent UTF-8 corruption when multi-byte characters are split across chunk boundaries. ([#140](https://github.com/Oaklight/zerodep/pull/140))
- **httpclient**: Fix `iter_lines()` bypassing gzip decompression.

### Performance

- **retry**: Optimize decorator overhead -60% (430→170 ns) and retry-with-failures -30% (3,374→2,348 ns). Fast-path for success case bypasses `_retry_sync` loop. Module-level caching of `random.random`. ([#144](https://github.com/Oaklight/zerodep/pull/144))

## [2026.9.4] - 2026-09-04

### Features

- **httpserver**: Add optional `background` callback to `StreamingResponse` — a sync or async callable invoked after the stream generator completes (including on client disconnect). Follows the Starlette `BackgroundTask` pattern. Callback exceptions are logged at warning level and suppressed. ([#132](https://github.com/Oaklight/zerodep/issues/132), [#133](https://github.com/Oaklight/zerodep/pull/133))
- **httpserver**: Add `on_startup` and `on_shutdown` decorator hooks for server lifecycle management. Startup hooks run in registration order before accepting connections; shutdown hooks run in reverse order (LIFO) after server stops. Both sync and async callables supported. Shutdown hooks are guaranteed to run even on partial startup failure. ([#134](https://github.com/Oaklight/zerodep/issues/134), [#137](https://github.com/Oaklight/zerodep/pull/137))
- **httpserver**: Add `State` class and `request.state` attribute for per-request data sharing between middleware and handlers. Follows the Starlette pattern with `__dict__`-based attribute access. ([#135](https://github.com/Oaklight/zerodep/issues/135), [#138](https://github.com/Oaklight/zerodep/pull/138))

### Bug Fixes

- **httpserver**: `shutdown()` is now thread-safe — uses `loop.call_soon_threadsafe()` instead of directly calling `asyncio.Event.set()`, which was silently failing when called from a different thread.
- **httpserver**: Generator `aclose()` failure in `StreamingResponse` no longer prevents the background callback from running.

## [2026.8.30] - 2026-08-30

### Bug Fixes

- **httpclient**: `_aiter_chunked` no longer crashes with a bare `ValueError` when the chunk-size line is not valid hex (e.g. when an upstream reverse proxy injects a raw HTTP error into an active chunked stream). Now raises `HttpConnectionError` with the raw line content (truncated to 100 bytes). ([#129](https://github.com/Oaklight/zerodep/issues/129), [#130](https://github.com/Oaklight/zerodep/pull/130))

### Infrastructure

- **benchmarks**: auto-discover reference libraries from `pyproject.toml` extras instead of hardcoded lists. Fix ratelimit benchmark skipping entire suite when limiter is absent.

## [2026.8.25] - 2026-08-25

### New Modules

- **ratelimit** (v0.1.0): zero-dependency multi-algorithm rate limiter with 4 algorithms (Token Bucket, Fixed Window, Sliding Window Counter, GCRA) behind a common `RateLimiter` protocol. Convenience API: `ratelimit()` decorator/context manager (sync + async), `create_limiter()` factory, `parse_quota()` string parser (`"10/s"`, `"100/m burst 200"`), `ThreadSafeLimiter` with per-key locking, `RateLimitExceeded` exception, wait-and-retry with timeout. Full async API (`aacquire`/`apeek`) on all limiter classes. 2-4x faster than `limits` library, within 1.05x of `token-bucket` C-extension on FixedWindow. ([#120](https://github.com/Oaklight/zerodep/issues/120), [#121](https://github.com/Oaklight/zerodep/pull/121))

### Bug Fixes

- **sibling imports**: `_ensure_sibling_path()` now supports both flat (`_vendor/soup.py`) and nested (`soup/soup.py`) vendor layouts. Previously only the nested layout worked, causing silent import failures in flat-vendored projects. Restored `os.path.abspath(__file__)` for robustness. Affects 9 modules: readability, qr, vcs, skills, sse, config, a2a, acp, cdp. ([#124](https://github.com/Oaklight/zerodep/issues/124), [#125](https://github.com/Oaklight/zerodep/pull/125))
- **CLI**: `bump` subcommand now uses `primary_file` instead of `files[0]`. `outdated` subcommand gains `-d/--dir` flag. Benchmark files (`benchmark_*.py`) excluded from module file lists.

### Performance

- **ratelimit**: +75% single-thread throughput via `__slots__` result class, inlined hot paths, per-key threading locks, and eliminated `int()`/`round()` overhead. TokenBucket: 1338→762 ns/op. Multi-thread different-key: +76%. ([#126](https://github.com/Oaklight/zerodep/pull/126))

## [2026.7.20] - 2026-07-20

### Bug Fixes

- **httpclient**: close async writer in sync `close()` to prevent file descriptor leaks on long-lived connections.

### Infrastructure

- **release**: regenerate `manifest.json` in release workflow to ensure it stays in sync.

## [2026.7.16] - 2026-07-16

### New Modules

- **s3** (v0.2.0): stdlib-only S3-compatible client. Phase 1: SigV4 signing, `get_object`, `put_object`, `head_object`, `delete_object`, `list_objects_v2`. Phase 2: `create_bucket`, `delete_bucket`, `head_bucket`, `list_buckets`, `copy_object`. Benchmarked against boto3 and minio on MinIO Docker.

### Enhancements

- **validate**: accept dataclass instances as input to `validate()`. Instances are automatically converted to dicts via `dataclasses.fields()` at each nesting level, enabling recursive validation of nested dataclass trees. Cross-type validation (dataclass instance against TypedDict schema) also works. Previously, passing a dataclass instance would raise `ValidationError: Expected dict, got <ClassName>`.
- **httpclient**: add `CaseInsensitiveDict` for headers; use throughout the header pipeline. Fixes case-insensitive header deduplication. ([#116](https://github.com/Oaklight/zerodep/issues/116))
- **httpclient**: align sync/async client behavior and interface parity. `AsyncClient.close()` no longer warns on no-op calls.

### Infrastructure

- Add `zerodep` CLI skill for Claude Code and Hermes Agent.

## [2026.6.29] - 2026-07-02

### Enhancements

- **httpserver**: add Unix domain socket support. Return HTTP error responses instead of silent disconnects. Extract `_send_error_and_close` helper to reduce repetition.

### Bug Fixes

- **httpserver**: fix stale socket test for Python 3.13 compatibility (use `socket.bind()` instead of `socket.connect()`).
- **sse**: replace private slot writes with keyword args in `_SSEParser`, fixing initialization issues. Bump to 0.3.2.

### Performance

- **validate**: O(1) discriminated union dispatch — `_try_discriminated` now uses a cached `{literal_value: TypedDict}` dispatch table instead of O(variants) linear scan per call. ~230x faster on large unions (e.g. 500 items × 10-variant union: 917ms → 4ms in production profiling). ([#107](https://github.com/Oaklight/zerodep/issues/107), [#108](https://github.com/Oaklight/zerodep/pull/108))

### Infrastructure

- Pin dev tool versions in CI workflows: ruff 0.15.20, ty 0.0.54, complexipy 5.6.1.

## [2026.6.13] - 2026-06-13

### New Modules

- **jsonx** (v1.0.0): renamed from `jsonc`, now an extended JSON parser supporting JSONC (comments + trailing commas) and JSONL/NDJSON. New API: `loads_lines`, `load_lines`, `dumps_lines`, `dump_lines`. Batch fast-path matches `ndjson` speed on clean JSONL. ([#95](https://github.com/Oaklight/zerodep/issues/95), [#99](https://github.com/Oaklight/zerodep/pull/99))

### New Features

- **readability**: Expose best-candidate `score` in `ReadabilityResult` ([#97](https://github.com/Oaklight/zerodep/pull/97)). New `score: float` field (default `0.0`) carries the readability score of the best candidate container selected by the scoring algorithm. Higher values indicate stronger confidence that the extracted content is a real article rather than navigation/boilerplate. Zero when no scored candidate was found (body fallback). Enables downstream consumers to make smarter content quality decisions (e.g. SPA shell detection).

### Enhancements

- **config**: updated internal dependency from `jsonc` to `jsonx` with backward-compatible fallback to legacy `jsonc` module.
- **CLI**: added `replaced_by` mechanism — `zerodep add jsonc` now installs `jsonx` with a migration notice; `zerodep outdated` detects local `jsonc.py` and suggests upgrading.

### Performance

- **jsonx**: `loads_lines` uses batch parsing (join lines into JSON array, single `json.loads` call) for clean JSONL, achieving ndjson-level performance. Falls back to per-line JSONC processing when comments are present.

## [2026.6.1] - 2026-06-01

### Bug Fixes

- **httpclient**: `_prepare_body(data={"key": "value"})` no longer silently drops dict data when `files` is not provided. Dict data is now URL-encoded as `application/x-www-form-urlencoded`, matching `httpx`/`requests` behavior. ([#93](https://github.com/Oaklight/zerodep/issues/93))

### Testing

- Added concurrency benchmarks for httpclient, websocket, and cache modules.
- Added geometric scale curves for yaml/soup/protobuf/multipart benchmarks. ([#86](https://github.com/Oaklight/zerodep/issues/86))
- Added tracemalloc memory benchmarks for parser modules. ([#84](https://github.com/Oaklight/zerodep/issues/84), [#85](https://github.com/Oaklight/zerodep/issues/85))
- Added min/max/stddev/P95 metrics to benchmark reports. ([#81](https://github.com/Oaklight/zerodep/issues/81))
- Added real-world fixture data for parser module benchmarks. ([#83](https://github.com/Oaklight/zerodep/issues/83))

### Infrastructure

- Refactored CI into a reusable `lint-test.yml` workflow called by both `ci.yml` and `release.yml`.
- Switched lint job to `pre-commit run --all-files` instead of raw ruff commands.
- Unified CI/release reference library installation via `pyproject.toml` extras.
- Used official complexipy pre-commit hook.
- Added `CONTRIBUTING.md` and no-AI-co-author policy to workflow docs.
- Added arXiv badge and citation BibTeX.

## [2026.5.17] - 2026-05-17

### New Modules

- **multipart module**: zero-dependency multipart/form-data parser and encoder per RFC 7578 / RFC 2046. `parse_multipart()` parses request bodies using a boundary-split algorithm with `bytes.find()` for C-level performance. `encode_multipart()` encodes form fields and file uploads. `extract_boundary()` extracts boundary from Content-Type headers. `Part` frozen dataclass with name, data, filename, content_type, headers, `.text` and `.is_file` properties. Robust boundary detection (validates preceding/following bytes to avoid false matches). Content-Transfer-Encoding support (base64, quoted-printable). RFC 5987 `filename*` parameter decoding. Security limits: max_part_size (10 MB), max_parts (1000), max_header_size (16 KB). Single file, ~590 lines, stdlib only. 57 correctness tests + 11 benchmarks (3-7x faster than python-multipart).

### Bug Fixes

- **httpclient**: Remove redundant global `asyncio.Lock()` / `threading.Lock()` from `AsyncClient` / `Client` that serialized concurrent requests and could cause deadlocks. Connection pools already provide internal fine-grained locking.

### Infrastructure

- Added docs/changelog update workflow guidance to AGENTS.md.

## [2026.5.2.1] - 2026-05-02

### Bug Fixes

- **CLI**: `version-check` and `bump` no longer incorrectly auto-bump brand-new modules that have no prior release tag. New modules now display `"new (initial release)"` instead of `"new (needs version bump)"` and are excluded from auto-bump targets.
- **Module versions**: Reverted incorrect version bump on 5 new modules — httpserver (0.1.0), websocket (0.1.0), cdp (0.1.0), useragent (0.1.0), synctex (0.2.0).

## [2026.5.2] - 2026-05-02

### New Modules

- **websocket module**: zero-dependency RFC 6455 WebSocket client with sync + async support. `WebSocketClient` and `AsyncWebSocketClient` for `ws://` and `wss://` connections. Full protocol implementation: upgrade handshake, text frame encoding/decoding with client-side masking, ping/pong auto-response, close frame exchange with status codes. Custom headers for auth tokens, subprotocol negotiation, configurable timeouts. Context manager support (`with`/`async with`). TLS with optional certificate verification. Single file, ~1000 lines, stdlib only (`socket`, `ssl`, `asyncio`, `hashlib`, `struct`). 27 correctness tests (sync + async, echo, timeout, custom server, URL parsing) + 8 benchmarks (vs `websockets` — JSON-RPC roundtrip, large payload, burst messages, connection setup).
- **cdp module**: zero-dependency Chrome DevTools Protocol client for headless browser automation. `CDPClient` and `AsyncCDPClient` communicating over WebSocket with command/response ID matching and event buffering. High-level API: `get_rendered_text()` and `get_rendered_html()` for one-call SPA content extraction. Low-level API: `create_target()`, `close_target()`, `navigate()` (with `Page.loadEventFired` waiting), `evaluate()` (with exception propagation), `set_user_agent()`, and raw `send_command()`. Auto-discovers browser debugger WebSocket URL via `/json/version`. Depends on sibling `websocket` module. ~900 lines, stdlib only. 18 correctness tests (mock CDP server + optional real Chromium) + 10 benchmarks (full render pipeline, multi-target, JS eval throughput, command throughput).
- **httpserver module**: zero-dependency async HTTP server with Flask/microdot-compatible decorator-based routing. Built on `asyncio.start_server()` with raw HTTP/1.1 parsing. `@app.route(path, methods=)`, `@app.get()`, `@app.post()` etc. for route registration. Path parameters with type conversion (`<name>`, `<int:id>`, `<float:price>`, `<path:filepath>`). Return value coercion (dict → JSON, str → text, bytes → binary, tuple → status/headers, None → 204). `StreamingResponse` with chunked encoding for SSE. `FileResponse` for static file serving with directory traversal prevention. `before_request`/`after_request`/`errorhandler` middleware hooks. Sync handlers auto-wrapped via `asyncio.to_thread()`. Graceful shutdown with SIGINT/SIGTERM handling. Single file, ~1000 lines, stdlib only. 58 correctness tests + 26 benchmarks (vs Flask, microdot, bottle — serial, concurrent, sync/async, large payload).
- **SyncTeX module**: zero-dependency SyncTeX parser for bidirectional search between PDF and source. Parses `.synctex` and `.synctex.gz` files produced by TeX engines. `parse_synctex()` extracts input file mappings, page hbox records, and preamble metadata. `inverse_search()` maps PDF page coordinates back to source file and line number using a multi-phase spatial matching algorithm. `forward_search()` maps source file and line number to PDF page coordinates. Supports configurable path prefix stripping for Docker/remote builds. 29 correctness tests.
- **useragent module**: lightweight Chrome/Edge User-Agent string generator with Client Hints headers. `generate()` creates realistic UA strings with matching `Sec-CH-UA-*` headers for Windows, macOS, Linux (desktop) and Android (mobile). Supports low-entropy hints (always included) and high-entropy hints via `accept_ch()` (platform version, architecture, bitness, model, full version list). Deterministic output via `random.seed()`. Single file, ~470 lines, stdlib `random` only. 47 correctness tests + 8 benchmarks (2-3x faster than ua-generator). Inspired by [ua-generator](https://github.com/iamdual/ua-generator) (Apache-2.0).

### Infrastructure

- Added `websockets` to benchmark CI workflow for websocket and cdp performance tracking.
- Added `ua-generator` to benchmark CI workflow for useragent performance tracking.
- Added automated PyPI publish workflow (`.github/workflows/pypi.yml`) triggered on GitHub Release, with change detection to skip version-only bumps.
- Added `AGENTS.md` (unified AI coding assistant instructions) with `CLAUDE.md` symlink for cross-tool compatibility (Claude Code, Codex, Cursor, Copilot, Gemini CLI).

### Enhancements

- **CLI**: added `--from FILE` flag to `zerodep new` for creating modules from existing Python source files. Automatically injects frontmatter if missing (respects shebang/encoding lines), preserves existing frontmatter with CLI override support, and warns on third-party imports.

## [2026.4.27] - 2026-04-27

### New Modules

- **llms.txt module**: zero-dependency parser for the [llms.txt specification](https://llmstxt.org/). `parse()` extracts structured data (title, description, details, H2 sections, Optional entries) from llms.txt files. `find_candidates()` provides unified URL discovery — searches parsed llms.txt entries (exact > extension variation > path prefix) with heuristic `.md` URL fallback when no llms.txt is available. `discover()` probes any URL's root for `/llms.txt` and `/llms-full.txt`, returning raw content via `DiscoveryResult`. Frozen dataclasses (`LlmsTxt`, `FileEntry`, `DiscoveryResult`) for immutable results. 55 correctness tests + 4 benchmarks.
- **PNG module**: zero-dependency PNG/BMP image codec with matrix compression API. `decode_png`/`encode_png` for PNG images (grayscale/RGB/RGBA, 8/16-bit, all 5 row filters), `decode_bmp`/`encode_bmp` for BMP (24/32-bit uncompressed), `convert()` for mode conversion between L/LA/RGB/RGBA, and `matrix_to_png`/`png_to_matrix` for 2D numeric data compression via PNG row filters with lossless float round-trip through tEXt metadata. 104 correctness tests (apple-to-apple vs Pillow) + 24 benchmark tests.

### New Features

- **Protobuf module**: added `byte_size()` method for computing serialized message size without materializing bytes. Useful for pre-allocating buffers and protocol frame length calculation.
- **QR module**: added `qr_to_svg()` and `qr_to_png()` for rendering QR codes as SVG and PNG images. SVG uses a single `<path>` element (zero deps); PNG renders grayscale via sibling `png` module (lazy import). Both support configurable scale, quiet zone border, and foreground/background colors. 24 render tests.
- **Validate module**: added `FieldValidator` and `model_validator` for custom validation logic. `FieldValidator` is an `Annotated`-based constraint that can transform values and raise `ValueError`/`AssertionError` on failure (unlike `Predicate` which only returns bool). `model_validator` is a decorator to register cross-field validators on TypedDict/dataclass types, run after all field validation passes. 18 new tests. Version 0.4.2 → 0.5.0.
- **Sparse Search module**: added post-retrieval re-ranking utilities for hybrid search and RAG pipelines. `rrf()` implements Reciprocal Rank Fusion (Cormack et al., SIGIR 2009) for merging multiple ranked result lists (e.g. BM25 sparse + dense vector search) with per-list weights and top_k truncation. `mmr()` implements Maximal Marginal Relevance for result diversification with user-provided similarity function and internal min-max score normalization. `jaccard_similarity()` provides a set-based similarity building block for MMR. All three are standalone functions operating on generic `list[Result]`. 31 new correctness tests + 5 benchmarks. Version 0.3.2 → 0.4.0.

### Enhancements

- **Markdown module**: added GFM strikethrough (`~~text~~` → `<del>`), task lists (`- [ ]` / `- [x]` with checkbox and class attributes), and extended autolinks (bare `https://` / `http://` URLs auto-linked with trailing punctuation stripping). All outputs match mistune with GFM plugins. 28 new correctness tests + 4 GFM benchmarks. Version 0.3.1 → 0.4.0.
- **Soup module**: added CSS pseudo-selector support — `:first-child`, `:last-child`, `:only-child`, and `:not(selector)`. Covers the most commonly needed structural pseudo-classes. `:not()` accepts any simple selector (tag, class, ID, attribute, or nested pseudo). Added CSS select and pseudo-select benchmarks. Version 0.5.0 → 0.6.0.

### Performance

- **PNG module**: optimized BMP codec, PNG row filters, and mode conversion. BMP decode/encode replaced per-pixel BGR↔RGB loops with `bytearray` slice assignment (C-level ops) — **42-44x speedup** (from 193-265x slower to ~4.6-6.1x slower vs Pillow). PNG row filters optimized: list comprehension + `zip` for Up filter, prefix handling for Sub filter, local variable caching for Paeth. Pre-allocated pixel buffers in decode/encode paths. 7 lossless mode conversions (L↔RGB↔RGBA etc.) converted from per-pixel loops to slice operations. PNG decode/encode ~10% faster overall.
- **Protobuf module**: comprehensive encode/decode optimization — encoder dispatch binding on FieldInfo (eliminates 11-way if/elif), per-field specialized `_is_default` checks, inline 1-byte tag decode fast-path (field numbers 1-15), write-to-buffer varint/scalar encoders (eliminates intermediate `bytes` allocation), cached map entry type metadata (`_MapMeta`), batch message construction via `__dict__.update`. Encode **~41-65% faster**, decode **~7-27% faster**, roundtrip **~39% faster** for large messages.

### Infrastructure

- Refined module categories from 7 to 12 fine-grained groups: network, protocol, serialization, validation, text, config, terminal, crypto, image, process, storage, devtools.
- Renamed `scripts/` → `_scripts/` (internal convention).
- Auto-generate `modules/index.md` during docs build from `manifest.json` + config.
- Fixed `version-check` false positives caused by old project-level SemVer tag collisions and wrong primary file selection.

## [2026.4.25] - 2026-04-25

### New Modules

- **JSON Schema module**: zero-dependency JSON Schema flattening & sanitization. `flatten_schema()` resolves `$ref`, merges `allOf` (deep-merge with type intersection, numeric constraint tightening, required union), simplifies `anyOf`/`oneOf` (nullable detection, single-variant unwrap), and strips unsupported keywords. Each phase is independently callable: `resolve_refs`, `merge_allof`, `simplify_unions`, `sanitize`. Benchmarked against `allof-merge` (JS) across 5 complexity tiers — **1.7-5.3x faster**. 57 unit tests + 13 cross-implementation correctness tests.
- **Readability module**: zero-dependency article content extractor ported from Mozilla Readability.js. `extract()` performs full article extraction with metadata (title, author, excerpt, published_time, site_name, lang, dir). `is_probably_readable()` provides a quick readability heuristic check. Supports JSON-LD and OpenGraph metadata extraction. 2-level retry (ruthless on/off) for robust extraction. 18 Mozilla Readability.js test fixtures for cross-validation. Three-way benchmark: zerodep vs readability-lxml vs Mozilla JS. Depends on `soup` module (no pip dependencies).

### Enhancements

- **Soup module**: extended with tree mutation and serialization APIs — `append()`, `insert()`, `extract()`, `replace_with()`, `unwrap()` for tree manipulation; `to_html()` / `__str__()` for HTML serialization; `__setitem__` / `__delitem__` for attribute setting/deletion; `Soup.new_tag()` factory method for creating detached Tag nodes.

### Performance

- **A2A module**: optimized serialization and deserialization paths — `to_dict()` now avoids `dataclasses.asdict()`-style deep copy overhead. Serialization is now **2.2-2.6x faster** than a2a-protocol (previously 1.4-2.1x slower). Deserialization narrowed from 1.8-4.1x slower to **1.1-1.7x slower** via optimized enum resolution and type dispatch. JSON round-trip is now **1.4-1.5x faster** end-to-end.
- **Cache module**: optimized `TypedKey` construction, decorator wrapper path, and LFU eviction. LRU decorator overhead is now **1.2x faster** than cachetools. TTL decorator reached parity. LFU eviction now **~equal** (previously 1.4x slower).
- **PersistDict module**: optimized SQLite write performance — `PRAGMA synchronous=NORMAL`, `commit_every` parameter for batched writes, deferred commits.
- **QR module**: optimized encoding path — short inputs now only 1.1x slower (previously 2.1x). Medium/long inputs now **1.1-1.2x faster** (previously 1.7-1.9x slower).
- **Readability module**: optimized scoring and tree-walking — small pages **2.1x faster**, medium pages now **1.2x faster** (previously 2x slower). Large pages improved from 2x slower to 1.4x slower vs readability-lxml.
- **Semver module**: optimized parse, comparison, and property access. Parse **~1.3x faster**, sort **~1.4x faster**, compare **~1.4x faster**, property access **~4.5x faster**.

### Bug Fixes

- **Docs**: fixed ReadTheDocs build failure caused by `search` → `sparse_search` module rename.

## [2026.4.15] - 2026-04-15

### New Commands

- **`zerodep bump`**: auto-detect changed modules (via content hash comparison against git tags) and bump their frontmatter version. Supports `--patch` (default), `--minor`, and `--major` levels. Optionally accepts specific module names. Regenerates `manifest.json` after bumping.
- **`zerodep new`**: scaffold a new module directory with template files — module source (with frontmatter, copyright, and `__all__`), correctness test file. Accepts `--category`, `--tier`, and `--deps` options.

### Enhancements

- **`zerodep version-check --strict`**: new flag that exits with code 1 when any module needs a version bump, enabling CI integration.

### CI

- **Release workflow**: new GitHub Actions workflow (`.github/workflows/release.yml`) that automates the full release process — lint, test, auto-detect CalVer version, bump module versions, update project version, commit, tag, and create GitHub Release. Triggered via `workflow_dispatch` with optional manual version override.
- **Benchmark version-check**: added non-blocking `version-check` step to benchmark workflow as a reminder for unbumped modules.
- Raised benchmark alert threshold from 150% to 200% to reduce false positives from CI runner variance.

### Bug Fixes

- **a2a module**: fixed `StrEnum` string representation test for Python 3.11+ (use `.value` attribute instead of f-string formatting).
- **httpclient module**: switched benchmark tests from `httpbin.org` to local test server for reliability.

### Refactoring

- **Complexity reduction**: refactored 19 modules to bring all functions under cognitive complexity 20 (complexipy) and cyclomatic complexity 20 (ruff C901). Modules refactored: cache, validate, tabulate, dotenv, runner, xml, diff, soup, sse, search, scheduler, depdetect, qr, acp, yaml, toon, protobuf, markdown, httpclient.
- Refactoring patterns used: per-type dispatch tables, try-parse extraction, phase-based decomposition, helper function extraction — all within single-file constraint.
- **qr module**: updated copyright notice to reflect substantial refactoring (no longer a direct port).

### Benchmark

- Custom HTML report generator with light/dark theme toggle and per-module benchmark pages for docs embedding.
- Corrected benchmark report color thresholds and AES classification.

### Internal

- Added `complexipy>=5.2.0` dev dependency and `[tool.complexipy]` configuration in `pyproject.toml`.
- Enabled ruff `C901` lint rule with `max-complexity = 20` in `pyproject.toml`.

## [2026.4.11] - 2026-04-11

### Breaking Changes

- **Versioning**: adopted [CalVer](https://calver.org/) (`YYYY.M.patch`) for project-level releases. Individual modules continue to use independent SemVer. Each release represents a stable snapshot of the CLI and all modules.

### New Commands

- **`zerodep dep-graph`**: display module dependency relationships — table view for all modules, or detailed view with transitive impact analysis for a single module (`zerodep dep-graph yaml`).
- **`zerodep dep-check`**: auto-detect changed modules (via content hash comparison against git tags), then run correctness tests for changed modules and all their downstream dependents. Exits with code 1 on test failure for CI integration. Accepts optional module names to check specific modules (`zerodep dep-check yaml config`).
- **`zerodep version-check`**: check which modules have been modified since their declared version tag (existed before, now refactored to share logic with `dep-check`).

### Enhancements

- **Module frontmatter**: added `note` field to all modules pointing to CLI documentation, warning that manual file copy may miss required dependencies.
- **`zerodep add`**: now replaces the generic frontmatter note with a module-specific install command (e.g., `zerodep add config`) when copying files to the user's project.
- **Module versioning**: corrected all module-level versions to reflect actual per-module change history instead of blanket project-version bumps. Modules like `cache` (0.2.0), `prompt` (0.2.0), and `tabulate` (0.1.0) now show their true version.

### Internal

- Extracted `_find_changed_modules()` helper from `cmd_version_check` to share change-detection logic between `version-check` and `dep-check`.
- Added `_build_reverse_deps()`, `_transitive_dependents()`, and `_find_test_file()` utility functions.

## [0.4.1] - 2026-04-10

### Performance

- **Validate module**: added `@functools.lru_cache(maxsize=None)` caching to `_typeddict_fields()`, `_dataclass_fields()`, `_find_discriminator()`, `_is_typeddict()`, `_is_dataclass_type()`, and `_unwrap_annotated()` internal helpers. Eliminates redundant `get_type_hints()` and type introspection calls. Simple validation **3x faster** (9.9 → 3.3 us), bulk data validation now **2x faster than pydantic**.

### Bug Fixes

- **Validate module**: added `_strip_required()` helper to unwrap `Required[T]`/`NotRequired[T]` wrappers before discriminated union matching. Previously, discriminated union dispatch could fail when union members used `Required[Literal[...]]` field annotations.

## [0.4.0] - 2026-04-09

### New Modules

- **Semver module**: PEP 440 version parser and comparator — zero-dependency drop-in replacement for `packaging.version`. Supports full PEP 440 version scheme including epochs, pre/post/dev releases, local versions, and letter normalization. Benchmarked ~2x faster than `packaging` for sorting.
- **Protobuf module**: Zero-dependency proto3 encoder/decoder using Python dataclass schemas. Supports all proto3 scalar types (int32/64, uint32/64, sint32/64, fixed32/64, sfixed32/64, float32, double, bool, string, bytes), nested messages, packed repeated fields, map fields, enums, oneof groups, and unknown field preservation. Schema defined via `@message` decorator + `field(number)` + `Annotated` type aliases — no `.proto` files or `protoc` needed. Proto3 semantics: zero-value fields omitted, packed repeated scalars by default.
- **Persistent Dict module**: `MutableMapping`-based persistent dictionary with pluggable backends (JSON file, SQLite) and pluggable serialization (JSON by default, no pickle). Thread-safe, atomic writes, namespace support via SQLite tables. Factory function `open()` auto-detects backend from file extension.
- **Dep Detect module**: dependency detection and verification utility.

### Enhancements

- **zerodep CLI**: new `outdated` command — compares local file content hashes against the upstream manifest, detecting actual content changes while ignoring metadata-only updates (version bumps).
- **zerodep CLI**: `content_hash` field in manifest — SHA-256 digest of module file content with frontmatter stripped, enabling reliable change detection.
- **zerodep CLI**: `last_updated` field in manifest — ISO 8601 timestamp of the last git commit touching each module's primary file.
- **zerodep CLI**: manifest generation now skips `build/` and `dist/` directories to avoid registering stale build artifacts.
- **Skills module**: `to_markdown()` and `from_dict()` methods for round-trip SKILL.md serialization — programmatic skill authoring, templating, and migration.
- **Skills module**: BM25 index caching — avoids redundant index rebuilds on repeated `select()` calls with the same skill set.
- **Skills module**: `min_score` threshold on `SkillRegistry.select()` — filters out low-relevance results before injection into system prompts.
- **Skills module**: recursive directory discovery (`discover(..., recursive=True)`) — supports hierarchical skill layouts like `category/sub-skill/`.
- **Skills module**: priority/override mechanism (`register(override=True)`, `discover(override=True)`) — enables project > user > system skill precedence.
- **Skills module**: resource content inlining (`to_prompt(inline_resources=True)`) — embeds scripts/references/assets file contents directly in the activation prompt XML.
- **Skills module**: compatibility-based filtering (`filter_compatible()`, `available_tools` parameter on `select()`) — filters skills by tool requirements against the current environment.
- **AES module**: `aes_ecb_padded_size()` utility function — calculates ciphertext size after PKCS7 padding without performing encryption.

## [0.3.0] - 2026-04-01

### New Modules

- **File Lock module**: cross-platform advisory file lock using only stdlib. `fcntl.flock` on Unix/macOS, `msvcrt.locking` with exponential-backoff polling on Windows. Context manager support, non-blocking `try_lock()`, auto parent-dir creation.
- **JSON-RPC module**: JSON-RPC 2.0 protocol implementation with core data types (`JSONRPCError`, `JSONRPCRequest`, `JSONRPCResponse`), exception hierarchy, method dispatcher with streaming support, and async transport over newline-delimited JSON streams. Benchmarked ~12-17x faster than `jsonrpcserver`.

### Enhancements

- **Search module**: Bayesian BM25 probabilistic calibration -- converts unbounded BM25 scores to calibrated [0,1] probabilities via sigmoid likelihood, composite prior, and Bayesian posterior. Supports auto-estimation of α/β from corpus statistics and optional base-rate correction. Calibration state persisted in JSON and SQLite.
- **A2A module**: extracted inline JSON-RPC layer into shared `jsonrpc` module; `A2AError` now subclasses `JSONRPCException` for unified error handling.
- **ACP module**: extracted inline JSON-RPC layer into shared `jsonrpc` module; replaced 39-entry hardcoded camelCase rename map with algorithmic regex-based conversion; unified serialization to A2A-style single recursive `to_dict()` with empty collection filtering.

### Style

- Modernized type annotations: replaced `Optional`/`Dict`/`List` with PEP 604/585 style.
- Added `__all__` exports to all modules.
- Standardized section divider style across modules.
- Added `slots=True` to frozen dataclasses.
- Renamed httpclient test files for naming consistency.
- Standardized test file docstring format.

## [0.2.2] - 2026-03-31

### Enhancements

- **HTTP Client**: added `HttpClientError` as the common base exception; renamed `ConnectionError` / `TimeoutError` to `HttpConnectionError` / `HttpTimeoutError` to avoid shadowing Python builtins (backward-compatible aliases kept).
- **Config module**: added `ConfigError` base exception for `UndefinedValueError`.
- **Frontmatter module**: `HandlerError` now carries a `handler` context field.
- **VCS module**: `CommandError` now captures partial output on timeout and includes a `timeout` field.

### Internal Improvements

- Standardized error type conventions across all subsystem modules: two-level hierarchy, `<Module><Noun>Error` naming, f-string messages with context fields.
- Documented subprocess execution conventions (binary discovery, timeout, encoding, return codes).
- Documented sync/async API mirroring conventions (naming, phase annotations, shared logic extraction).
- Documented large module internal layering conventions (section markers, ordering, phase annotations).
- All 8 patterns in `internals.md` are now Standardized or Implemented.

## [0.2.1] - 2026-03-30

### Enhancements

- **VCS module**: `Mercurial` and `Jujutsu` constructors accept `merge_func` parameter for explicit three-way merge injection; `detect()` forwards it to the backend.
- **Config module**: `Config` constructor accepts `loaders` and `dotenv_loader` parameters for explicit file-format loader and dotenv injection.
- **SSE module**: `SSEClient` and `AsyncSSEClient` constructors accept `transport` parameter for explicit HTTP transport injection; reconnection error handling adapts automatically.

### Internal Improvements

- Introduced `_Unset` sentinel pattern across vcs, config, and sse modules for three-state injection parameters (`_UNSET` = auto-discover, `None` = disabled, callable = injected).
- Added "Explicit Injection" section to internals documentation (English and Chinese).

## [0.2.0] - 2026-03-30

### New Modules

- **Scheduler module**: zero-dependency in-process task scheduler with cron expression support.
- **Sparse Search module**: BM25 family (BM25, BM25+, BM25L) and TF-IDF full-text search engine.
- **Frontmatter module**: parse and serialize YAML/TOML/JSON file-header metadata.
- **Config module**: unified multi-source configuration loader with env vars, .env files, JSON/JSONC/YAML/TOML/INI support, type coercion, and prefix support.
- **Cache module**: in-memory caching with LRU/FIFO/LFU/TTL eviction, sync+async decorator support, thread-safe, cache statistics.
- **Runner module**: structured subprocess execution with sync+async APIs, streaming output (callbacks + iterators), SIGTERM-to-SIGKILL timeout escalation, environment isolation, and command allowlist/blocklist.
- **XML module**: xmltodict-compatible dict-to-XML converter with LLM tag extraction.

### Enhancements

- **HTTP Client**: connection pooling with configurable pool size and idle timeout.
- **HTTP Client**: transparent gzip/deflate auto-decompression for regular and streaming responses.
- **HTTP Client**: HTTP/HTTPS proxy support with CONNECT tunneling.
- **HTTP Client**: Basic and Digest authentication with automatic 401 challenge-response.
- **VCS module**: workspace, branch, and commit lifecycle operations.
- `zerodep` CLI tool for module discovery and dependency-aware copying.
- **zerodep CLI**: recursive module scanning with nested directory support and duplicate name detection.
- Migrated module metadata from `__version__`/`__deps__` to PEP 723 inline script metadata (frontmatter).
- Reverse index optimization for sparse search performance improvement.

### Bug Fixes

- **Runner**: align async partial output handling and process reaping with sync path.
- **Scheduler**: tighten lock discipline around job state transitions to fix race conditions.
- **HTTP Client**: resolve sync/async drifts and enrich error context.
- **HTTP Client**: resolve `ty` type-check errors.

### Internal Improvements

- **Tier 1 refactoring**: normalize sibling import patterns across config, sse, and vcs modules; lazy-load config sibling modules and diff module in vcs to reduce import-time side effects; align terminal color detection across prompt and structlog; annotate cleanup paths with tier classification comments.
- **Tier 2 refactoring**: reorganize httpclient into 12-layer internal sections for clarity; add 14-section structure and sync/async alignment audit to runner; clarify scheduler concurrency model and add error conventions.

## [0.1.0] - 2026-03-27

### Added

- **AES module**: AES encryption/decryption with ECB, CBC, CTR, and GCM modes; supports 128/192/256-bit keys.
- **QR Code module**: QR code generation with zero external dependencies.
- **HTTP Client module**: synchronous and asynchronous HTTP client with streaming response and file upload support.
- **Dotenv module**: `.env` file parser and loader.
- **YAML module**: YAML parser and emitter.
- **JSONC module**: JSON with Comments (JSONC) parser.
- **Retry module**: configurable retry decorator with backoff strategies.
- **Structured Logging module**: structured logging with JSON output and terminal color support.
- **TOON module**: Token-Oriented Object Notation serializer/deserializer.
- **Tabulate module**: plain-text table formatting.
- **Soup module**: lightweight HTML parsing.
- **Prompt module**: interactive terminal prompt utilities.
- **Validate module**: TypedDict/dataclass runtime validator with JSON Schema generation.
- **SSE module**: Server-Sent Events (SSE) client.
- **Markdown module**: Markdown to HTML renderer.
- **Diff module**: unified and context diff generation.
- **VCS module**: version control system utilities.
- **ANSI module**: ANSI terminal styling with automatic color detection.
- `__version__` attribute added to all modules for cross-module compatibility checks.
- `ty` type checker configuration in `pyproject.toml`.
- CI workflow for compatibility testing across Python 3.10–3.13.

### Fixed

- Async client body reading race condition in HTTP client.
- Type errors across multiple modules detected by `ty` type checker.

### Changed

- Aligned terminal color detection logic across prompt, structlog, and ansi modules.
- Replaced `httpbin.org` with local test server for reliable HTTP correctness tests.

### Removed

- `typing_extensions` dependency from validate module.
