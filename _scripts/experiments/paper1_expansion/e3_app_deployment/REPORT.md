# E3 application-deployment extension: container image and standalone binary

**Scope.** One focused representative application (the CrossPoint Reader font-manifest
command, reusing the entry point, pins and before/after substitution protocol already
established in `_scripts/experiments/e3/application.py` and `README.md`). This is a
narrow add-on to that existing A/B measurement, not a new or broader packaging
benchmark. **Library distribution (PyPI) is out of scope here** — it is already
well-served and already measured by E3's fresh-install byte counts
(`_scripts/experiments/e3/README.md`, "Fresh installation results": −2,806,304 bytes,
−1 distribution). This extension covers only the two *application-deployment* forms
the author's design motivation names: a **Docker image** and a **standalone binary**.
Not attempted: a full packaging-format survey (deb, AppImage, Flatpak, etc.) — that
would be the broad benchmark this task explicitly says to avoid.

**Pins.** Consumer `282514f755421d4b07676a922eaf1a934f39012d`, library (vendored YAML)
`59053f151dc4da376a61d089ff600407fa094350` — the same two revisions used by the
existing `application.py` A/B trial. "Before" = CLI + `pyyaml==6.0.3` wheel. "After" =
same CLI with the one parser import changed to the vendored `yaml/yaml.py` blob at the
pinned library revision, no PyPI dependency. Both arms verified to produce byte-identical
`manifest.json` output (see Correctness check below) before any size/time number was
trusted.

**Host.** Linux 6.18.66-1-lts x86_64, Docker 29.10.1 (client 29.10.2), base image
`python:3.14-slim` (Python 3.14.11) for both arms, measured 2026-12-18.

## 1. Container image size

| | Size |
|---|---|
| `crosspoint-manifest:before` (pip-installed PyYAML 6.0.3) | 157 MB |
| `crosspoint-manifest:after` (vendored, stdlib-only) | 145 MB |
| Delta | **−12 MB (−7.6%)** |

Layer-level attribution (`docker history`, both images share an identical 53.9 MB
Python-build-from-source base layer and a 12 MB `ca-certificates`/`tzdata` layer — the
*base image* dominates total size in both arms):

- **Packaging-tool overhead**: 0 — no packaging tool beyond `docker build` itself; both
  images use plain `COPY`, no multi-stage build or compression tooling compared here.
- **Python-runtime footprint**: identical in both arms (same `python:3.14-slim` base,
  65.9 MB of shared layers) — this is not where the delta comes from.
- **Dependency footprint (the actual −12 MB)**: the `before` image's
  `RUN pip install pyyaml==6.0.3` layer is exactly 12.4 MB. The `after` image has no
  equivalent layer; its application payload (`scripts/`, `lib/`, `fonts/`) is 64 KB,
  negligible against the base.
- **Native-system-library footprint**: PyYAML's wheel bundles a compiled extension
  (`yaml/_yaml.cpython-314-x86_64-linux-gnu.so`, part of the 3.1 MB `site-packages/yaml`
  tree). `readelf -d` shows it depends only on `libpthread.so.0` and `libc.so.6`, both
  already present in the base image — so PyYAML does not add a *distinct* native-library
  footprint here beyond the 12.4 MB wheel itself; the vendored pure-Python module adds
  none. This may not generalize to reference libraries with real external C-library
  dependencies (e.g. libxml2-backed parsers).

**Interpretation.** The size reduction here is real but almost entirely attributable to
one base image being ~66 MB of shared Python runtime either way — on a slimmer or
distroless base the relative savings from dropping one small pure-Python dependency
would look different (larger % for a small base, near-zero absolute for a large one).
This is a single data point for one small dependency, not a general claim about
container size.

## 2. Standalone binary size (PyInstaller 6.22.3, `--onefile`)

| | Size |
|---|---|
| `manifest-before` (bundles PyYAML + its `_yaml.so`) | 10,665,312 bytes (10.2 MB) |
| `manifest-after` (vendored, stdlib-only) | 9,853,760 bytes (9.4 MB) |
| Delta | **−811,552 bytes (−7.6%)** |

