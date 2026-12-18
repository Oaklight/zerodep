# E2 proof-of-concept contract: httpserver vs. flask (GET /text)

Status: proof-of-concept adapter, not a publishable E2 result. Demonstrates
the adapter pattern the frozen `_scripts/experiments/e2/` protocol uses
(predeclared contract, fairness held constant before timing, honest
non-comparability notes) applied to one module (`httpserver`) that the
existing E2 scaffolding does not cover. It does not attempt to satisfy the
frozen protocol's isolation/host-gating/three-independent-round requirements
in `_scripts/experiments/e2/reference_protocol.md` — this runs locally,
unshielded, as a template only.

## Why this operation

E1 (`_scripts/experiments/e1_remaining/REPORT.md`, row for `httpserver`)
found `TestGetText` discrepant: zerodep returns `Content-Type: text/plain`
for a handler that returns a bare string; the reference WSGI frameworks
default to `text/html` for the same return value. A performance comparison
that leaves this unaddressed is confounded — content negotiation /
header-serialization cost differs between `text/plain` and `text/html`
responses in some frameworks' default header sets, and more importantly a
reader cannot tell whether a ratio reflects "lifecycle cost" or "answering a
different question." This contract's first job is to remove that confound
or, if it can't be removed, report it explicitly per the fairness rule.

## Reference selection

Three references exist in `httpserver/test_httpserver_benchmark.py`: flask,
microdot, bottle. This PoC uses **flask** only (one reference, to keep the
PoC bounded per the task's "focused, not a broad benchmark" instruction).
microdot/bottle are left for a follow-up if this template is extended.

## Lifecycle stages measured

One synchronous GET request at a time, stdlib `http.client` on the client
side (no zerodep/flask-side client library, to avoid asymmetric client
overhead):

1. `connect` — TCP connect to the server (one-shot variant: new connection
   per request; persistent variant: one connection reused for N requests,
   warmed with 1 untimed request first).
2. `send` — write the GET request line/headers.
3. `recv` — read status line, headers, and full body.
4. `close` — closed explicitly in the one-shot variant; left open (not
   timed) in the persistent variant until the final request.

Timed region per request: `connect` (one-shot only) + `send` + `recv`.
`close` is not timed (matches existing e2/e2_cpu HTTP contract: "time
awaited request+read", not connection teardown).

## Fairness requirements (held constant across both sides)

- **Content-Type pinned explicitly on both sides** to `text/plain` — the
  zerodep route already defaults there; the flask route is forced with
  `flask.Response("Hello, World!", mimetype="text/plain")` instead of
  flask's default bare-string-returns-text/html behavior. This directly
  neutralizes the E1 discrepancy instead of inheriting it into a timing
  comparison.
- Identical response body bytes (`b"Hello, World!"`) and identical request
  (`GET /text HTTP/1.1`, no extra headers beyond what `http.client` sends by
  default) on both sides.
- Same client code object timing both sides (no separate zerodep-tuned vs.
  flask-tuned client).
- Same host, same process priority, same number of warm-up requests (1,
  persistent variant only), same request count per round (200, first 20
  discarded as warm-up per side — the discard is to reduce first-request
  JIT/import-caching noise, not to cherry-pick favorable samples; the raw
  series including the discarded ones is retained in the output).
- Both servers run single-process, single-thread-accept (zerodep: asyncio
  event loop via `asyncio.start_server`; flask: `werkzeug.serving.make_server`
  default, which is single-threaded unless `threaded=True` — left at
  default to match "no extra concurrency tuning on either side").

## Predeclared as NOT comparable (reported, not hidden)

- **Concurrency model**: zerodep's server is asyncio-coroutine-based;
  flask's dev server (werkzeug) is a blocking WSGI server. This PoC only
  measures one-request-at-a-time latency, where that difference mostly
  doesn't engage — it does NOT claim anything about concurrent throughput.
  (`TestConcurrentGet` in the existing benchmark suite exercises that axis;
  out of scope here.)
- **Middleware/routing stack depth**: flask has URL rule matching, WSGI
  environ translation, Werkzeug's pre-request/post-request hook machinery;
  zerodep's router is a flat dict/regex match with no middleware chain. Any
  timing difference includes this structural difference, not just raw
  socket/IO cost — this PoC does not attempt to isolate "routing cost" from
  "IO cost" as separate sub-stages.
- **No host isolation/idle-gating**: unlike `_scripts/experiments/e2_cpu/cpu_gate.py`,
  this PoC does not check CPU idleness, pin frequency/governor, or require
  quiet-host samples. It ran on a shared, unisolated local machine. Absolute
  numbers are not trustworthy to more than roughly their order of magnitude;
  only the fact that a working fairness-controlled adapter exists, and its
  rough qualitative shape, should be taken from this.
- **Single round, not three independent rounds**: the frozen E2 protocol
  requires three independent rounds with fresh worker processes per round.
  This PoC ran once. No ratio-of-means claim here should be read as a
  verdict in the `verdict_changes.csv` sense.

## Output schema

`results.json`: one object per `{side: zerodep|flask, variant: oneshot|persistent}`
with `n`, `warmup_discarded`, `raw_seconds` (full timed series), `mean_seconds`,
`median_seconds`, `stdev_seconds`. `results.csv`: flattened version of the same.
