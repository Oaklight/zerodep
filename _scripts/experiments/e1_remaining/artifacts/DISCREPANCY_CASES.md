# Seven Workstream C discrepancies — complete case-level details

Source revision: `4e731c6b0481b6a36e74ea8baeb0343d38a2b836`. Historical population: remaining 258 cohort; original 301-pair record unchanged. The original 301-pair record and 29/36 performance verdict are unchanged. All observations are untimed, fresh-process captures; exact full fixture strings, raw typed outputs, `failure_detail`, observation snapshots, output hashes, comparator metadata, and provenance notes are in `artifacts/discrepancy_cases.json`.

## Provenance notes

- All seven cases are extracted from the frozen 258-row remaining cohort at source revision 4e731c6b0481b6a36e74ea8baeb0343d38a2b836. The original 301-pair ledger (artifacts/semantic_pair_audit.csv), its 29/36 performance verdict, and the committed raw replay batches were not modified.
- Observations are untimed fresh-process captures made by the committed E1 remaining replay harness; they are not historical benchmark timings and they are not production regression oracles.
- Known capture limitation preserved verbatim: for the six frontmatter cases, the batch2 raw origin field records the SHA-256 of the frozen benchmark wrapper file frontmatter/test_frontmatter_benchmark.py (4083a8bdef1ee6d98fac8e9aff324a02b06dd7d6906379c92bc0f961f3539dc1), not the implementation file. Independently verified frozen implementation provenance is git:4e731c6b0481b6a36e74ea8baeb0343d38a2b836:frontmatter/frontmatter.py sha256:7a541edd38d3d0011f55751553ff23f856449ab7c4e19ff54ba08e66afb295bb; reference package is python-frontmatter 1.1.0. The original raw observation fields are preserved rather than rewritten.
- The validate/TestBenchmarkJsonSchema raw output contained the worker's typed public_dict wrapper; the case-level output field decodes that wrapper and normalized_difference lists semantic schema-key/value differences. The original raw_output field is preserved verbatim.

## `frontmatter/TestParseLarge`

- Module / operation: `frontmatter` / `TestParseLarge`
- Historical reference: `python-frontmatter`
- Historical regime / bin: `Parity` / `Parity`
- Nodes: `frontmatter/test_frontmatter_benchmark.py::TestParseLarge::test_zerodep` vs `frontmatter/test_frontmatter_benchmark.py::TestParseLarge::test_python_frontmatter`
- Timed calls: `benchmark(_zd_parse, LARGE)` vs `benchmark(_ref_parse, LARGE)`
- Source lines: `154` / `157`
- Comparator: `frontmatter-document-v1` — Typed metadata and body equality; serialization compared by UTF-8 bytes when both return text.
- Result: `discrepant`
- Workload note: Serialize class timings include parsing before dumping on both sides.
- Case provenance note: Observation origin field points to the frozen benchmark wrapper file (capture limitation); frozen implementation is frontmatter/frontmatter.py sha256:7a541edd38d3d0011f55751553ff23f856449ab7c4e19ff54ba08e66afb295bb, reference python-frontmatter 1.1.0.

### Fixture

- Kind: frontmatter text literal
- Source: `4e731c6b0481b6a36e74ea8baeb0343d38a2b836:frontmatter/test_frontmatter_benchmark.py`
- Variable: `LARGE`
- Input UTF-8 bytes: 15749; SHA-256: `8de476ba460a10533cb0d38d2114d6ba673aa5dcef2127e6f12c0d92cbbb739b`

Exact full input: 15749 characters; first/last 200 characters:

```text
'---\ntitle: Large Document\nfield_0: value_0\nfield_1: value_1\nfield_2: value_2\nfield_3: value_3\nfield_4: value_4\nfield_5: value_5\nfield_6: value_6\nfield_7: value_7\nfield_8: value_8\nfield_9: value_9\nfiel'
...
't. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n'
```

The complete input is stored verbatim in `artifacts/discrepancy_cases.json` (`cases[].fixture.input`).

### Side observations