Both binaries bundle a full embedded CPython 3.14 interpreter (the dominant component
of both file sizes, ~9 MB either way) — PyInstaller's runtime floor, not something
either arm controls. The measured delta is attributable to `before` additionally
bundling PyYAML's pure-Python package files and its compiled `_yaml.so` extension;
`after` has no third-party payload at all. As with the container image, the relative
saving is small against a runtime floor that dominates both numbers.

**Correctness check.** Both binaries were run against the identical synthetic
`.cpfont` fixture used by `application.py`; outputs are byte-identical
(`diff` clean) and both exit 0.

## 3. Cold-start timing — measured, but inconclusive at this trial count

Ten independent `docker run --rm` invocations per arm (process creation included,
this machine, no CPU-idleness gate — **not** an E2-grade measurement):

| | median | min | max |
|---|---|---|---|
| before | 0.580 s | 0.491 s | 1.627 s |
| after | 1.044 s | 0.778 s | 1.873 s |

The distribution is bimodal in both arms (~0.5–0.6 s vs ~1.5–1.9 s clusters), which
looks like host container-runtime scheduling noise, not a signal attributable to either
arm — `docker run` end-to-end time was not a clean enough instrument here to draw a
conclusion from 10 runs.

To get a cleaner signal, module-import time alone was measured in-container
(`python -I -c "import yaml"` vs `import vendored_yaml`, 5 runs each, same images):

| | runs (s) | 
|---|---|
| before (`import yaml`, PyYAML+libyaml C ext) | 0.078, 0.084, 0.110, 0.095, 0.129 |
| after (`import vendored_yaml`, pure-Python, stdlib-only) | 0.164, 0.180, 0.179, 0.195, 0.218 |

Standalone-binary cold start (10 runs each, local filesystem, no container):
before median 0.894 s (0.590–1.855 s), after median 1.180 s (0.667–1.521 s) — same
high-variance pattern, but the direction is consistent with the cleaner import-time
numbers above.

**Honest conclusion.** At this sample size, the vendored stdlib-only module's import
is reproducibly *slower* to import than PyPI PyYAML in every trial, not faster. This
is a real, measured result — not noise at the import-time granularity — and it runs
counter to any assumption that single-file+stdlib implies a cold-start win. The likely
cause (not verified further here, would need profiling to confirm) is that PyYAML's
`__init__` does less eager work at import and/or dispatches into its compiled extension
quickly, while the ~1,200-line vendored module does more top-level Python execution
(e.g., regex compilation) at import time. This should be reported as a genuine,
unresolved caveat, not smoothed over: the packaging-complexity/size motivation and the
cold-start/runtime-performance question are separate axes, and this one data point
shows them pulling in opposite directions for this module. E1 (behavioral equivalence)
and E2 (fair-reference performance) are the right places to check whether this
generalizes — this E3 extension does not attempt that; it only flags it.

## 4. What this does and does not establish

- Establishes, for this one representative application and this one dependency
  (PyYAML): a real, modest container-image and standalone-binary size reduction from
  dropping the PyPI dependency in favor of the vendored stdlib-only module, with the
  size delta cleanly attributable to the dropped dependency's own footprint rather than
  the shared runtime base.
- Does **not** establish that this generalizes to other modules, other reference
  libraries (especially ones with real external native-library dependencies), other
  base images, or other packaging formats.
- Does **not** show a cold-start or runtime-performance win — the opposite direction
  was observed at import-time granularity for this module, and should be flagged as a
  caveat in Discussion/Threats, not omitted.
- Confirms the library-vs-application distinction asked for: this says nothing about
  library distribution via PyPI (already fine, already measured elsewhere in E3) — it
  is specific to packaging a complete application for container or standalone
  deployment.

## Reproduction

```
D=_scripts/experiments/paper1_expansion/e3_app_deployment
# Images already built locally as crosspoint-manifest:before / :after.
docker images crosspoint-manifest
docker history crosspoint-manifest:before --no-trunc
docker history crosspoint-manifest:after --no-trunc
# Standalone binaries at $D/stage-{before,after}/dist/manifest-{before,after}
# Built with: $D/pyinstaller-venv/bin/pyinstaller (PyInstaller 6.22.3)
```

Staged app trees (`stage-before/`, `stage-after/`), their `Dockerfile`s, and the
PyInstaller venv/build artifacts are left in place under this directory for review;
nothing was committed.
