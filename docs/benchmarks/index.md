# Benchmarks — Overview

Every module that ships with a reference comparison is benchmarked on every release. Numbers live in the generated **benchmark dashboard** on `gh-pages`; these markdown pages are the stable prose companion (methodology, test sizes, how to reproduce).

> **Live dashboard:** [Benchmark report on gh-pages](https://oaklight.github.io/zerodep/dev/bench/) — per-module tables, bar charts, sparklines, and [history](https://oaklight.github.io/zerodep/dev/bench/history.html) (powered by `dev/bench/data.js`, pruned to ~100 entries per benchmark, archive at `dev/bench/data-archive.js`).
>
> Data updates on every `release: published` and on manual `workflow_dispatch`.

## How this section is organized

- Each module's benchmark page (`benchmarks/<module>.md`) contains the test sizes, the exact reference library (and pin), the hand-audited summary table at time of writing, and an iframe of its live `dev/bench/modules/<module>.html` report.
- The **pairing key** for every benchmark is `pairing_id` (`{module}:{operation}:{param}`) where present, otherwise the legacy heuristic (`_pairing_key` + `_param_suffix`). Renames are tracked in `_scripts/benchmark_aliases.yaml` so history survives directory/class/method renames.

## All benchmarked modules

| Module | Reference | Has benchmark docs | Reference lib |
|---|---|---|---|
| a2a | benchmarks/a2a.md | ✓ | a2a-protocol |
| acp | benchmarks/acp.md | ✓ | acp (ref) |
| aes | benchmarks/aes.md | ✓ | PyCryptodome |
| aiosqlite | benchmarks/aiosqlite.md | ✓ | aiosqlite |
| cache | benchmarks/cache.md | ✓ | cachetools |
| cdp | benchmarks/cdp.md | ✓ | — (standalone) |
| config | benchmarks/config.md | ✓ | python-decouple |
| diff | benchmarks/diff.md | ✓ | unidiff |
| dotenv | benchmarks/dotenv.md | ✓ | python-dotenv |
| frontmatter | benchmarks/frontmatter.md | ✓ | python-frontmatter |
| httpclient | benchmarks/httpclient.md | ✓ | httpx |
| httpserver | benchmarks/httpserver.md | ✓ | flask/microdot/bottle |
| jsonrpc | benchmarks/jsonrpc.md | ✓ | jsonrpcserver |
| jsonschema | benchmarks/jsonschema.md | ✓ | jsonschema / allof-merge |
| jsonx | benchmarks/jsonx.md | ✓ | commentjson / ndjson / jsonlines |
| jwt | benchmarks/jwt.md | ✓ | PyJWT |
| llmstxt | benchmarks/llmstxt.md | ✓ | — (standalone) |
| markdown | benchmarks/markdown.md | ✓ | mistune |
| mcp | benchmarks/mcp.md | ✓ | mcp SDK |
| multipart | benchmarks/multipart.md | ✓ | python-multipart |
| persistdict | benchmarks/persistdict.md | ✓ | shelve / sqlitedict |
| png | benchmarks/png.md | ✓ | Pillow |
| profiler | benchmarks/profiler.md | ✓ | pyinstrument / yappi |
| protobuf | benchmarks/protobuf.md | ✓ | protobuf (google) |
| ptyx | benchmarks/ptyx.md | ✓ | ptyprocess |
| qr | benchmarks/qr.md | ✓ | qrcode |
| ratelimit | benchmarks/ratelimit.md | ✓ | limits |
| readability | benchmarks/readability.md | ✓ | readability-lxml / Mozilla JS |
| retry | benchmarks/retry.md | ✓ | tenacity |
| runner | benchmarks/runner.md | ✓ | sh |
| s3 | benchmarks/s3.md | ✓ | boto3 / minio |
| scheduler | benchmarks/scheduler.md | ✓ | APScheduler / croniter |
| search | benchmarks/sparse_search.md | ✓ | rank-bm25 |
| semantic_search | benchmarks/semantic_search.md | ✓ | faiss-cpu / hnswlib |
| semver | benchmarks/semver.md | ✓ | packaging |
| soup | benchmarks/soup.md | ✓ | beautifulsoup4 |
| sse | benchmarks/sse.md | ✓ | httpx-sse |
| structlog | benchmarks/structlog.md | ✓ | structlog |
| tabulate | benchmarks/tabulate.md | ✓ | tabulate |
| toon | benchmarks/toon.md | ✓ | toon-format (pinned git commit) |
| useragent | benchmarks/useragent.md | ✓ | ua-generator |
| validate | benchmarks/validate.md | ✓ | pydantic |
| websocket | benchmarks/websocket.md | ✓ | websockets |
| xml | benchmarks/xml.md | ✓ | xmltodict |
| yaml | benchmarks/yaml.md | ✓ | PyYAML |

Placeholder modules (no benchmark, intentional): ansi, depdetect, filelock, prompt, skills, synctex, vcs.

## Reproducing locally

```bash
pip install -e ".[dev]"
make benchmark              # all modules
make benchmark-<module>     # single module, e.g. make benchmark-yaml
# Raw JSON for a custom report:
pytest --benchmark-only --benchmark-json=benchmark-results.json
python _scripts/generate_bench_report.py benchmark-results.json bench-output/index.html
```
