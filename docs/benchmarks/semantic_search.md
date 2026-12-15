# Semantic Search Benchmark

Apple-to-apple performance comparison between zerodep semantic_search and [`faiss-cpu`](https://pypi.org/project/faiss-cpu/) / [`hnswlib`](https://pypi.org/project/hnswlib/) (HNSW), with [`numpy`](https://pypi.org/project/numpy/) for the reference data handling.

!!! info "Test Environment"
    - **CPU:** x86_64 Linux
    - **Python:** 3.12
    - **Tool:** pytest-benchmark 5.2.3 (mean values reported)
    - **References:** faiss-cpu, hnswlib, numpy (see the `bench-semantic_search` extra)
    - **Last Updated:** 2026-12-14

## Implementations

| Implementation | File/Package | Description |
|----------------|--------------|-------------|
| **zerodep** | `semantic_search.py` | stdlib-only dense vector search with Flat, IVF, and LSH indices, SQ8 quantization, and RRF/MMR fusion |
| **faiss-cpu** | *(reference)* | Facebook AI Similarity Search, `IndexFlatL2` |
| **hnswlib** | *(reference)* | HNSW approximate nearest neighbor index |

## Tests Performed

Synthetic Gaussian vectors (seed fixed): 500 vectors of dim 64 (small) and 2000 vectors of dim 128 (medium).

| Test | Description |
|------|-------------|
| Flat ordering vs faiss | Zerodep flat search ordering matches faiss `IndexFlatL2` top-10 |
| IVF recall@10 | IVF (16 clusters, nprobe 8) recall against brute-force ground truth (recall >= 0.5) |
| LSH recall@10 | LSH (16 tables, 6 hash funcs) recall against brute-force ground truth (recall >= 0.05) |
| Flat search (small) | Benchmark: zerodep flat vs faiss `IndexFlatL2`, 500 docs, top-10 |
| IVF search (medium) | Benchmark: zerodep IVF (nprobe 4), 2000 docs, top-10 |
| IVF build (small) | Benchmark: zerodep IVF index build, 500 docs (8 clusters, nprobe 2) |
| IVF build (medium) | Benchmark: zerodep IVF index build, 2000 docs (16 clusters, nprobe 4) |
| SQ8 quantization recall | SQ8-quantized index recall vs full-precision flat index (recall >= 0.9) |
| HNSW recall comparison | IVF/LSH recall vs hnswlib HNSW (cosine, M=16, ef_construction=200, ef=50) |
| HNSW search (medium) | Benchmark: zerodep IVF vs hnswlib HNSW, 2000 docs, top-10 |
| HNSW build (medium) | Benchmark: zerodep IVF build vs hnswlib HNSW build, 2000 docs |

## Run It Yourself

```bash
pip install pytest pytest-benchmark faiss-cpu hnswlib numpy
pytest semantic_search/test_semantic_search_benchmark.py --benchmark-only -v
```

---

## Latest CI Results

<iframe loading="lazy" title="Benchmark: semantic_search"
  src="https://oaklight.github.io/zerodep/dev/bench/modules/semantic_search.html"
  width="100%" height="600" frameborder="0"
  style="border: 1px solid #dee2e6; border-radius: 8px;">
</iframe>

> Updated automatically on each release via [Benchmark CI](https://github.com/Oaklight/zerodep/actions/workflows/benchmark.yml).
