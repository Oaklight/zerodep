# ptyx Benchmark

Apple-to-apple performance comparison between zerodep ptyx and [`ptyprocess`](https://pypi.org/project/ptyprocess/) (POSIX).

!!! info "Test Environment"
    - **CPU:** x86_64 Linux
    - **Python:** 3.12
    - **Tool:** pytest-benchmark 5.2.3 (mean values reported)
    - **Reference:** ptyprocess 0.7.0
    - **Last Updated:** 2026-12-14

The benchmark runs on POSIX only; `ptyprocess` is the POSIX reference. The `bench-ptyx` extra additionally pins `pywinpty==3.1.2` on Windows for a future ConPTY comparison.

## Implementations

| Implementation | File/Package | Description |
|----------------|--------------|-------------|
| **zerodep** | `ptyx.py` | stdlib-only async pseudo-terminal transport (POSIX PTY / Windows ConPTY) |
| **ptyprocess** | *(reference)* | POSIX pseudo-terminal spawn and control |

## Tests Performed

| Test | Description |
|------|-------------|
| Spawn & Teardown | Spawn `python -c "pass"` on a pseudo-terminal, drain output, tear down |
| Echo Round-Trip | Spawn a child that echoes one line, write `ping`, read the reply, close |
| Bulk Output (32 KB) | Spawn a child that writes 32 KB to the terminal, drain the full output |

Each test is measured for both zerodep (`PtyProcess`) and the reference, using the same child commands and environment.

## Run It Yourself

```bash
pip install pytest pytest-benchmark ptyprocess
pytest ptyx/test_ptyx_benchmark.py --benchmark-only -v
```

---

## Latest CI Results

<iframe loading="lazy" title="Benchmark: ptyx"
  src="https://oaklight.github.io/zerodep/dev/bench/modules/ptyx.html"
  width="100%" height="600" frameborder="0"
  style="border: 1px solid #dee2e6; border-radius: 8px;">
</iframe>

> Updated automatically on each release via [Benchmark CI](https://github.com/Oaklight/zerodep/actions/workflows/benchmark.yml).