| Side | Node | Entry | Output type | Exception | stdout/stderr | Before==After | Origin | Output detail |
|---|---|---|---|---|---|---|---|---|
| zerodep | `test_zerodep` | `_zd_parse` | `Document` | `None` | 0/0 bytes | `True` | `python-frontmatter==1.1.0:unowned:4083a8bdef1ee6d98fac8e9aff324a02b06dd7d6906379c92bc0f961f3539dc1` | typed mapping; summary={"content": "Paragraph 0. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit  |
| reference | `test_python_frontmatter` | `_ref_parse` | `Post` | `None` | 0/0 bytes | `True` | `python-frontmatter==1.1.0:unowned:4083a8bdef1ee6d98fac8e9aff324a02b06dd7d6906379c92bc0f961f3539dc1` | typed mapping; summary={"content": "Paragraph 0. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit  |

### Failure detail

```text
output/state differs; zero=['doc', ['dict', [[['str', 'field_0'], ['str', 'value_0']], [['str', 'field_1'], ['str', 'value_1']], [['str', 'field_10'], ['str', 'value_10']], [['str', 'field_11'], ['str', 'value_11']], [['str', 'field_12'], ['str', 'value_12']], [['str', 'field_13'], ['str', 'value_13']], [['str', 'field_14'], ['str', 'value_14']], [['str', 'field_15'], ['str', 'value_15']], [['str', 'field_16'], ['str', 'value_16']], [['str', 'field_17'], ['str', 'value_17']], [['str', 'field_18'], ['str', 'value_18']], [['str', 'field_19'], ['str', 'value_19']], [['str', 'field_2'], ['str', 'value_2']], [['str', 'field_20'], ['str', 'value_20']], [['str', 'field_21'], ['str', 'value_21']], [['str', 'field_22'], ['str', 'value_22']], [['str', 'field_23'], ['str', 'value_23']], [['str', 'field_24'], ['str', 'value_24']], [['str', 'field_25'], ['str', 'value_25']], [['str', 'field_26'], ['str', 'value_26']], [['str', 'field_27'], ['str', 'value_27']], [['str', 'field_28'], ['str', 'value_28']], [['str', 'field_29'], ['str', 'value_29']], [['str', 'field_3'], ['str', 'value_3']], [['str', 'field_30'], ['str', 'value_30']], [['str', 'field_31'], ['str', 'value_31']], [['str', 'field_32'], ['str', 'value_32']], [['str', 'field_33'], ['str', 'value_33']], [['str', 'field_34'], ['str', 'value_34']], [['str', 'field_35'], ['str', 'value_35']], [['str', 'field_36'], ['str', 'value_36']], [['str', 'field_37'], ['str', 'value_37']], [['str', 'field_38'], ['str', 'value_38']], [['str', 'field_39'], ['str', 'value_39']], [['str', 'field_4'], ['str', 'value_4']], [['str', 'field_40'], ['str', 'value_40']], [['str', 'field_41'], ['str', 'value_41']], [['str', 'field_42'], ['str', 'value_42']], [['str', 'field_43'], ['str', 'value_43']], [['str', 'field_44'], ['str', 'value_44']], [['str', 'field_45'], ['str', 'value_45']], [['str', 'field_46'], ['str', 'value_46']], [['str', 'field_47'], ['str', 'value_47']], [['str', 'field_48'], ['str', 'value_48']], [['str', 'field_49'], ['str', 'value_49']], [['str', 'field_5'], ['str', 'value_5']], [['str', 'field_6'], ['str', 'value_6']], [['str', 'field_7'], ['str', 'value_7']], [['str', 'field_8'], ['str', 'value_8']], [['str', 'field_9'], ['str', 'value_9']], [['str', 'title'], ['str', 'Large Document']]]], ['str', 'Paragraph 0. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 1. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 2. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 3. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 4. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 5. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 6. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 7. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 8. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 9. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 10. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 11. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 12. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 13. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 14. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 15. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 16. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 17. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 18. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 19. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 20. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 21. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 22. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 23. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 24. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 25. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 26. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 27. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 28. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 29. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 30. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 31. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 32. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 33. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 34. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 35. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 36. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 37. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 38. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 39. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 40. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 41. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 42. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 43. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 44. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 45. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 46. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 47. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 48. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 49. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n']] reference=['doc', ['dict', [[['str', 'field_0'], ['str', 'value_0']], [['str', 'field_1'], ['str', 'value_1']], [['str', 'field_10'], ['str', 'value_10']], [['str', 'field_11'], ['str', 'value_11']], [['str', 'field_12'], ['str', 'value_12']], [['str', 'field_13'], ['str', 'value_13']], [['str', 'field_14'], ['str', 'value_14']], [['str', 'field_15'], ['str', 'value_15']], [['str', 'field_16'], ['str', 'value_16']], [['str', 'field_17'], ['str', 'value_17']], [['str', 'field_18'], ['str', 'value_18']], [['str', 'field_19'], ['str', 'value_19']], [['str', 'field_2'], ['str', 'value_2']], [['str', 'field_20'], ['str', 'value_20']], [['str', 'field_21'], ['str', 'value_21']], [['str', 'field_22'], ['str', 'value_22']], [['str', 'field_23'], ['str', 'value_23']], [['str', 'field_24'], ['str', 'value_24']], [['str', 'field_25'], ['str', 'value_25']], [['str', 'field_26'], ['str', 'value_26']], [['str', 'field_27'], ['str', 'value_27']], [['str', 'field_28'], ['str', 'value_28']], [['str', 'field_29'], ['str', 'value_29']], [['str', 'field_3'], ['str', 'value_3']], [['str', 'field_30'], ['str', 'value_30']], [['str', 'field_31'], ['str', 'value_31']], [['str', 'field_32'], ['str', 'value_32']], [['str', 'field_33'], ['str', 'value_33']], [['str', 'field_34'], ['str', 'value_34']], [['str', 'field_35'], ['str', 'value_35']], [['str', 'field_36'], ['str', 'value_36']], [['str', 'field_37'], ['str', 'value_37']], [['str', 'field_38'], ['str', 'value_38']], [['str', 'field_39'], ['str', 'value_39']], [['str', 'field_4'], ['str', 'value_4']], [['str', 'field_40'], ['str', 'value_40']], [['str', 'field_41'], ['str', 'value_41']], [['str', 'field_42'], ['str', 'value_42']], [['str', 'field_43'], ['str', 'value_43']], [['str', 'field_44'], ['str', 'value_44']], [['str', 'field_45'], ['str', 'value_45']], [['str', 'field_46'], ['str', 'value_46']], [['str', 'field_47'], ['str', 'value_47']], [['str', 'field_48'], ['str', 'value_48']], [['str', 'field_49'], ['str', 'value_49']], [['str', 'field_5'], ['str', 'value_5']], [['str', 'field_6'], ['str', 'value_6']], [['str', 'field_7'], ['str', 'value_7']], [['str', 'field_8'], ['str', 'value_8']], [['str', 'field_9'], ['str', 'value_9']], [['str', 'title'], ['str', 'Large Document']]]], ['str', 'Paragraph 0. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 1. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 2. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 3. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 4. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 5. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 6. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 7. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 8. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 9. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 10. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 11. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 12. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 13. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 14. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 15. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 16. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 17. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 18. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 19. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 20. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 21. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 22. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 23. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 24. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 25. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 26. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 27. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 28. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 29. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 30. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 31. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 32. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 33. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 34. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 35. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 36. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 37. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 38. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 39. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 40. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 41. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 42. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 43. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 44. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 45. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 46. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 47. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 48. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 49. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet.']]
```

### Normalized difference

```text
content differs: zd_len=14789 ref_len=14787 zd_tail=' sit amet. Lorem ipsum dolor sit amet. \n' ref_tail='or sit amet. Lorem ipsum dolor sit amet.'; object type differs (Document vs Post)
```

### Reference versions

```json
{
  "pydantic": null,
  "python-frontmatter": "1.1.0",
  "zerodep_source": "git:4e731c6b0481b6a36e74ea8baeb0343d38a2b836:frontmatter/frontmatter.py"
}
```

## `frontmatter/TestParseMedium`

- Module / operation: `frontmatter` / `TestParseMedium`
- Historical reference: `python-frontmatter`
- Historical regime / bin: `Parity` / `Parity`
- Nodes: `frontmatter/test_frontmatter_benchmark.py::TestParseMedium::test_zerodep` vs `frontmatter/test_frontmatter_benchmark.py::TestParseMedium::test_python_frontmatter`
- Timed calls: `benchmark(_zd_parse, MEDIUM)` vs `benchmark(_ref_parse, MEDIUM)`
- Source lines: `146` / `149`
- Comparator: `frontmatter-document-v1` — Typed metadata and body equality; serialization compared by UTF-8 bytes when both return text.
- Result: `discrepant`
- Workload note: Serialize class timings include parsing before dumping on both sides.
- Case provenance note: Observation origin field points to the frozen benchmark wrapper file (capture limitation); frozen implementation is frontmatter/frontmatter.py sha256:7a541edd38d3d0011f55751553ff23f856449ab7c4e19ff54ba08e66afb295bb, reference python-frontmatter 1.1.0.

### Fixture

- Kind: frontmatter text literal
- Source: `4e731c6b0481b6a36e74ea8baeb0343d38a2b836:frontmatter/test_frontmatter_benchmark.py`
- Variable: `MEDIUM`
- Input UTF-8 bytes: 719; SHA-256: `54672f5de5b8b3a53097586cc1e2c7472792f7992599c9aa902060cabe3f299d`

```text
---
title: A Medium Post
date: 2026-03-28
author: Alice
tags:
  - python
  - programming
  - zerodep
  - frontmatter
category: tutorial
draft: false
summary: This is a medium-length post with several metadata fields.
---
# Introduction

This is a medium-length document with several paragraphs of content.

## Section One

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod
tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam.

## Section Two

Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore
eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident.

## Conclusion

Sunt in culpa qui officia deserunt mollit anim id est laborum.

```

### Side observations

| Side | Node | Entry | Output type | Exception | stdout/stderr | Before==After | Origin | Output detail |
|---|---|---|---|---|---|---|---|---|
| zerodep | `test_zerodep` | `_zd_parse` | `Document` | `None` | 0/0 bytes | `True` | `python-frontmatter==1.1.0:unowned:4083a8bdef1ee6d98fac8e9aff324a02b06dd7d6906379c92bc0f961f3539dc1` | typed mapping; summary={"content": "# Introduction\n\nThis is a medium-length document with several paragraphs of content.\n\n## Section One\n\nLorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod\ntempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam.\n\n## Section Two\n\nDuis aut |
| reference | `test_python_frontmatter` | `_ref_parse` | `Post` | `None` | 0/0 bytes | `True` | `python-frontmatter==1.1.0:unowned:4083a8bdef1ee6d98fac8e9aff324a02b06dd7d6906379c92bc0f961f3539dc1` | typed mapping; summary={"content": "# Introduction\n\nThis is a medium-length document with several paragraphs of content.\n\n## Section One\n\nLorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod\ntempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam.\n\n## Section Two\n\nDuis aut |

### Failure detail

```text
output/state differs; zero=['doc', ['dict', [[['str', 'author'], ['str', 'Alice']], [['str', 'category'], ['str', 'tutorial']], [['str', 'date'], ['str', '2026-03-28']], [['str', 'draft'], ['bool', False]], [['str', 'summary'], ['str', 'This is a medium-length post with several metadata fields.']], [['str', 'tags'], ['list', [['str', 'python'], ['str', 'programming'], ['str', 'zerodep'], ['str', 'frontmatter']]]], [['str', 'title'], ['str', 'A Medium Post']]]], ['str', '# Introduction\n\nThis is a medium-length document with several paragraphs of content.\n\n## Section One\n\nLorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod\ntempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam.\n\n## Section Two\n\nDuis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore\neu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident.\n\n## Conclusion\n\nSunt in culpa qui officia deserunt mollit anim id est laborum.\n']] reference=['doc', ['dict', [[['str', 'author'], ['str', 'Alice']], [['str', 'category'], ['str', 'tutorial']], [['str', 'date'], ['date', 'datetime.date(2026, 3, 28)']], [['str', 'draft'], ['bool', False]], [['str', 'summary'], ['str', 'This is a medium-length post with several metadata fields.']], [['str', 'tags'], ['list', [['str', 'python'], ['str', 'programming'], ['str', 'zerodep'], ['str', 'frontmatter']]]], [['str', 'title'], ['str', 'A Medium Post']]]], ['str', '# Introduction\n\nThis is a medium-length document with several paragraphs of content.\n\n## Section One\n\nLorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod\ntempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam.\n\n## Section Two\n\nDuis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore\neu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident.\n\n## Conclusion\n\nSunt in culpa qui officia deserunt mollit anim id est laborum.']]
```

### Normalized difference

```text
metadata differs; content differs: zd_len=498 ref_len=497 zd_tail='ia deserunt mollit anim id est laborum.\n' ref_tail='cia deserunt mollit anim id est laborum.'; object type differs (Document vs Post)
```

### Reference versions

```json
{
  "pydantic": null,
  "python-frontmatter": "1.1.0",
  "zerodep_source": "git:4e731c6b0481b6a36e74ea8baeb0343d38a2b836:frontmatter/frontmatter.py"
}
```

## `frontmatter/TestParseSmall`

- Module / operation: `frontmatter` / `TestParseSmall`
- Historical reference: `python-frontmatter`
- Historical regime / bin: `Parity` / `Parity`
- Nodes: `frontmatter/test_frontmatter_benchmark.py::TestParseSmall::test_zerodep` vs `frontmatter/test_frontmatter_benchmark.py::TestParseSmall::test_python_frontmatter`
- Timed calls: `benchmark(_zd_parse, SMALL)` vs `benchmark(_ref_parse, SMALL)`
- Source lines: `138` / `141`
- Comparator: `frontmatter-document-v1` — Typed metadata and body equality; serialization compared by UTF-8 bytes when both return text.
- Result: `discrepant`
- Workload note: Serialize class timings include parsing before dumping on both sides.
- Case provenance note: Observation origin field points to the frozen benchmark wrapper file (capture limitation); frozen implementation is frontmatter/frontmatter.py sha256:7a541edd38d3d0011f55751553ff23f856449ab7c4e19ff54ba08e66afb295bb, reference python-frontmatter 1.1.0.

### Fixture

- Kind: frontmatter text literal
- Source: `4e731c6b0481b6a36e74ea8baeb0343d38a2b836:frontmatter/test_frontmatter_benchmark.py`
- Variable: `SMALL`
- Input UTF-8 bytes: 41; SHA-256: `9086ed47014baaa881ce009b780c7a31c3cdfe0e24cf5efca9d81cf32591ec81`

```text
---
title: Hello World
---
A short post.

```

### Side observations

| Side | Node | Entry | Output type | Exception | stdout/stderr | Before==After | Origin | Output detail |
|---|---|---|---|---|---|---|---|---|
| zerodep | `test_zerodep` | `_zd_parse` | `Document` | `None` | 0/0 bytes | `True` | `python-frontmatter==1.1.0:unowned:4083a8bdef1ee6d98fac8e9aff324a02b06dd7d6906379c92bc0f961f3539dc1` | typed mapping; summary={"content": "A short post.\n", "metadata": {"title": "Hello World"}} |
| reference | `test_python_frontmatter` | `_ref_parse` | `Post` | `None` | 0/0 bytes | `True` | `python-frontmatter==1.1.0:unowned:4083a8bdef1ee6d98fac8e9aff324a02b06dd7d6906379c92bc0f961f3539dc1` | typed mapping; summary={"content": "A short post.", "metadata": {"title": "Hello World"}} |

### Failure detail

```text
output/state differs; zero=['doc', ['dict', [[['str', 'title'], ['str', 'Hello World']]]], ['str', 'A short post.\n']] reference=['doc', ['dict', [[['str', 'title'], ['str', 'Hello World']]]], ['str', 'A short post.']]
```

### Normalized difference

```text
content differs: zd_len=14 ref_len=13 zd_tail='A short post.\n' ref_tail='A short post.'; object type differs (Document vs Post)
```

### Reference versions

```json
{
  "pydantic": null,
  "python-frontmatter": "1.1.0",
  "zerodep_source": "git:4e731c6b0481b6a36e74ea8baeb0343d38a2b836:frontmatter/frontmatter.py"
}
```

## `frontmatter/TestSerializeLarge`

- Module / operation: `frontmatter` / `TestSerializeLarge`
- Historical reference: `python-frontmatter`
- Historical regime / bin: `Parity` / `Parity`
- Nodes: `frontmatter/test_frontmatter_benchmark.py::TestSerializeLarge::test_zerodep` vs `frontmatter/test_frontmatter_benchmark.py::TestSerializeLarge::test_python_frontmatter`
- Timed calls: `benchmark(_zd_serialize, LARGE)` vs `benchmark(_ref_serialize, LARGE)`
- Source lines: `181` / `184`
- Comparator: `frontmatter-document-v1` — Typed metadata and body equality; serialization compared by UTF-8 bytes when both return text.
- Result: `discrepant`
- Workload note: Serialize class timings include parsing before dumping on both sides.
- Case provenance note: Observation origin field points to the frozen benchmark wrapper file (capture limitation); frozen implementation is frontmatter/frontmatter.py sha256:7a541edd38d3d0011f55751553ff23f856449ab7c4e19ff54ba08e66afb295bb, reference python-frontmatter 1.1.0.

### Fixture

- Kind: frontmatter text literal
- Source: `4e731c6b0481b6a36e74ea8baeb0343d38a2b836:frontmatter/test_frontmatter_benchmark.py`
- Variable: `LARGE`
- Input UTF-8 bytes: 15749; SHA-256: `8de476ba460a10533cb0d38d2114d6ba673aa5dcef2127e6f12c0d92cbbb739b`

Exact full input: 15749 characters; first/last 200 characters:

```text
'---\ntitle: Large Document\nfield_0: value_0\nfield_1: value_1\nfield_2: value_2\nfield_3: value_3\nfield_4: value_4\nfield_5: value_5\nfield_6: value_6\nfield_7: value_7\nfield_8: value_8\nfield_9: value_9\nfiel'
...
't. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n'
```

The complete input is stored verbatim in `artifacts/discrepancy_cases.json` (`cases[].fixture.input`).

### Side observations

| Side | Node | Entry | Output type | Exception | stdout/stderr | Before==After | Origin | Output detail |
|---|---|---|---|---|---|---|---|---|
| zerodep | `test_zerodep` | `_zd_serialize` | `str` | `None` | 0/0 bytes | `True` | `python-frontmatter==1.1.0:unowned:4083a8bdef1ee6d98fac8e9aff324a02b06dd7d6906379c92bc0f961f3539dc1` | UTF-8 text bytes=15749; sha256=8de476ba460a10533cb0d38d2114d6ba673aa5dcef2127e6f12c0d92cbbb739b; tail=' ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n' |
| reference | `test_python_frontmatter` | `_ref_serialize` | `str` | `None` | 0/0 bytes | `True` | `python-frontmatter==1.1.0:unowned:4083a8bdef1ee6d98fac8e9aff324a02b06dd7d6906379c92bc0f961f3539dc1` | UTF-8 text bytes=15748; sha256=db1b07bd6356604cabfaa562334e5711e7b423229dafa0e03e4318a70b5547aa; tail='em ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet.' |

### Failure detail

```text
output/state differs; zero=['text', '---\ntitle: Large Document\nfield_0: value_0\nfield_1: value_1\nfield_2: value_2\nfield_3: value_3\nfield_4: value_4\nfield_5: value_5\nfield_6: value_6\nfield_7: value_7\nfield_8: value_8\nfield_9: value_9\nfield_10: value_10\nfield_11: value_11\nfield_12: value_12\nfield_13: value_13\nfield_14: value_14\nfield_15: value_15\nfield_16: value_16\nfield_17: value_17\nfield_18: value_18\nfield_19: value_19\nfield_20: value_20\nfield_21: value_21\nfield_22: value_22\nfield_23: value_23\nfield_24: value_24\nfield_25: value_25\nfield_26: value_26\nfield_27: value_27\nfield_28: value_28\nfield_29: value_29\nfield_30: value_30\nfield_31: value_31\nfield_32: value_32\nfield_33: value_33\nfield_34: value_34\nfield_35: value_35\nfield_36: value_36\nfield_37: value_37\nfield_38: value_38\nfield_39: value_39\nfield_40: value_40\nfield_41: value_41\nfield_42: value_42\nfield_43: value_43\nfield_44: value_44\nfield_45: value_45\nfield_46: value_46\nfield_47: value_47\nfield_48: value_48\nfield_49: value_49\n---\nParagraph 0. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 1. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 2. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 3. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 4. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 5. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 6. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 7. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 8. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 9. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 10. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 11. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 12. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 13. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 14. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 15. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 16. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 17. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 18. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 19. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 20. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 21. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 22. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 23. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 24. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 25. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 26. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 27. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 28. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 29. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 30. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 31. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 32. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 33. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 34. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 35. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 36. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 37. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 38. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 39. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 40. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 41. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 42. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 43. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 44. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 45. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 46. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 47. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 48. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 49. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n'] reference=['text', '---\nfield_0: value_0\nfield_1: value_1\nfield_10: value_10\nfield_11: value_11\nfield_12: value_12\nfield_13: value_13\nfield_14: value_14\nfield_15: value_15\nfield_16: value_16\nfield_17: value_17\nfield_18: value_18\nfield_19: value_19\nfield_2: value_2\nfield_20: value_20\nfield_21: value_21\nfield_22: value_22\nfield_23: value_23\nfield_24: value_24\nfield_25: value_25\nfield_26: value_26\nfield_27: value_27\nfield_28: value_28\nfield_29: value_29\nfield_3: value_3\nfield_30: value_30\nfield_31: value_31\nfield_32: value_32\nfield_33: value_33\nfield_34: value_34\nfield_35: value_35\nfield_36: value_36\nfield_37: value_37\nfield_38: value_38\nfield_39: value_39\nfield_4: value_4\nfield_40: value_40\nfield_41: value_41\nfield_42: value_42\nfield_43: value_43\nfield_44: value_44\nfield_45: value_45\nfield_46: value_46\nfield_47: value_47\nfield_48: value_48\nfield_49: value_49\nfield_5: value_5\nfield_6: value_6\nfield_7: value_7\nfield_8: value_8\nfield_9: value_9\ntitle: Large Document\n---\n\nParagraph 0. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 1. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 2. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 3. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 4. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 5. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 6. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 7. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 8. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 9. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 10. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 11. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 12. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 13. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 14. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 15. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 16. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 17. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 18. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 19. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 20. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 21. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 22. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 23. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 24. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 25. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 26. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 27. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 28. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 29. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 30. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 31. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 32. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 33. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 34. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 35. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 36. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 37. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 38. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 39. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 40. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 41. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 42. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 43. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 44. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 45. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 46. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 47. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 48. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. \n\nParagraph 49. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet. Lorem ipsum dolor sit amet.']
```

### Normalized difference

```text
UTF-8 text differs: zd_len=15749 ref_len=15748 zd_sha256=8de476ba460a10533cb0d38d2114d6ba673aa5dcef2127e6f12c0d92cbbb739b ref_sha256=db1b07bd6356604cabfaa562334e5711e7b423229dafa0e03e4318a70b5547aa; unified_diff_head=--- zerodep
+++ reference
@@ -1,13 +1,4 @@
 ---
-title: Large Document
 field_0: value_0
 field_1: value_1
-field_2: value_2
-field_3: value_3
-field_4: value_4
-field_5: value_5
-field_6: value_6
-field_7: value_7
-field_8: value_8
-field_9: value_9
 field_10: value_10
@@ -22,2 +13,3 @@
 field_19: value_19
+field_2: value_2
 field_20: value_20
@@ -32,2 +24,3 @@
 field_29: value_29
+field_3: value_3
 field_30: value_30

```

### Reference versions

```json
{
  "pydantic": null,
  "python-frontmatter": "1.1.0",
  "zerodep_source": "git:4e731c6b0481b6a36e74ea8baeb0343d38a2b836:frontmatter/frontmatter.py"
}
```

## `frontmatter/TestSerializeMedium`

- Module / operation: `frontmatter` / `TestSerializeMedium`
- Historical reference: `python-frontmatter`
- Historical regime / bin: `Parity` / `Parity`
- Nodes: `frontmatter/test_frontmatter_benchmark.py::TestSerializeMedium::test_zerodep` vs `frontmatter/test_frontmatter_benchmark.py::TestSerializeMedium::test_python_frontmatter`
- Timed calls: `benchmark(_zd_serialize, MEDIUM)` vs `benchmark(_ref_serialize, MEDIUM)`
- Source lines: `173` / `176`
- Comparator: `frontmatter-document-v1` — Typed metadata and body equality; serialization compared by UTF-8 bytes when both return text.
- Result: `discrepant`
- Workload note: Serialize class timings include parsing before dumping on both sides.
- Case provenance note: Observation origin field points to the frozen benchmark wrapper file (capture limitation); frozen implementation is frontmatter/frontmatter.py sha256:7a541edd38d3d0011f55751553ff23f856449ab7c4e19ff54ba08e66afb295bb, reference python-frontmatter 1.1.0.

### Fixture

- Kind: frontmatter text literal
- Source: `4e731c6b0481b6a36e74ea8baeb0343d38a2b836:frontmatter/test_frontmatter_benchmark.py`
- Variable: `MEDIUM`
- Input UTF-8 bytes: 719; SHA-256: `54672f5de5b8b3a53097586cc1e2c7472792f7992599c9aa902060cabe3f299d`

```text
---
title: A Medium Post
date: 2026-03-28
author: Alice
tags:
  - python
  - programming
  - zerodep
  - frontmatter
category: tutorial
draft: false
summary: This is a medium-length post with several metadata fields.
---
# Introduction

This is a medium-length document with several paragraphs of content.

## Section One

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod
tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam.

## Section Two

Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore
eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident.

## Conclusion

Sunt in culpa qui officia deserunt mollit anim id est laborum.

```

### Side observations

| Side | Node | Entry | Output type | Exception | stdout/stderr | Before==After | Origin | Output detail |
|---|---|---|---|---|---|---|---|---|
| zerodep | `test_zerodep` | `_zd_serialize` | `str` | `None` | 0/0 bytes | `True` | `python-frontmatter==1.1.0:unowned:4083a8bdef1ee6d98fac8e9aff324a02b06dd7d6906379c92bc0f961f3539dc1` | UTF-8 text bytes=719; sha256=54672f5de5b8b3a53097586cc1e2c7472792f7992599c9aa902060cabe3f299d; tail='\n\n## Conclusion\n\nSunt in culpa qui officia deserunt mollit anim id est laborum.\n' |
| reference | `test_python_frontmatter` | `_ref_serialize` | `str` | `None` | 0/0 bytes | `True` | `python-frontmatter==1.1.0:unowned:4083a8bdef1ee6d98fac8e9aff324a02b06dd7d6906379c92bc0f961f3539dc1` | UTF-8 text bytes=711; sha256=a07c5bdd417c57364290ef5521b7ef0a4af82a76d2ec44a3908ee456fa6deb0b; tail='.\n\n## Conclusion\n\nSunt in culpa qui officia deserunt mollit anim id est laborum.' |

### Failure detail

```text
output/state differs; zero=['text', '---\ntitle: A Medium Post\ndate: 2026-03-28\nauthor: Alice\ntags:\n  - python\n  - programming\n  - zerodep\n  - frontmatter\ncategory: tutorial\ndraft: false\nsummary: This is a medium-length post with several metadata fields.\n---\n# Introduction\n\nThis is a medium-length document with several paragraphs of content.\n\n## Section One\n\nLorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod\ntempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam.\n\n## Section Two\n\nDuis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore\neu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident.\n\n## Conclusion\n\nSunt in culpa qui officia deserunt mollit anim id est laborum.\n'] reference=['text', '---\nauthor: Alice\ncategory: tutorial\ndate: 2026-03-28\ndraft: false\nsummary: This is a medium-length post with several metadata fields.\ntags:\n- python\n- programming\n- zerodep\n- frontmatter\ntitle: A Medium Post\n---\n\n# Introduction\n\nThis is a medium-length document with several paragraphs of content.\n\n## Section One\n\nLorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod\ntempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam.\n\n## Section Two\n\nDuis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore\neu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident.\n\n## Conclusion\n\nSunt in culpa qui officia deserunt mollit anim id est laborum.']
```

### Normalized difference

```text
UTF-8 text differs: zd_len=719 ref_len=711 zd_sha256=54672f5de5b8b3a53097586cc1e2c7472792f7992599c9aa902060cabe3f299d ref_sha256=a07c5bdd417c57364290ef5521b7ef0a4af82a76d2ec44a3908ee456fa6deb0b; unified_diff_head=--- zerodep
+++ reference
@@ -1,14 +1,15 @@
 ---
-title: A Medium Post
+author: Alice
+category: tutorial
 date: 2026-03-28
-author: Alice
-tags:
-  - python
-  - programming
-  - zerodep
-  - frontmatter
-category: tutorial
 draft: false
 summary: This is a medium-length post with several metadata fields.
+tags:
+- python
+- programming
+- zerodep
+- frontmatter
+title: A Medium Post
 ---

```

### Reference versions

```json
{
  "pydantic": null,
  "python-frontmatter": "1.1.0",
  "zerodep_source": "git:4e731c6b0481b6a36e74ea8baeb0343d38a2b836:frontmatter/frontmatter.py"
}
```

## `frontmatter/TestSerializeSmall`

- Module / operation: `frontmatter` / `TestSerializeSmall`
- Historical reference: `python-frontmatter`
- Historical regime / bin: `Parity` / `Parity`
- Nodes: `frontmatter/test_frontmatter_benchmark.py::TestSerializeSmall::test_zerodep` vs `frontmatter/test_frontmatter_benchmark.py::TestSerializeSmall::test_python_frontmatter`
- Timed calls: `benchmark(_zd_serialize, SMALL)` vs `benchmark(_ref_serialize, SMALL)`
- Source lines: `165` / `168`
- Comparator: `frontmatter-document-v1` — Typed metadata and body equality; serialization compared by UTF-8 bytes when both return text.
- Result: `discrepant`
- Workload note: Serialize class timings include parsing before dumping on both sides.
- Case provenance note: Observation origin field points to the frozen benchmark wrapper file (capture limitation); frozen implementation is frontmatter/frontmatter.py sha256:7a541edd38d3d0011f55751553ff23f856449ab7c4e19ff54ba08e66afb295bb, reference python-frontmatter 1.1.0.

### Fixture

- Kind: frontmatter text literal
- Source: `4e731c6b0481b6a36e74ea8baeb0343d38a2b836:frontmatter/test_frontmatter_benchmark.py`
- Variable: `SMALL`
- Input UTF-8 bytes: 41; SHA-256: `9086ed47014baaa881ce009b780c7a31c3cdfe0e24cf5efca9d81cf32591ec81`

```text
---
title: Hello World
---
A short post.

```

### Side observations

| Side | Node | Entry | Output type | Exception | stdout/stderr | Before==After | Origin | Output detail |
|---|---|---|---|---|---|---|---|---|
| zerodep | `test_zerodep` | `_zd_serialize` | `str` | `None` | 0/0 bytes | `True` | `python-frontmatter==1.1.0:unowned:4083a8bdef1ee6d98fac8e9aff324a02b06dd7d6906379c92bc0f961f3539dc1` | UTF-8 text bytes=41; sha256=9086ed47014baaa881ce009b780c7a31c3cdfe0e24cf5efca9d81cf32591ec81; tail='---\ntitle: Hello World\n---\nA short post.\n' |
| reference | `test_python_frontmatter` | `_ref_serialize` | `str` | `None` | 0/0 bytes | `True` | `python-frontmatter==1.1.0:unowned:4083a8bdef1ee6d98fac8e9aff324a02b06dd7d6906379c92bc0f961f3539dc1` | UTF-8 text bytes=41; sha256=15199bd86712d8a94400d64d614c5a9860a533e648bfecd8af7a749f955da675; tail='---\ntitle: Hello World\n---\n\nA short post.' |

### Failure detail

```text
output/state differs; zero=['text', '---\ntitle: Hello World\n---\nA short post.\n'] reference=['text', '---\ntitle: Hello World\n---\n\nA short post.']
```

### Normalized difference

```text
UTF-8 text differs: zd_len=41 ref_len=41 zd_sha256=9086ed47014baaa881ce009b780c7a31c3cdfe0e24cf5efca9d81cf32591ec81 ref_sha256=15199bd86712d8a94400d64d614c5a9860a533e648bfecd8af7a749f955da675; unified_diff_head=--- zerodep
+++ reference
@@ -3,2 +3,3 @@
 ---
-A short post.
+
+A short post.
```

### Reference versions

```json
{
  "pydantic": null,
  "python-frontmatter": "1.1.0",
  "zerodep_source": "git:4e731c6b0481b6a36e74ea8baeb0343d38a2b836:frontmatter/frontmatter.py"
}
```

## `validate/TestBenchmarkJsonSchema`

- Module / operation: `validate` / `TestBenchmarkJsonSchema`
- Historical reference: `pydantic`
- Historical regime / bin: `Mixed` / `Faster`
- Nodes: `validate/test_validate_benchmark.py::TestBenchmarkJsonSchema::test_ours` vs `validate/test_validate_benchmark.py::TestBenchmarkJsonSchema::test_pydantic`
- Timed calls: `benchmark(json_schema, ConstrainedTD)` vs `benchmark(ConstrainedPydantic.model_json_schema)`
- Source lines: `143` / `146`
- Comparator: `validation-result-v1` — Typed validation return values and exceptions for the frozen schemas/instances.
- Result: `discrepant`
- Workload note: Validation/schema APIs on matched fixtures; pydantic-core build not recorded. Output representations can differ.
- Case provenance note: Zerodep callable origin is the frozen validate/validate.py file; reference is pydantic 2.13.0. output is decoded from the worker's typed public_dict wrapper; raw_output is preserved verbatim.

### Fixture

- Kind: TypedDict/Pydantic schema class definitions
- Source: `4e731c6b0481b6a36e74ea8baeb0343d38a2b836:validate/test_validate_benchmark.py`
- Fixture record: `{"kind": "TypedDict/Pydantic schema class definitions", "pydantic_annotations": ["name: Annotated[str, Field(min_length=1, max_length=100)]", "price: Annotated[float, Field(gt=0)]", "quantity: Annotated[int, Field(ge=0, le=1000)]"], "pydantic_type_definition": "class ConstrainedPydantic(pydantic.BaseModel):\n    name: Annotated[str, pydantic.Field(min_length=1, max_length=100)]\n    price: Annotated[float, pydantic.Field(gt=0)]\n    quantity: Annotated[int, pydantic.Field(ge=0, le=1000)]", "source": "4e731c6b0481b6a36e74ea8baeb0343d38a2b836:validate/test_validate_benchmark.py", "zerodep_annotations": ["name: Annotated[str, MinLen(1), MaxLen(100)]", "price: Annotated[float, Gt(0)]", "quantity: Annotated[int, Ge(0), Le(1000)]"], "zerodep_type_definition": "class ConstrainedTD(TypedDict):\n    name: Annotated[str, MinLen(1), MaxLen(100)]\n    price: Annotated[float, Gt(0)]\n    quantity: Annotated[int, Ge(0), Le(1000)]"}`

### Side observations

| Side | Node | Entry | Output type | Exception | stdout/stderr | Before==After | Origin | Output detail |
|---|---|---|---|---|---|---|---|---|
| zerodep | `test_ours` | `json_schema` | `dict` | `None` | 0/0 bytes | `True` | `git:4e731c6b0481b6a36e74ea8baeb0343d38a2b836:validate/validate.py sha256:ee89c45b56529f85dfa29a711d40cdf067cf5ffdb403d406d7b36989ce5d2ba9` | typed mapping; summary={"properties": {"name": {"maxLength": 100, "minLength": 1, "type": "string"}, "price": {"exclusiveMinimum": 0, "type": "number"}, "quantity": {"maximum": 1000, "minimum": 0, "type": "integer"}}, "required": ["name", "price", "quantity"], "title": "ConstrainedTD", "type": "object"} |
| reference | `test_pydantic` | `BaseModel.model_json_schema` | `dict` | `None` | 0/0 bytes | `True` | `pydantic==2.13.0:pydantic/main.py:35b842cfe92ef300e060b40c062ef93afee1cb075cf0b7b0037a1434867c2554` | typed mapping; summary={"properties": {"name": {"maxLength": 100, "minLength": 1, "title": "Name", "type": "string"}, "price": {"exclusiveMinimum": 0, "title": "Price", "type": "number"}, "quantity": {"maximum": 1000, "minimum": 0, "title": "Quantity", "type": "integer"}}, "required": ["name", "price", "quantity"], "title |

### Failure detail

```text
output/state differs; zero=['dict', [[['str', 'public_dict'], ['list', [['list', [['str', 'type'], ['str', 'object']]], ['list', [['str', 'properties'], ['dict', [[['str', 'public_dict'], ['list', [['list', [['str', 'name'], ['dict', [[['str', 'public_dict'], ['list', [['list', [['str', 'type'], ['str', 'string']]], ['list', [['str', 'minLength'], ['int', 1]]], ['list', [['str', 'maxLength'], ['int', 100]]]]]]]]]], ['list', [['str', 'price'], ['dict', [[['str', 'public_dict'], ['list', [['list', [['str', 'type'], ['str', 'number']]], ['list', [['str', 'exclusiveMinimum'], ['int', 0]]]]]]]]]], ['list', [['str', 'quantity'], ['dict', [[['str', 'public_dict'], ['list', [['list', [['str', 'type'], ['str', 'integer']]], ['list', [['str', 'minimum'], ['int', 0]]], ['list', [['str', 'maximum'], ['int', 1000]]]]]]]]]]]]]]]]], ['list', [['str', 'required'], ['list', [['str', 'name'], ['str', 'price'], ['str', 'quantity']]]]], ['list', [['str', 'title'], ['str', 'ConstrainedTD']]]]]]]] reference=['dict', [[['str', 'public_dict'], ['list', [['list', [['str', 'properties'], ['dict', [[['str', 'public_dict'], ['list', [['list', [['str', 'name'], ['dict', [[['str', 'public_dict'], ['list', [['list', [['str', 'maxLength'], ['int', 100]]], ['list', [['str', 'minLength'], ['int', 1]]], ['list', [['str', 'title'], ['str', 'Name']]], ['list', [['str', 'type'], ['str', 'string']]]]]]]]]], ['list', [['str', 'price'], ['dict', [[['str', 'public_dict'], ['list', [['list', [['str', 'exclusiveMinimum'], ['int', 0]]], ['list', [['str', 'title'], ['str', 'Price']]], ['list', [['str', 'type'], ['str', 'number']]]]]]]]]], ['list', [['str', 'quantity'], ['dict', [[['str', 'public_dict'], ['list', [['list', [['str', 'maximum'], ['int', 1000]]], ['list', [['str', 'minimum'], ['int', 0]]], ['list', [['str', 'title'], ['str', 'Quantity']]], ['list', [['str', 'type'], ['str', 'integer']]]]]]]]]]]]]]]]], ['list', [['str', 'required'], ['list', [['str', 'name'], ['str', 'price'], ['str', 'quantity']]]]], ['list', [['str', 'title'], ['str', 'ConstrainedPydantic']]], ['list', [['str', 'type'], ['str', 'object']]]]]]]]
```

### Normalized difference

```text
.properties.name: key sets differ: only_zerodep=[] only_reference=['title']; .properties.price: key sets differ: only_zerodep=[] only_reference=['title']; .properties.quantity: key sets differ: only_zerodep=[] only_reference=['title']; .title: 'ConstrainedTD' != 'ConstrainedPydantic'
```

### Reference versions

```json
{
  "pydantic": "2.13.0",
  "python-frontmatter": null,
  "zerodep_source": "git:4e731c6b0481b6a36e74ea8baeb0343d38a2b836:validate/validate.py"
}
```

