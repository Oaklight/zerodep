# 性能测试总览

每个带对标库的模块都会在每次发版时跑基准测试。数据沉淀在 **gh-pages 的基准看板**；本文档中的 markdown 页面是稳定的文字说明（测试方法、数据规模、复现方式）。

> **在线看板：** [Benchmark 报告（gh-pages）](https://oaklight.github.io/zerodep/dev/bench/) — 按模块的对比表、柱状图、sparkline，以及[历史趋势](https://oaklight.github.io/zerodep/dev/bench/history.html)（数据来自 `dev/bench/data.js`，按基准键保留 100 条，其余归档至 `dev/bench/data-archive.js`）。
>
> 每次 `release: published` 与手动 `workflow_dispatch` 都会更新。

## 本节组织方式

- 每个模块的基准页（`benchmarks/<module>.md`）记录测试规模、参考库及其 pin、当时的手工复核表，以及对 `dev/bench/modules/<module>.html` 实时报告的 iframe。
- **配对键**为 `pairing_id`（`{module}:{operation}:{param}`，如存在），否则回退到旧启发式（`_pairing_key` + `_param_suffix`）。目录/类/方法/参数的重命名记录在 `_scripts/benchmark_aliases.yaml`，历史因此不孤立。

## 已覆盖的模块

| 模块 | 文档 | 参考库 |
|---|---|---|
| a2a | benchmarks/a2a.md | a2a-protocol |
| acp | benchmarks/acp.md | acp (ref) |
| aes | benchmarks/aes.md | PyCryptodome |
| aiosqlite | benchmarks/aiosqlite.md | aiosqlite |
| cache | benchmarks/cache.md | cachetools |
| cdp | benchmarks/cdp.md | —（独立基准） |
| config | benchmarks/config.md | python-decouple |
| diff | benchmarks/diff.md | unidiff |
| dotenv | benchmarks/dotenv.md | python-dotenv |
| frontmatter | benchmarks/frontmatter.md | python-frontmatter |
| httpclient | benchmarks/httpclient.md | httpx |
| httpserver | benchmarks/httpserver.md | flask/microdot/bottle |
| jsonrpc | benchmarks/jsonrpc.md | jsonrpcserver |
| jsonschema | benchmarks/jsonschema.md | jsonschema |
| jsonx | benchmarks/jsonx.md | commentjson / ndjson / jsonlines |
| jwt | benchmarks/jwt.md | PyJWT |
| llmstxt | benchmarks/llmstxt.md | —（独立） |
| markdown | benchmarks/markdown.md | mistune |
| mcp | benchmarks/mcp.md | mcp SDK |
| multipart | benchmarks/multipart.md | python-multipart |
| persistdict | benchmarks/persistdict.md | shelve / sqlitedict |
| png | benchmarks/png.md | Pillow |
| profiler | benchmarks/profiler.md | pyinstrument / yappi |
| protobuf | benchmarks/protobuf.md | protobuf |
| ptyx | benchmarks/ptyx.md | ptyprocess |
| qr | benchmarks/qr.md | qrcode |
| ratelimit | benchmarks/ratelimit.md | limits |
| readability | benchmarks/readability.md | readability-lxml / Mozilla JS |
| retry | benchmarks/retry.md | tenacity |
| runner | benchmarks/runner.md | sh |
| s3 | benchmarks/s3.md | boto3 / minio |
| scheduler | benchmarks/scheduler.md | APScheduler / croniter |
| search | benchmarks/sparse_search.md | rank-bm25 |
| semantic_search | benchmarks/semantic_search.md | faiss-cpu / hnswlib |
| semver | benchmarks/semver.md | packaging |
| soup | benchmarks/soup.md | beautifulsoup4 |
| sse | benchmarks/sse.md | httpx-sse |
| structlog | benchmarks/structlog.md | structlog |
| tabulate | benchmarks/tabulate.md | tabulate |
| toon | benchmarks/toon.md | toon-format（pin 的 git commit） |
| useragent | benchmarks/useragent.md | ua-generator |
| validate | benchmarks/validate.md | pydantic |
| websocket | benchmarks/websocket.md | websockets |
| xml | benchmarks/xml.md | xmltodict |
| yaml | benchmarks/yaml.md | PyYAML |

占位模块（无基准，设计如此）：ansi、depdetect、filelock、prompt、skills、synctex、vcs。

## 本地复现

```bash
pip install -e ".[dev]"
make benchmark              # 全量
make benchmark-<module>     # 单模块，如 make benchmark-yaml
```
