# Targeted before/after performance measurements (Workstream B)

**Evidence caveat:** these are single-run smoke measurements on a noisy shared host. They are **not reliable performance evidence** and are not a benchmark comparison claim. They were collected only as a sanity check that the correctness fixes did not cause an obvious regression, and they are not mixed with historical E1-E3 records. Do not cite these timings as performance conclusions.

Run environment: ts-build02, Python 3.12.16, pytest-benchmark, exact module revisions listed below. Each command used `--benchmark-only --benchmark-min-rounds=5 --benchmark-max-time=0.3` on the same six representative cases:

```
~/miniforge3/envs/zerodep/bin/python -m pytest --benchmark-only -q \
  aes/test_aes_benchmark.py::TestEcbDecryptSmall::test_pure_python \
  aes/test_aes_benchmark.py::TestCbcDecryptSmall::test_pure_python \
  protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_zerodep_medium \
  jsonschema/test_jsonschema_benchmark.py::TestBenchValidateMedium::test_ours \
  httpclient/test_httpclient_benchmark.py::TestAsyncGet::test_zerodep \
  png/test_png_benchmark.py::TestDecodeMediumRGB::test_zerodep \
  --benchmark-min-rounds=5 --benchmark-max-time=0.3
```

Before/after measurements recorded earlier were single-run checks; raw benchmark artifacts remain external/unverified and are not committed evidence. Baseline (`master 1b01f5b`, clean archive at ts-build02 `~/projects/high-risk-baseline`): all six cases passed. Fixed tree (`fix/high-risk-correctness-audit`, `~/projects/high-risk-correctness-audit`): all six cases passed. Representative single-run mean times (µs), unverified: AES pure ECB/CBC decrypt ~108 → ~108; protobuf decode ~41.2 → ~41.5; jsonschema validate ~23.8 → ~23.7; httpclient async GET ~1,998 → ~1,711 (network noise); PNG decode ~35.0 → ~25.3 (host noise). These numbers fluctuate and are not treated as reliable evidence of improvement or regression.

Before/after correctness evidence is recorded in `audit/HIGH_RISK_CORRECTNESS_AUDIT.md` and `audit/DEFECT_REGISTER.md`: clean baseline full high-risk suite 4166 passed / 2 skipped; focused final regressions baseline 64 failed / 16 passed, fixed 80 passed; full fixed high-risk suite 4237 passed / 2 skipped (before two final focused trailer tests). No production change targets performance.
