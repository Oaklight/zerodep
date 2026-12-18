# E2 proof-of-concept report: httpserver vs. flask (GET /text)

See `CONTRACT.md` for the full fairness contract. Summary: this is a
**working proof-of-concept**, run once, locally, unisolated — not a
publishable E2 result, and not a replacement for the frozen
`_scripts/experiments/e2/` protocol. It demonstrates that a fairness-first
E2 adapter can be built for `httpserver`, addresses the specific E1
content-type discrepancy by pinning `Content-Type` on both sides before
timing, and reports real measured numbers with their caveats.

## What was measured

GET `/text` against a zerodep httpserver instance and a flask (werkzeug dev
server) instance, both serving the literal body `Hello, World!`. Two client
variants: `oneshot` (new TCP connection per request) and `persistent` (one
reused connection, 1 untimed warm-up request). 200 timed requests per
side/variant, 20 untimed warm-up requests discarded beforehand on top of
that. stdlib `http.client` used identically on both sides. Single run, no
CPU idle-gating, shared local machine — see CONTRACT.md's "predeclared NOT
comparable" section.

## Content-type fairness outcome

| side | variant | content-type observed |
|---|---|---|
| zerodep | both | `text/plain` |
| flask | both | `text/plain; charset=utf-8` |

The media type (`text/plain`) is now pinned and matches on both sides,
directly resolving the E1 discrepancy (previously zerodep `text/plain` vs.
flask default `text/html`). One residual, **not fully eliminable**
difference remains: flask's `Response(..., mimetype="text/plain")`
automatically appends `; charset=utf-8` — this is werkzeug's own default
behavior for text mimetypes, not something the test code added, and
removing it would require overriding werkzeug internals rather than normal
application code. Reported here rather than hidden. Both sides returned
status 200 and the exact same body bytes (`body_matched_contract: true` for
every cell).

## Real measured results (single run, 200 timed requests per cell)

| side | variant | mean | median | stdev |
|---|---|---|---|---|
| zerodep | oneshot | 614.6 us | 600.0 us | see `results.json` |
| zerodep | persistent | 277.6 us | 266.4 us | see `results.json` |
| flask | oneshot | 792.4 us | 774.4 us | see `results.json` |
| flask | persistent | 697.1 us | 673.9 us | see `results.json` |

Ratio of means (zerodep/flask), informal, single-round only:
- oneshot: 614.6/792.4 ≈ **0.78** (zerodep faster in this one local run)
- persistent: 277.6/697.1 ≈ **0.40** (zerodep faster in this one local run)

Full raw per-request timing series for all four cells are in `results.json`
(`raw_seconds` arrays); flattened summary in `results.csv`.

## Caveats (do not cite these ratios as an E2 verdict)

- **Single round, single process pair, one local machine, no idle-gating.**
  The frozen E2 protocol (`_scripts/experiments/e2/reference_protocol.md`)
  requires three independent rounds with fresh worker processes, a CPU
  idle gate, frequency/thermal evidence, and checksum-verified fixtures
  before any ratio is treated as a result. None of that ran here.
- **werkzeug dev server is explicitly not a production WSGI server** —
  flask's own docs warn against it. A production WSGI server (gunicorn,
  uwsgi) under a production worker model would likely show different
  numbers. This PoC used the dev server because that's what the existing
  `httpserver/test_httpserver_benchmark.py` benchmark suite already uses for
  flask, to stay consistent with the existing comparison rather than
  introduce a new uncontrolled variable.
- **Concurrency model difference is real and unmeasured here** — this only
  tested one-request-at-a-time latency. It says nothing about concurrent
  throughput, where zerodep's asyncio model and flask's default
  single-threaded dev server would behave very differently (and where the
  existing `TestConcurrentGet` benchmarks already partially cover that
  axis, separately, without a fairness contract).
- **Only one reference (flask) of three available** (microdot, bottle also
  benchmarked elsewhere) — extending this adapter pattern to those two is
  the natural next step if this template is reused, not done here to keep
  this PoC focused.
- Numbers are from one interactive run on a shared development machine and
  will vary run-to-run; treat the ~us-scale absolute values and the two
  ratios above as illustrative of the method, not as reportable results.

## Files in this directory

- `CONTRACT.md` — the fairness contract (read first).
- `adapter.py` — the runnable adapter; `python -I adapter.py` from repo root
  reproduces `results.json`/`results.csv` (non-deterministic timing, same
  method).
- `results.json`, `results.csv` — real captured output from the run
  described above.
- `REPORT.md` — this file.

All files here are new, uncommitted, under
`_scripts/experiments/paper1_expansion/e2_httpserver/`. `httpserver.py` and
flask were not modified; only the in-memory route handlers registered by
this script's own app instances were written to set `Content-Type`
explicitly.
