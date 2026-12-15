# semantic_search 性能测试

zerodep semantic_search 与 [`faiss-cpu`](https://pypi.org/project/faiss-cpu/) 和 [`hnswlib`](https://pypi.org/project/hnswlib/) 的向量检索性能对比。

!!! info "测试环境"
    - **CPU:** x86_64 Linux
    - **Python:** 3.12
    - **工具:** pytest-benchmark 5.2.3（报告均值）
    - **对比库:** faiss-cpu、hnswlib、numpy
    - **最后更新:** 2026-12-14

## 实现对比

| 实现 | 文件/包 | 说明 |
|------|---------|------|
| **zerodep** | `semantic_search.py` | 仅标准库的稠密向量检索引擎（Flat / IVF / LSH 索引，支持 SQ8 量化） |
| **faiss** | *（参考库）* | Meta 的向量相似度搜索库（`IndexFlatL2`） |
| **hnswlib** | *（参考库）* | HNSW 近似最近邻库 |

## 测试场景

测试数据为确定性随机向量：小规模为 500 条 64 维向量，中规模为 2000 条 128 维向量，另有 10 条查询向量。

### 性能基准

| 测试类 / 用例 | 说明 |
|--------------|------|
| `TestFlatSearchPerformance::test_our_flat` | zerodep Flat 索引搜索 500 条文档，top-10 |
| `TestFlatSearchPerformance::test_faiss_flat` | faiss `IndexFlatL2` 搜索 500 条文档，top-10 |
| `TestIVFSearchPerformance::test_our_ivf` | zerodep IVF 索引（16 个聚类，nprobe=4）搜索 2000 条文档，top-10 |
| `TestBuildPerformance::test_ivf_build_500` | zerodep 在 500 条 64 维文档上构建 IVF 索引 |
| `TestHNSWSearchPerformance::test_our_ivf` | zerodep IVF 搜索 2000 条文档，top-10 |
| `TestHNSWSearchPerformance::test_hnswlib_hnsw` | hnswlib HNSW（ef_search=50）搜索 2000 条文档，top-10 |
| `TestHNSWBuildPerformance::test_our_ivf_build` | zerodep 在 2000 条 128 维文档上构建 IVF 索引 |
| `TestHNSWBuildPerformance::test_hnswlib_build` | hnswlib 在 2000 条 128 维文档上构建 HNSW 索引（ef_construction=200，M=16） |

### 正确性 / 召回率校验（非基准）

同一测试文件还包含以下断言式校验，用于保证基准对比的公平性：

| 测试类 | 说明 |
|--------|------|
| `TestFlatSearchCorrectness::test_ordering_matches_faiss` | zerodep Flat 搜索结果排序与 faiss `IndexFlatL2` 完全一致 |
| `TestIVFRecall::test_recall_at_10` | IVF 索引相对暴力搜索的 recall@10 |
| `TestLSHRecall::test_recall_at_10` | LSH 索引相对暴力搜索的 recall@10 |
| `TestQuantizationAccuracy::test_sq8_recall` | SQ8 量化相对全精度索引的 recall@10 |
| `TestHNSWRecall` | IVF / LSH 与 hnswlib HNSW 的 recall 对比 |

## 自行运行

```bash
pip install pytest pytest-benchmark faiss-cpu hnswlib numpy
pytest semantic_search/test_semantic_search_benchmark.py --benchmark-only -v
```

---

## 最新 CI 结果

<iframe loading="lazy" title="Benchmark: semantic_search"
  src="https://oaklight.github.io/zerodep/dev/bench/modules/semantic_search.html"
  width="100%" height="600" frameborder="0"
  style="border: 1px solid #dee2e6; border-radius: 8px;">
</iframe>

> 每次发版时通过 [Benchmark CI](https://github.com/Oaklight/zerodep/actions/workflows/benchmark.yml) 自动更新。
