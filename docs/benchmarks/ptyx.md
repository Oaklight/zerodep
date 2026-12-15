# ptyx 性能测试

zerodep ptyx 与 [`ptyprocess`](https://pypi.org/project/ptyprocess/) 的伪终端操作性能对比（POSIX）。

!!! info "测试环境"
    - **CPU:** x86_64 Linux
    - **Python:** 3.12
    - **工具:** pytest-benchmark 5.2.3（报告均值）
    - **对比库:** ptyprocess 0.7.0
    - **最后更新:** 2026-12-14

## 实现对比

| 实现 | 文件/包 | 说明 |
|------|---------|------|
| **zerodep** | `ptyx.py` | 仅标准库的异步伪终端封装（`asyncio`） |
| **ptyprocess** | *（参考库）* | 常用的 POSIX 伪终端库（同步 API） |

注意：ConPTY 后端（Windows）暂无对应测试行——基准测试工作流运行在 ubuntu-latest，
其参考库 `pywinpty` 仅支持 Windows。`bench-ptyx` extra 仍固定 `pywinpty` 版本，供未来的 Windows 任务使用。

## 测试场景

| 测试类 / 用例 | 说明 |
|--------------|------|
| `TestSpawnTeardown::test_ptyx` / `test_ptyprocess` | 启动子进程（`python -c pass`）、排空终端输出、关闭并回收 |
| `TestEchoRoundTrip::test_ptyx` / `test_ptyprocess` | 写入一行输入、读取子进程的回显回复、关闭 |
| `TestBulkOutput::test_ptyx` / `test_ptyprocess` | 子进程向终端写入 32 KiB 数据，测量传输吞吐 |

所有用例都使用带超时的排空逻辑，子进程不输出时会使该测试行失败而不是挂起整个任务。

## 自行运行

```bash
pip install pytest pytest-benchmark ptyprocess
pytest ptyx/test_ptyx_benchmark.py --benchmark-only -v
```

仅支持 POSIX 平台；Windows 上该基准测试会被跳过。

---

## 最新 CI 结果

<iframe loading="lazy" title="Benchmark: ptyx"
  src="https://oaklight.github.io/zerodep/dev/bench/modules/ptyx.html"
  width="100%" height="600" frameborder="0"
  style="border: 1px solid #dee2e6; border-radius: 8px;">
</iframe>

> 每次发版时通过 [Benchmark CI](https://github.com/Oaklight/zerodep/actions/workflows/benchmark.yml) 自动更新。
