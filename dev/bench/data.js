window.BENCHMARK_DATA = {
  "lastUpdate": 1797610381877,
  "repoUrl": "https://github.com/Oaklight/zerodep",
  "entries": {
    "Benchmark": [
      {
        "commit": {
          "author": {
            "name": "github-actions[bot]",
            "username": "github-actions[bot]",
            "email": "github-actions[bot]@users.noreply.github.com"
          },
          "committer": {
            "name": "github-actions[bot]",
            "username": "github-actions[bot]",
            "email": "github-actions[bot]@users.noreply.github.com"
          },
          "id": "5d88146d79a8c3d4d6589bd0ce943f6f3088ff71",
          "message": "release: v2026.12.18",
          "timestamp": "2026-12-18T15:50:52Z",
          "url": "https://github.com/Oaklight/zerodep/commit/5d88146d79a8c3d4d6589bd0ce943f6f3088ff71"
        },
        "date": 1797610379779,
        "tool": "pytest",
        "benches": [
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptSmall::test_pure_python",
            "value": 13239.28537033124,
            "unit": "iter/sec",
            "range": "stddev: 0.00000874868668533046",
            "extra": "mean: 75.53277779184094 usec\nrounds: 7898"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptSmall::test_openssl",
            "value": 161598.47150740604,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010514652324996058",
            "extra": "mean: 6.18817734271806 usec\nrounds: 1889"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptSmall::test_pycryptodome",
            "value": 108956.94313814926,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014264681088695072",
            "extra": "mean: 9.177937368636295 usec\nrounds: 15232"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptMedium::test_pure_python",
            "value": 269.8298204365177,
            "unit": "iter/sec",
            "range": "stddev: 0.00019556711463389695",
            "extra": "mean: 3.706039600746308 msec\nrounds: 268"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptMedium::test_openssl",
            "value": 143780.86815201156,
            "unit": "iter/sec",
            "range": "stddev: 0.000001540866704896976",
            "extra": "mean: 6.95502825134395 usec\nrounds: 10088"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptMedium::test_pycryptodome",
            "value": 101304.6265211322,
            "unit": "iter/sec",
            "range": "stddev: 0.000002128561911271121",
            "extra": "mean: 9.87121747881277 usec\nrounds: 16889"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptLarge::test_pure_python",
            "value": 4.296164835561757,
            "unit": "iter/sec",
            "range": "stddev: 0.000478602251148597",
            "extra": "mean: 232.7657429999988 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptLarge::test_openssl",
            "value": 51321.764716382924,
            "unit": "iter/sec",
            "range": "stddev: 0.0000021740120374760586",
            "extra": "mean: 19.484910651967123 usec\nrounds: 8327"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptLarge::test_pycryptodome",
            "value": 45224.50486894196,
            "unit": "iter/sec",
            "range": "stddev: 0.00000317346146084192",
            "extra": "mean: 22.11190598764858 usec\nrounds: 13445"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptSmall::test_pure_python",
            "value": 10103.464421940995,
            "unit": "iter/sec",
            "range": "stddev: 0.000005119339678888718",
            "extra": "mean: 98.97595104391809 usec\nrounds: 6945"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptSmall::test_openssl",
            "value": 155423.16656005508,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010391343286874176",
            "extra": "mean: 6.434047266779903 usec\nrounds: 9732"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptSmall::test_pycryptodome",
            "value": 97721.45091533654,
            "unit": "iter/sec",
            "range": "stddev: 0.0000023540530911210713",
            "extra": "mean: 10.233167750102027 usec\nrounds: 9383"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptMedium::test_pure_python",
            "value": 193.60946028993925,
            "unit": "iter/sec",
            "range": "stddev: 0.00004446308820847251",
            "extra": "mean: 5.16503686597986 msec\nrounds: 194"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptMedium::test_openssl",
            "value": 140441.58543531262,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014184028394986388",
            "extra": "mean: 7.120398113567294 usec\nrounds: 8799"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptMedium::test_pycryptodome",
            "value": 97122.12932585744,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016587712398797427",
            "extra": "mean: 10.296314618935808 usec\nrounds: 16458"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptLarge::test_pure_python",
            "value": 3.0812465797315696,
            "unit": "iter/sec",
            "range": "stddev: 0.0028559607455883582",
            "extra": "mean: 324.5439707999992 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptLarge::test_openssl",
            "value": 54528.45089507235,
            "unit": "iter/sec",
            "range": "stddev: 0.000002321163208290625",
            "extra": "mean: 18.33905023130537 usec\nrounds: 8859"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptLarge::test_pycryptodome",
            "value": 45932.08662018791,
            "unit": "iter/sec",
            "range": "stddev: 0.00000240534426409339",
            "extra": "mean: 21.77127305948438 usec\nrounds: 14235"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptSmall::test_pure_python",
            "value": 12797.993586718281,
            "unit": "iter/sec",
            "range": "stddev: 0.000006211063767423583",
            "extra": "mean: 78.13724809471674 usec\nrounds: 8791"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptSmall::test_openssl",
            "value": 155590.9600859883,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010417709143601564",
            "extra": "mean: 6.427108615097842 usec\nrounds: 15937"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptSmall::test_pycryptodome",
            "value": 93955.94056790555,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014071398241848909",
            "extra": "mean: 10.643286565549964 usec\nrounds: 15103"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptMedium::test_pure_python",
            "value": 260.51404797721733,
            "unit": "iter/sec",
            "range": "stddev: 0.00008300252128310582",
            "extra": "mean: 3.838564590910095 msec\nrounds: 198"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptMedium::test_openssl",
            "value": 126789.23125084364,
            "unit": "iter/sec",
            "range": "stddev: 0.000001293166449580374",
            "extra": "mean: 7.887105159755797 usec\nrounds: 9167"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptMedium::test_pycryptodome",
            "value": 76951.06152490374,
            "unit": "iter/sec",
            "range": "stddev: 0.0000019280276104980062",
            "extra": "mean: 12.995272322219613 usec\nrounds: 15265"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptLarge::test_pure_python",
            "value": 4.168142685881322,
            "unit": "iter/sec",
            "range": "stddev: 0.002077456373845456",
            "extra": "mean: 239.91501139998945 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptLarge::test_openssl",
            "value": 14612.816252592054,
            "unit": "iter/sec",
            "range": "stddev: 0.000003825170776738947",
            "extra": "mean: 68.4330783823151 usec\nrounds: 5958"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptLarge::test_pycryptodome",
            "value": 7496.189939810378,
            "unit": "iter/sec",
            "range": "stddev: 0.000005234561770157725",
            "extra": "mean: 133.40110216381413 usec\nrounds: 5129"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptSmall::test_pure_python",
            "value": 9961.867055348155,
            "unit": "iter/sec",
            "range": "stddev: 0.000005430629638162031",
            "extra": "mean: 100.38278913420524 usec\nrounds: 6203"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptSmall::test_openssl",
            "value": 154276.03079308406,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013515961610970042",
            "extra": "mean: 6.481888306688457 usec\nrounds: 10878"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptSmall::test_pycryptodome",
            "value": 88912.789770624,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017123025125764998",
            "extra": "mean: 11.246975857801631 usec\nrounds: 9734"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptMedium::test_pure_python",
            "value": 186.7259410292347,
            "unit": "iter/sec",
            "range": "stddev: 0.0002656877184951736",
            "extra": "mean: 5.355442283423465 msec\nrounds: 187"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptMedium::test_openssl",
            "value": 138770.24308250326,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011123168525313095",
            "extra": "mean: 7.206155857242885 usec\nrounds: 9868"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptMedium::test_pycryptodome",
            "value": 73003.78647318242,
            "unit": "iter/sec",
            "range": "stddev: 0.000001652278041111636",
            "extra": "mean: 13.697919632803501 usec\nrounds: 14272"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptLarge::test_pure_python",
            "value": 2.9878553426704513,
            "unit": "iter/sec",
            "range": "stddev: 0.003984326688702795",
            "extra": "mean: 334.6882246000007 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptLarge::test_openssl",
            "value": 54403.47052323075,
            "unit": "iter/sec",
            "range": "stddev: 0.0000027368063499880667",
            "extra": "mean: 18.381180288360305 usec\nrounds: 8736"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptLarge::test_pycryptodome",
            "value": 7428.6045879137155,
            "unit": "iter/sec",
            "range": "stddev: 0.000008967168152495592",
            "extra": "mean: 134.6147837276186 usec\nrounds: 5285"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptSmall::test_pure_python",
            "value": 12814.27968622027,
            "unit": "iter/sec",
            "range": "stddev: 0.0000044548389571078475",
            "extra": "mean: 78.03794083528095 usec\nrounds: 7589"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptSmall::test_openssl",
            "value": 137871.6674110145,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011429696774898003",
            "extra": "mean: 7.253121825377377 usec\nrounds: 9489"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptSmall::test_pycryptodome",
            "value": 80128.91772453922,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018693348844010254",
            "extra": "mean: 12.479889013822948 usec\nrounds: 13344"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptMedium::test_pure_python",
            "value": 260.33847481631,
            "unit": "iter/sec",
            "range": "stddev: 0.00006885076923500296",
            "extra": "mean: 3.841153332044299 msec\nrounds: 259"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptMedium::test_openssl",
            "value": 127322.17644682428,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016807671399506918",
            "extra": "mean: 7.854091313131511 usec\nrounds: 17774"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptMedium::test_pycryptodome",
            "value": 69860.08609835141,
            "unit": "iter/sec",
            "range": "stddev: 0.0000021086315688929237",
            "extra": "mean: 14.314325330091433 usec\nrounds: 12870"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptLarge::test_pure_python",
            "value": 4.1028746855489935,
            "unit": "iter/sec",
            "range": "stddev: 0.0003821375327111119",
            "extra": "mean: 243.7315483999953 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptLarge::test_openssl",
            "value": 49192.044976831894,
            "unit": "iter/sec",
            "range": "stddev: 0.0000030306197915998837",
            "extra": "mean: 20.328490114020926 usec\nrounds: 9559"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptLarge::test_pycryptodome",
            "value": 11093.861955671051,
            "unit": "iter/sec",
            "range": "stddev: 0.000004470786815144709",
            "extra": "mean: 90.13993539813355 usec\nrounds: 6780"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptSmall::test_pure_python",
            "value": 3973.711248691629,
            "unit": "iter/sec",
            "range": "stddev: 0.000025393226789598486",
            "extra": "mean: 251.65391680869027 usec\nrounds: 2933"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptSmall::test_openssl",
            "value": 110619.90122147833,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012148855808569087",
            "extra": "mean: 9.039964680476832 usec\nrounds: 6965"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptSmall::test_pycryptodome",
            "value": 17521.898103482577,
            "unit": "iter/sec",
            "range": "stddev: 0.000004622321816068915",
            "extra": "mean: 57.071442494077985 usec\nrounds: 5469"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptMedium::test_pure_python",
            "value": 177.46819428407855,
            "unit": "iter/sec",
            "range": "stddev: 0.00006195895886629122",
            "extra": "mean: 5.634812502792871 msec\nrounds: 179"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptMedium::test_openssl",
            "value": 104365.3595697538,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014869118425224237",
            "extra": "mean: 9.581723323931428 usec\nrounds: 8978"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptMedium::test_pycryptodome",
            "value": 16883.468292471225,
            "unit": "iter/sec",
            "range": "stddev: 0.000005409647796667441",
            "extra": "mean: 59.2295364126058 usec\nrounds: 6495"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptLarge::test_pure_python",
            "value": 2.9114383185930435,
            "unit": "iter/sec",
            "range": "stddev: 0.001575081881060635",
            "extra": "mean: 343.4728441999937 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptLarge::test_openssl",
            "value": 33213.12894882686,
            "unit": "iter/sec",
            "range": "stddev: 0.000003158801594471684",
            "extra": "mean: 30.10857548353094 usec\nrounds: 5531"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptLarge::test_pycryptodome",
            "value": 6690.697973069217,
            "unit": "iter/sec",
            "range": "stddev: 0.00000816349325623761",
            "extra": "mean: 149.46123768030003 usec\nrounds: 3673"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptSmall::test_pure_python",
            "value": 3969.38016287392,
            "unit": "iter/sec",
            "range": "stddev: 0.000012203128580878919",
            "extra": "mean: 251.92850242794017 usec\nrounds: 3089"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptSmall::test_openssl",
            "value": 112798.10815700618,
            "unit": "iter/sec",
            "range": "stddev: 0.000001309405258991648",
            "extra": "mean: 8.865396914353191 usec\nrounds: 15167"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptSmall::test_pycryptodome",
            "value": 13555.601010526134,
            "unit": "iter/sec",
            "range": "stddev: 0.000006281838121109148",
            "extra": "mean: 73.77024443427366 usec\nrounds: 2246"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptMedium::test_pure_python",
            "value": 177.60314606545398,
            "unit": "iter/sec",
            "range": "stddev: 0.0002711191769785622",
            "extra": "mean: 5.6305308895342385 msec\nrounds: 172"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptMedium::test_openssl",
            "value": 104184.33459825731,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015801371318382613",
            "extra": "mean: 9.598371999553253 usec\nrounds: 14914"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptMedium::test_pycryptodome",
            "value": 13227.364560722104,
            "unit": "iter/sec",
            "range": "stddev: 0.000010111954727481446",
            "extra": "mean: 75.6008496937812 usec\nrounds: 5389"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptLarge::test_pure_python",
            "value": 2.919899591660832,
            "unit": "iter/sec",
            "range": "stddev: 0.0013588801611267183",
            "extra": "mean: 342.4775299999965 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptLarge::test_openssl",
            "value": 33868.995668992386,
            "unit": "iter/sec",
            "range": "stddev: 0.000002966333147086242",
            "extra": "mean: 29.525528591788635 usec\nrounds: 7747"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptLarge::test_pycryptodome",
            "value": 6015.113195865835,
            "unit": "iter/sec",
            "range": "stddev: 0.000009736720459251658",
            "extra": "mean: 166.24791046115246 usec\nrounds: 3317"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestSingleInsertSelect::test_zerodep",
            "value": 564.556091432581,
            "unit": "iter/sec",
            "range": "stddev: 0.0007666142890300691",
            "extra": "mean: 1.7713031799240084 msec\nrounds: 528"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestSingleInsertSelect::test_aiosqlite",
            "value": 552.8412125698934,
            "unit": "iter/sec",
            "range": "stddev: 0.0006189196739002586",
            "extra": "mean: 1.8088376504195123 msec\nrounds: 595"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestBulkInsert::test_zerodep",
            "value": 455.13622870297485,
            "unit": "iter/sec",
            "range": "stddev: 0.0004402448363963745",
            "extra": "mean: 2.1971443645559736 msec\nrounds: 395"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestBulkInsert::test_aiosqlite",
            "value": 434.8646351447663,
            "unit": "iter/sec",
            "range": "stddev: 0.000589931873833352",
            "extra": "mean: 2.2995661619324372 msec\nrounds: 352"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestBulkSelect::test_zerodep",
            "value": 938.6756751658529,
            "unit": "iter/sec",
            "range": "stddev: 0.0003063931723131148",
            "extra": "mean: 1.0653306849815958 msec\nrounds: 819"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestBulkSelect::test_aiosqlite",
            "value": 886.490348734169,
            "unit": "iter/sec",
            "range": "stddev: 0.0001845006699921772",
            "extra": "mean: 1.128043865822017 msec\nrounds: 790"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestCursorIteration::test_zerodep",
            "value": 20.79543726551349,
            "unit": "iter/sec",
            "range": "stddev: 0.006471659237956549",
            "extra": "mean: 48.08747165217676 msec\nrounds: 23"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestCursorIteration::test_aiosqlite",
            "value": 416.90168834428425,
            "unit": "iter/sec",
            "range": "stddev: 0.0006480265982256599",
            "extra": "mean: 2.3986470382777236 msec\nrounds: 418"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestExecuteInsert::test_zerodep",
            "value": 147.2638677110796,
            "unit": "iter/sec",
            "range": "stddev: 0.0010333838361338682",
            "extra": "mean: 6.790531958334295 msec\nrounds: 144"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestExecuteInsert::test_aiosqlite",
            "value": 134.69059441869226,
            "unit": "iter/sec",
            "range": "stddev: 0.001526305518812621",
            "extra": "mean: 7.4244233928573475 msec\nrounds: 140"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeRowInsert::test_zerodep",
            "value": 81.3560909297255,
            "unit": "iter/sec",
            "range": "stddev: 0.0016808442118696396",
            "extra": "mean: 12.291642685534008 msec\nrounds: 159"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeRowInsert::test_aiosqlite",
            "value": 83.55628783821763,
            "unit": "iter/sec",
            "range": "stddev: 0.0011289862622309017",
            "extra": "mean: 11.967980218750363 msec\nrounds: 160"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeRowSelect::test_zerodep",
            "value": 543.9378106044693,
            "unit": "iter/sec",
            "range": "stddev: 0.0005209741914710945",
            "extra": "mean: 1.838445462889804 msec\nrounds: 512"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeRowSelect::test_aiosqlite",
            "value": 544.1913471210404,
            "unit": "iter/sec",
            "range": "stddev: 0.0003199368089966462",
            "extra": "mean: 1.8375889386892024 msec\nrounds: 473"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeResultFetchall::test_zerodep",
            "value": 170.30500862041933,
            "unit": "iter/sec",
            "range": "stddev: 0.0006522217067427468",
            "extra": "mean: 5.8718179112913145 msec\nrounds: 124"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeResultFetchall::test_aiosqlite",
            "value": 172.66917984638323,
            "unit": "iter/sec",
            "range": "stddev: 0.00047690053518604565",
            "extra": "mean: 5.791421496816395 msec\nrounds: 157"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeResultIteration::test_zerodep",
            "value": 2.1520851113404116,
            "unit": "iter/sec",
            "range": "stddev: 0.03682704570202971",
            "extra": "mean: 464.66563739998037 msec\nrounds: 5"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeResultIteration::test_aiosqlite",
            "value": 61.606167385431824,
            "unit": "iter/sec",
            "range": "stddev: 0.0011015468990581275",
            "extra": "mean: 16.232141073532723 msec\nrounds: 68"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestConcurrentTasks::test_zerodep",
            "value": 7.224935408738813,
            "unit": "iter/sec",
            "range": "stddev: 0.002337424169076085",
            "extra": "mean: 138.40954187499932 msec\nrounds: 8"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestConcurrentTasks::test_aiosqlite",
            "value": 7.242068941666185,
            "unit": "iter/sec",
            "range": "stddev: 0.001005382597157773",
            "extra": "mean: 138.08208787500575 msec\nrounds: 8"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestMixedReadWrite::test_zerodep",
            "value": 29.78884637971105,
            "unit": "iter/sec",
            "range": "stddev: 0.003338442936669248",
            "extra": "mean: 33.569611499997265 msec\nrounds: 32"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestMixedReadWrite::test_aiosqlite",
            "value": 30.42568246604563,
            "unit": "iter/sec",
            "range": "stddev: 0.0025074322979190076",
            "extra": "mean: 32.866970235293074 msec\nrounds: 34"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeShort::test_zerodep",
            "value": 433.13489939479354,
            "unit": "iter/sec",
            "range": "stddev: 0.00004460570533416347",
            "extra": "mean: 2.308749540610258 msec\nrounds: 394"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeShort::test_qrcode",
            "value": 587.3348507234056,
            "unit": "iter/sec",
            "range": "stddev: 0.00005613588209856712",
            "extra": "mean: 1.702606270968469 msec\nrounds: 465"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeURL::test_zerodep",
            "value": 188.8105690429277,
            "unit": "iter/sec",
            "range": "stddev: 0.0002685410323541669",
            "extra": "mean: 5.296313681320676 msec\nrounds: 182"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeURL::test_qrcode",
            "value": 206.6479423001161,
            "unit": "iter/sec",
            "range": "stddev: 0.00025342947463349",
            "extra": "mean: 4.839148112821244 msec\nrounds: 195"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeLong::test_zerodep",
            "value": 92.10773596650175,
            "unit": "iter/sec",
            "range": "stddev: 0.0005921666372632935",
            "extra": "mean: 10.856851376345691 msec\nrounds: 93"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeLong::test_qrcode",
            "value": 88.78379828697389,
            "unit": "iter/sec",
            "range": "stddev: 0.0004377191172480672",
            "extra": "mean: 11.263316272724921 msec\nrounds: 88"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeNumeric::test_zerodep",
            "value": 234.19928842072758,
            "unit": "iter/sec",
            "range": "stddev: 0.00024959332169479097",
            "extra": "mean: 4.269867798246888 msec\nrounds: 228"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeNumeric::test_qrcode",
            "value": 228.72911125844607,
            "unit": "iter/sec",
            "range": "stddev: 0.0004137916450094203",
            "extra": "mean: 4.371983935486367 msec\nrounds: 248"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeBinary::test_zerodep",
            "value": 28.955428272239907,
            "unit": "iter/sec",
            "range": "stddev: 0.0008392746782314487",
            "extra": "mean: 34.535838689656615 msec\nrounds: 29"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeBinary::test_qrcode",
            "value": 23.437647276314916,
            "unit": "iter/sec",
            "range": "stddev: 0.0002347205040507039",
            "extra": "mean: 42.66639856000211 msec\nrounds: 25"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeHighEcc::test_zerodep",
            "value": 157.21208576544757,
            "unit": "iter/sec",
            "range": "stddev: 0.00006782025161903381",
            "extra": "mean: 6.360834125004544 msec\nrounds: 152"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeHighEcc::test_qrcode",
            "value": 168.95482899762743,
            "unit": "iter/sec",
            "range": "stddev: 0.00007560971415060539",
            "extra": "mean: 5.918741748506298 msec\nrounds: 167"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeLargeData::test_zerodep",
            "value": 28.699594740936067,
            "unit": "iter/sec",
            "range": "stddev: 0.0003359980890544033",
            "extra": "mean: 34.84369758621142 msec\nrounds: 29"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeLargeData::test_qrcode",
            "value": 21.285807687457382,
            "unit": "iter/sec",
            "range": "stddev: 0.00016933190974806358",
            "extra": "mean: 46.97965962500206 msec\nrounds: 24"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncGet::test_zerodep",
            "value": 1474.8835995777038,
            "unit": "iter/sec",
            "range": "stddev: 0.00030289290969474783",
            "extra": "mean: 678.0196079787755 usec\nrounds: 727"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncGet::test_httpx",
            "value": 148.10742409195308,
            "unit": "iter/sec",
            "range": "stddev: 0.0018110159963498473",
            "extra": "mean: 6.751856000001364 msec\nrounds: 23"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncPostJSON::test_zerodep",
            "value": 1255.1066637730753,
            "unit": "iter/sec",
            "range": "stddev: 0.00028407609870902866",
            "extra": "mean: 796.745032803683 usec\nrounds: 1006"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncPostJSON::test_httpx",
            "value": 148.10751783020564,
            "unit": "iter/sec",
            "range": "stddev: 0.002208688868656983",
            "extra": "mean: 6.751851726705908 msec\nrounds: 161"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncClientGet::test_zerodep",
            "value": 1519.5626180620545,
            "unit": "iter/sec",
            "range": "stddev: 0.00006208545335130607",
            "extra": "mean: 658.0841013813114 usec\nrounds: 1085"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncClientGet::test_httpx",
            "value": 1003.7109159772092,
            "unit": "iter/sec",
            "range": "stddev: 0.000269349362932396",
            "extra": "mean: 996.3028040064739 usec\nrounds: 699"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncGet::test_zerodep",
            "value": 858.9059946348273,
            "unit": "iter/sec",
            "range": "stddev: 0.00024299852077543338",
            "extra": "mean: 1.1642717669296978 msec\nrounds: 635"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncGet::test_httpx",
            "value": 55.863864908391285,
            "unit": "iter/sec",
            "range": "stddev: 0.0019676230563564967",
            "extra": "mean: 17.900659068968043 msec\nrounds: 58"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncPostJSON::test_zerodep",
            "value": 769.536389364242,
            "unit": "iter/sec",
            "range": "stddev: 0.00025479827496649985",
            "extra": "mean: 1.2994837071007872 msec\nrounds: 676"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncPostJSON::test_httpx",
            "value": 56.057780973969074,
            "unit": "iter/sec",
            "range": "stddev: 0.0019313766068895348",
            "extra": "mean: 17.838736793102083 msec\nrounds: 58"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncStreaming::test_zerodep",
            "value": 1442.800416299009,
            "unit": "iter/sec",
            "range": "stddev: 0.00019486442554714174",
            "extra": "mean: 693.096556324224 usec\nrounds: 1012"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncStreaming::test_httpx",
            "value": 148.44049990248047,
            "unit": "iter/sec",
            "range": "stddev: 0.0023436463283290614",
            "extra": "mean: 6.736705957315965 msec\nrounds: 164"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncStreaming::test_zerodep",
            "value": 831.4689566082102,
            "unit": "iter/sec",
            "range": "stddev: 0.00006636198172075934",
            "extra": "mean: 1.2026907223082317 msec\nrounds: 641"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncStreaming::test_httpx",
            "value": 56.66367317604249,
            "unit": "iter/sec",
            "range": "stddev: 0.0021925175119321305",
            "extra": "mean: 17.647991101692327 msec\nrounds: 59"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncFileUpload::test_zerodep",
            "value": 957.8951839400762,
            "unit": "iter/sec",
            "range": "stddev: 0.0002598320198592128",
            "extra": "mean: 1.0439555566891312 msec\nrounds: 785"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncFileUpload::test_httpx",
            "value": 133.40895575528765,
            "unit": "iter/sec",
            "range": "stddev: 0.002260437646479355",
            "extra": "mean: 7.495748649995448 msec\nrounds: 140"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncFileUpload::test_zerodep",
            "value": 630.3494799056202,
            "unit": "iter/sec",
            "range": "stddev: 0.00033033610010314103",
            "extra": "mean: 1.5864215516600824 msec\nrounds: 542"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncFileUpload::test_httpx",
            "value": 48.68160236010267,
            "unit": "iter/sec",
            "range": "stddev: 0.0025538076299022453",
            "extra": "mean: 20.541641020829598 msec\nrounds: 48"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncGzipDecompression::test_zerodep",
            "value": 1228.6519631436217,
            "unit": "iter/sec",
            "range": "stddev: 0.00020478474974354647",
            "extra": "mean: 813.9001360819917 usec\nrounds: 970"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncGzipDecompression::test_httpx",
            "value": 151.68419527402875,
            "unit": "iter/sec",
            "range": "stddev: 0.002312221000040792",
            "extra": "mean: 6.592644660133679 msec\nrounds: 153"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncClientGet::test_zerodep",
            "value": 847.8424676732194,
            "unit": "iter/sec",
            "range": "stddev: 0.0002776278033295809",
            "extra": "mean: 1.1794643912380975 msec\nrounds: 662"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncClientGet::test_httpx",
            "value": 51.15260348249824,
            "unit": "iter/sec",
            "range": "stddev: 0.0023748817374009894",
            "extra": "mean: 19.54934708928643 msec\nrounds: 56"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5Get::test_zerodep",
            "value": 763.6962420372504,
            "unit": "iter/sec",
            "range": "stddev: 0.0003183336740488812",
            "extra": "mean: 1.3094211349428424 msec\nrounds: 704"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5Get::test_httpx",
            "value": 78.40617116439348,
            "unit": "iter/sec",
            "range": "stddev: 0.002110156201239684",
            "extra": "mean: 12.754098116885586 msec\nrounds: 77"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5PostJSON::test_zerodep",
            "value": 23.699047127674483,
            "unit": "iter/sec",
            "range": "stddev: 0.0005269782581416091",
            "extra": "mean: 42.19578933332949 msec\nrounds: 24"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5PostJSON::test_httpx",
            "value": 78.41862808461664,
            "unit": "iter/sec",
            "range": "stddev: 0.002026499893348555",
            "extra": "mean: 12.752072108695431 msec\nrounds: 46"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncSocks5Get::test_zerodep",
            "value": 514.0500036775028,
            "unit": "iter/sec",
            "range": "stddev: 0.000383568092242728",
            "extra": "mean: 1.94533604288692 msec\nrounds: 443"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncSocks5Get::test_httpx",
            "value": 40.928775166308476,
            "unit": "iter/sec",
            "range": "stddev: 0.0018331059575767822",
            "extra": "mean: 24.432688150002946 msec\nrounds: 40"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5Streaming::test_zerodep",
            "value": 767.8371977451252,
            "unit": "iter/sec",
            "range": "stddev: 0.00035211328752264234",
            "extra": "mean: 1.3023594102195848 msec\nrounds: 685"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5Streaming::test_httpx",
            "value": 75.43410607843333,
            "unit": "iter/sec",
            "range": "stddev: 0.0022945063425848272",
            "extra": "mean: 13.256603040542966 msec\nrounds: 74"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncGet::test_zerodep[N=10]",
            "value": 105.26972986552212,
            "unit": "iter/sec",
            "range": "stddev: 0.0011291401283129341",
            "extra": "mean: 9.499406916665029 msec\nrounds: 72"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncGet::test_zerodep[N=50]",
            "value": 5.995218866670812,
            "unit": "iter/sec",
            "range": "stddev: 0.341947546713557",
            "extra": "mean: 166.79958184000498 msec\nrounds: 25"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncGet::test_httpx[N=10]",
            "value": 11.035507147964443,
            "unit": "iter/sec",
            "range": "stddev: 0.005935020236158662",
            "extra": "mean: 90.61658758333142 msec\nrounds: 12"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncGet::test_httpx[N=50]",
            "value": 2.4739172149609705,
            "unit": "iter/sec",
            "range": "stddev: 0.07198788546206825",
            "extra": "mean: 404.21724459998813 msec\nrounds: 5"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConnectionPoolReuse::test_zerodep",
            "value": 13.902559249655923,
            "unit": "iter/sec",
            "range": "stddev: 0.006500266527659009",
            "extra": "mean: 71.92920253332129 msec\nrounds: 15"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConnectionPoolReuse::test_httpx",
            "value": 9.15506883050318,
            "unit": "iter/sec",
            "range": "stddev: 0.003786750701200105",
            "extra": "mean: 109.22910777777714 msec\nrounds: 9"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncPost::test_zerodep",
            "value": 92.30350012551636,
            "unit": "iter/sec",
            "range": "stddev: 0.0015271194704921422",
            "extra": "mean: 10.83382535483679 msec\nrounds: 93"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncPost::test_httpx",
            "value": 10.729967945651476,
            "unit": "iter/sec",
            "range": "stddev: 0.006348177976258419",
            "extra": "mean: 93.19692333333289 msec\nrounds: 12"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseSmall::test_zerodep",
            "value": 36576.23486751575,
            "unit": "iter/sec",
            "range": "stddev: 0.0000030284000388835867",
            "extra": "mean: 27.340156897563133 usec\nrounds: 14041"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseSmall::test_python_dotenv",
            "value": 773.4332603843286,
            "unit": "iter/sec",
            "range": "stddev: 0.000037280676623829606",
            "extra": "mean: 1.2929363801901763 msec\nrounds: 626"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseMedium::test_zerodep",
            "value": 5209.671051345258,
            "unit": "iter/sec",
            "range": "stddev: 0.000011109487159643788",
            "extra": "mean: 191.95069902576225 usec\nrounds: 2874"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseMedium::test_python_dotenv",
            "value": 144.66057283197858,
            "unit": "iter/sec",
            "range": "stddev: 0.000526966567760903",
            "extra": "mean: 6.9127335833343295 msec\nrounds: 132"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseLarge::test_zerodep",
            "value": 732.8254963135358,
            "unit": "iter/sec",
            "range": "stddev: 0.00007351180594093786",
            "extra": "mean: 1.3645813430761895 msec\nrounds: 650"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseLarge::test_python_dotenv",
            "value": 14.5920027725292,
            "unit": "iter/sec",
            "range": "stddev: 0.00045749806083386684",
            "extra": "mean: 68.53068873332404 msec\nrounds: 15"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadSmall::test_zerodep",
            "value": 25980.55496125306,
            "unit": "iter/sec",
            "range": "stddev: 0.000002786617808988463",
            "extra": "mean: 38.49032484068883 usec\nrounds: 12560"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadSmall::test_pyyaml",
            "value": 3379.780882909909,
            "unit": "iter/sec",
            "range": "stddev: 0.000014304437550987417",
            "extra": "mean: 295.87716915512715 usec\nrounds: 2010"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadMedium::test_zerodep",
            "value": 3788.9332920313404,
            "unit": "iter/sec",
            "range": "stddev: 0.000009763728794348722",
            "extra": "mean: 263.9265257330185 usec\nrounds: 2798"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadMedium::test_pyyaml",
            "value": 524.405181007989,
            "unit": "iter/sec",
            "range": "stddev: 0.00004624523056050959",
            "extra": "mean: 1.9069224260482003 msec\nrounds: 453"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadLarge::test_zerodep",
            "value": 178.08638118488005,
            "unit": "iter/sec",
            "range": "stddev: 0.0001478967679134542",
            "extra": "mean: 5.615252515922887 msec\nrounds: 157"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadLarge::test_pyyaml",
            "value": 20.711001719320816,
            "unit": "iter/sec",
            "range": "stddev: 0.03358980864869777",
            "extra": "mean: 48.28351682608973 msec\nrounds: 23"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpSmall::test_zerodep",
            "value": 46134.89089219303,
            "unit": "iter/sec",
            "range": "stddev: 0.0000025382561317894268",
            "extra": "mean: 21.67556876501079 usec\nrounds: 13677"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpSmall::test_pyyaml",
            "value": 5607.71467516866,
            "unit": "iter/sec",
            "range": "stddev: 0.000014240725845619323",
            "extra": "mean: 178.3257633324441 usec\nrounds: 2269"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpMedium::test_zerodep",
            "value": 7811.843494473149,
            "unit": "iter/sec",
            "range": "stddev: 0.000010074106724088502",
            "extra": "mean: 128.01075709049937 usec\nrounds: 4936"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpMedium::test_pyyaml",
            "value": 1011.1061302006651,
            "unit": "iter/sec",
            "range": "stddev: 0.00003402691059412532",
            "extra": "mean: 989.015861076363 usec\nrounds: 799"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpLarge::test_zerodep",
            "value": 365.1938841582525,
            "unit": "iter/sec",
            "range": "stddev: 0.00009775599423124997",
            "extra": "mean: 2.738271486404908 msec\nrounds: 331"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpLarge::test_pyyaml",
            "value": 48.780326462539136,
            "unit": "iter/sec",
            "range": "stddev: 0.0007972375748250362",
            "extra": "mean: 20.50006780434219 msec\nrounds: 46"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadGithubActions::test_zerodep",
            "value": 1041.2497507910994,
            "unit": "iter/sec",
            "range": "stddev: 0.000059181061465815464",
            "extra": "mean: 960.3843835162894 usec\nrounds: 910"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadGithubActions::test_pyyaml",
            "value": 156.21949397001566,
            "unit": "iter/sec",
            "range": "stddev: 0.000069166211472261",
            "extra": "mean: 6.4012497709916865 msec\nrounds: 131"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadDockerCompose::test_zerodep",
            "value": 894.3604285614009,
            "unit": "iter/sec",
            "range": "stddev: 0.000029247384639708108",
            "extra": "mean: 1.1181174480276623 msec\nrounds: 837"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadDockerCompose::test_pyyaml",
            "value": 135.82894470983783,
            "unit": "iter/sec",
            "range": "stddev: 0.00020316063421495158",
            "extra": "mean: 7.362201054688544 msec\nrounds: 128"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadK8sDeployment::test_zerodep",
            "value": 425.3541559993856,
            "unit": "iter/sec",
            "range": "stddev: 0.0001740085510225586",
            "extra": "mean: 2.3509820837425752 msec\nrounds: 406"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadK8sDeployment::test_pyyaml",
            "value": 62.068241483659335,
            "unit": "iter/sec",
            "range": "stddev: 0.00027501325529306707",
            "extra": "mean: 16.111299049180722 msec\nrounds: 61"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpGithubActions::test_zerodep",
            "value": 2098.6367154376976,
            "unit": "iter/sec",
            "range": "stddev: 0.000021985994920944544",
            "extra": "mean: 476.49981182733535 usec\nrounds: 1674"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpGithubActions::test_pyyaml",
            "value": 292.23175878657145,
            "unit": "iter/sec",
            "range": "stddev: 0.00007629365510345347",
            "extra": "mean: 3.4219415581396135 msec\nrounds: 258"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpDockerCompose::test_zerodep",
            "value": 1910.7396819066812,
            "unit": "iter/sec",
            "range": "stddev: 0.000017895580687121133",
            "extra": "mean: 523.357529792925 usec\nrounds: 1695"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpDockerCompose::test_pyyaml",
            "value": 259.42295001082465,
            "unit": "iter/sec",
            "range": "stddev: 0.00012746906852367904",
            "extra": "mean: 3.8547090762720653 msec\nrounds: 236"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpK8sDeployment::test_zerodep",
            "value": 1198.9000932473612,
            "unit": "iter/sec",
            "range": "stddev: 0.00007442262103749198",
            "extra": "mean: 834.0978582221835 usec\nrounds: 1058"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpK8sDeployment::test_pyyaml",
            "value": 166.82936109734035,
            "unit": "iter/sec",
            "range": "stddev: 0.00010386850881168562",
            "extra": "mean: 5.994148712327247 msec\nrounds: 146"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[100B]",
            "value": 26606.500082746512,
            "unit": "iter/sec",
            "range": "stddev: 0.0000074042773360933265",
            "extra": "mean: 37.584800589705104 usec\nrounds: 14247"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[500B]",
            "value": 5720.848720848698,
            "unit": "iter/sec",
            "range": "stddev: 0.000006832533691754799",
            "extra": "mean: 174.79923850383662 usec\nrounds: 4545"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[1KB]",
            "value": 2859.9877017823774,
            "unit": "iter/sec",
            "range": "stddev: 0.00002751406704527272",
            "extra": "mean: 349.65185317992393 usec\nrounds: 2704"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[5KB]",
            "value": 559.6695586556217,
            "unit": "iter/sec",
            "range": "stddev: 0.000035415131168190396",
            "extra": "mean: 1.786768611110622 msec\nrounds: 522"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[10KB]",
            "value": 272.7832439264573,
            "unit": "iter/sec",
            "range": "stddev: 0.00007016839494711857",
            "extra": "mean: 3.665914319391264 msec\nrounds: 263"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[50KB]",
            "value": 53.80726133274463,
            "unit": "iter/sec",
            "range": "stddev: 0.0003666461689157294",
            "extra": "mean: 18.584852215688702 msec\nrounds: 51"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[100KB]",
            "value": 22.751958502804573,
            "unit": "iter/sec",
            "range": "stddev: 0.03156995077540226",
            "extra": "mean: 43.952260192314114 msec\nrounds: 26"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[500KB]",
            "value": 4.431326925016276,
            "unit": "iter/sec",
            "range": "stddev: 0.07205643141933134",
            "extra": "mean: 225.66604019998522 msec\nrounds: 5"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[100B]",
            "value": 4137.299965532102,
            "unit": "iter/sec",
            "range": "stddev: 0.00001269607913218038",
            "extra": "mean: 241.70352846808606 usec\nrounds: 2617"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[500B]",
            "value": 936.8300406146446,
            "unit": "iter/sec",
            "range": "stddev: 0.000023947819541239247",
            "extra": "mean: 1.067429476689187 msec\nrounds: 858"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[1KB]",
            "value": 472.33578774026785,
            "unit": "iter/sec",
            "range": "stddev: 0.00012294010801208903",
            "extra": "mean: 2.1171379047608583 msec\nrounds: 420"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[5KB]",
            "value": 92.87070728726141,
            "unit": "iter/sec",
            "range": "stddev: 0.00020390003527656948",
            "extra": "mean: 10.767657846158826 msec\nrounds: 91"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[10KB]",
            "value": 45.46494443544071,
            "unit": "iter/sec",
            "range": "stddev: 0.00029266639275052705",
            "extra": "mean: 21.994968044445308 msec\nrounds: 45"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[50KB]",
            "value": 7.85789984168714,
            "unit": "iter/sec",
            "range": "stddev: 0.054672652465441715",
            "extra": "mean: 127.26046655556425 msec\nrounds: 9"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[100KB]",
            "value": 4.004548064549506,
            "unit": "iter/sec",
            "range": "stddev: 0.0695724708815168",
            "extra": "mean: 249.71606880001218 msec\nrounds: 5"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[500KB]",
            "value": 0.7665265453024687,
            "unit": "iter/sec",
            "range": "stddev: 0.07587940113355407",
            "extra": "mean: 1.304586261399993 sec\nrounds: 5"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[100B]",
            "value": 46766.177684660244,
            "unit": "iter/sec",
            "range": "stddev: 0.000002255570110133812",
            "extra": "mean: 21.38297482302065 usec\nrounds: 22044"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[500B]",
            "value": 10148.783481563649,
            "unit": "iter/sec",
            "range": "stddev: 0.000005063415082917881",
            "extra": "mean: 98.53397718225115 usec\nrounds: 8502"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[1KB]",
            "value": 5106.118848885203,
            "unit": "iter/sec",
            "range": "stddev: 0.00000719759256461451",
            "extra": "mean: 195.8434634200349 usec\nrounds: 4292"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[5KB]",
            "value": 1015.5563169424038,
            "unit": "iter/sec",
            "range": "stddev: 0.00004141917953324156",
            "extra": "mean: 984.6819751077516 usec\nrounds: 924"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[10KB]",
            "value": 510.1204643360561,
            "unit": "iter/sec",
            "range": "stddev: 0.00012685526290545857",
            "extra": "mean: 1.96032127686064 msec\nrounds: 484"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[50KB]",
            "value": 99.96750923340096,
            "unit": "iter/sec",
            "range": "stddev: 0.0005332609240040144",
            "extra": "mean: 10.00325013265292 msec\nrounds: 98"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[100KB]",
            "value": 49.521679435248345,
            "unit": "iter/sec",
            "range": "stddev: 0.001111368902237752",
            "extra": "mean: 20.193176229161242 msec\nrounds: 48"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[500KB]",
            "value": 10.01484916708286,
            "unit": "iter/sec",
            "range": "stddev: 0.002223051947761212",
            "extra": "mean: 99.85172849999913 msec\nrounds: 10"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[100B]",
            "value": 6523.487926772402,
            "unit": "iter/sec",
            "range": "stddev: 0.00000935679443615232",
            "extra": "mean: 153.29222821061703 usec\nrounds: 3878"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[500B]",
            "value": 1685.6813450854581,
            "unit": "iter/sec",
            "range": "stddev: 0.00005735786072969266",
            "extra": "mean: 593.231931358476 usec\nrounds: 1384"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[1KB]",
            "value": 868.8320584868569,
            "unit": "iter/sec",
            "range": "stddev: 0.00006832485595154875",
            "extra": "mean: 1.1509704208447176 msec\nrounds: 758"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[5KB]",
            "value": 174.65457084284938,
            "unit": "iter/sec",
            "range": "stddev: 0.00011858768543020811",
            "extra": "mean: 5.725587341769484 msec\nrounds: 158"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[10KB]",
            "value": 85.48716211353337,
            "unit": "iter/sec",
            "range": "stddev: 0.0001742897450789746",
            "extra": "mean: 11.697662845234293 msec\nrounds: 84"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[50KB]",
            "value": 14.024865855751319,
            "unit": "iter/sec",
            "range": "stddev: 0.039979887700675384",
            "extra": "mean: 71.30192975000327 msec\nrounds: 16"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[100KB]",
            "value": 7.02812174389038,
            "unit": "iter/sec",
            "range": "stddev: 0.0577572259751526",
            "extra": "mean: 142.28552612500067 msec\nrounds: 8"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[500KB]",
            "value": 1.3609317869891147,
            "unit": "iter/sec",
            "range": "stddev: 0.06917539583360191",
            "extra": "mean: 734.7906849999958 msec\nrounds: 5"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadSmall::test_zerodep",
            "value": 46018.07355307932,
            "unit": "iter/sec",
            "range": "stddev: 0.0000026840757952736203",
            "extra": "mean: 21.730592412708347 usec\nrounds: 12152"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadSmall::test_commentjson",
            "value": 805.2059857820999,
            "unit": "iter/sec",
            "range": "stddev: 0.00009688747744163986",
            "extra": "mean: 1.2419182391306938 msec\nrounds: 644"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadMedium::test_zerodep",
            "value": 9713.567735599618,
            "unit": "iter/sec",
            "range": "stddev: 0.000006199297505332566",
            "extra": "mean: 102.94878537111164 usec\nrounds: 5619"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadMedium::test_commentjson",
            "value": 109.39763483862548,
            "unit": "iter/sec",
            "range": "stddev: 0.00019386346330467355",
            "extra": "mean: 9.140965446603293 msec\nrounds: 103"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadLarge::test_zerodep",
            "value": 480.00616533325376,
            "unit": "iter/sec",
            "range": "stddev: 0.00007692780343901067",
            "extra": "mean: 2.0833065744181227 msec\nrounds: 430"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadLarge::test_commentjson",
            "value": 4.47022749477222,
            "unit": "iter/sec",
            "range": "stddev: 0.06844234607728716",
            "extra": "mean: 223.7022614999944 msec\nrounds: 6"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadPlainJson::test_zerodep",
            "value": 16384.34847242263,
            "unit": "iter/sec",
            "range": "stddev: 0.000004278234307078975",
            "extra": "mean: 61.033858116674786 usec\nrounds: 12468"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadPlainJson::test_stdlib",
            "value": 16707.41667037847,
            "unit": "iter/sec",
            "range": "stddev: 0.0000038334452878291225",
            "extra": "mean: 59.85365779336532 usec\nrounds: 13524"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadVscodeSettings::test_zerodep",
            "value": 1771.0061635474867,
            "unit": "iter/sec",
            "range": "stddev: 0.00001876907215766085",
            "extra": "mean: 564.650773432041 usec\nrounds: 1483"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadVscodeSettings::test_commentjson",
            "value": 32.26779423193872,
            "unit": "iter/sec",
            "range": "stddev: 0.00042399512734949633",
            "extra": "mean: 30.990652562492116 msec\nrounds: 32"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadTsconfig::test_zerodep",
            "value": 3771.592659833808,
            "unit": "iter/sec",
            "range": "stddev: 0.000013859898435324825",
            "extra": "mean: 265.1399793645966 usec\nrounds: 3150"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadTsconfig::test_commentjson",
            "value": 59.81413279326509,
            "unit": "iter/sec",
            "range": "stddev: 0.0006824721738770264",
            "extra": "mean: 16.7184568813576 msec\nrounds: 59"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadEslintConfig::test_zerodep",
            "value": 1243.5088666662425,
            "unit": "iter/sec",
            "range": "stddev: 0.00002618958824137926",
            "extra": "mean: 804.1760109688063 usec\nrounds: 1094"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadEslintConfig::test_commentjson",
            "value": 15.95781104152738,
            "unit": "iter/sec",
            "range": "stddev: 0.03884078468825821",
            "extra": "mean: 62.66523631578773 msec\nrounds: 19"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlSmall::test_zerodep",
            "value": 108710.78287166903,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012995744769531954",
            "extra": "mean: 9.198719515988406 usec\nrounds: 38184"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlSmall::test_jsonlines",
            "value": 32973.782574382516,
            "unit": "iter/sec",
            "range": "stddev: 0.00000446972296195023",
            "extra": "mean: 30.327124215858223 usec\nrounds: 4146"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlSmall::test_ndjson",
            "value": 92389.63200018817,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016264240667044073",
            "extra": "mean: 10.823725328811392 usec\nrounds: 23337"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlMedium::test_zerodep",
            "value": 10048.801866474925,
            "unit": "iter/sec",
            "range": "stddev: 0.000007769119798559234",
            "extra": "mean: 99.51435139110725 usec\nrounds: 5427"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlMedium::test_jsonlines",
            "value": 3479.0529829816533,
            "unit": "iter/sec",
            "range": "stddev: 0.000010879727361823817",
            "extra": "mean: 287.4345417823933 usec\nrounds: 2525"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlMedium::test_ndjson",
            "value": 9957.944281991573,
            "unit": "iter/sec",
            "range": "stddev: 0.000006844455599943092",
            "extra": "mean: 100.4223333332411 usec\nrounds: 6360"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlLarge::test_zerodep",
            "value": 508.06726424806504,
            "unit": "iter/sec",
            "range": "stddev: 0.00886652442960736",
            "extra": "mean: 1.9682433220333355 msec\nrounds: 354"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlLarge::test_jsonlines",
            "value": 248.5497181907517,
            "unit": "iter/sec",
            "range": "stddev: 0.00959037817095333",
            "extra": "mean: 4.023339906716535 msec\nrounds: 268"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlLarge::test_ndjson",
            "value": 566.6387593728606,
            "unit": "iter/sec",
            "range": "stddev: 0.006434649667565268",
            "extra": "mean: 1.7647927951606612 msec\nrounds: 620"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestRepair::test_fast_path",
            "value": 1815.8299868042009,
            "unit": "iter/sec",
            "range": "stddev: 0.00001975475364326686",
            "extra": "mean: 550.7123504221703 usec\nrounds: 1658"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestRepair::test_repair_damaged",
            "value": 228.78327243992038,
            "unit": "iter/sec",
            "range": "stddev: 0.00007920030496797173",
            "extra": "mean: 4.370948930554374 msec\nrounds: 216"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestSimpleLog::test_zerodep",
            "value": 97483.41580270142,
            "unit": "iter/sec",
            "range": "stddev: 0.000003349289595646666",
            "extra": "mean: 10.258155110443806 usec\nrounds: 14783"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestSimpleLog::test_structlog",
            "value": 75196.65163108688,
            "unit": "iter/sec",
            "range": "stddev: 0.000004771549786997901",
            "extra": "mean: 13.298464470279582 usec\nrounds: 15480"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestBoundLog::test_zerodep",
            "value": 86086.9946259144,
            "unit": "iter/sec",
            "range": "stddev: 0.0000019667717375401036",
            "extra": "mean: 11.616156474568973 usec\nrounds: 17383"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestBoundLog::test_structlog",
            "value": 48321.1839265957,
            "unit": "iter/sec",
            "range": "stddev: 0.000006689753287010557",
            "extra": "mean: 20.694857177321886 usec\nrounds: 16559"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestJSONRendering::test_zerodep",
            "value": 106329.54593160984,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013293598465192676",
            "extra": "mean: 9.404723694044462 usec\nrounds: 20271"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestJSONRendering::test_structlog",
            "value": 85663.6614566507,
            "unit": "iter/sec",
            "range": "stddev: 0.000003887993451610607",
            "extra": "mean: 11.673561262683602 usec\nrounds: 25913"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestBindAndLog::test_zerodep",
            "value": 88974.17189710867,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017902020696631199",
            "extra": "mean: 11.239216715120632 usec\nrounds: 19228"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestBindAndLog::test_structlog",
            "value": 44466.92890125827,
            "unit": "iter/sec",
            "range": "stddev: 0.000017132821061198825",
            "extra": "mean: 22.48862299936579 usec\nrounds: 14061"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestDecoratorOverhead::test_zerodep",
            "value": 3877142.7293973635,
            "unit": "iter/sec",
            "range": "stddev: 4.00722918185678e-8",
            "extra": "mean: 257.92189501247304 nsec\nrounds: 188680"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestDecoratorOverhead::test_tenacity",
            "value": 51461.244538985506,
            "unit": "iter/sec",
            "range": "stddev: 0.000020401056727602128",
            "extra": "mean: 19.432099028278063 usec\nrounds: 10502"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestRetryWithFailures::test_zerodep",
            "value": 8003.010952968861,
            "unit": "iter/sec",
            "range": "stddev: 0.00000774863532191419",
            "extra": "mean: 124.9529715599142 usec\nrounds: 7841"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestRetryWithFailures::test_tenacity",
            "value": 4698.829458991297,
            "unit": "iter/sec",
            "range": "stddev: 0.000028415633329680015",
            "extra": "mean: 212.81896028094434 usec\nrounds: 3273"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestBackoffCalculation::test_zerodep",
            "value": 258340.6643362965,
            "unit": "iter/sec",
            "range": "stddev: 0.000001224420203600916",
            "extra": "mean: 3.8708578944360235 usec\nrounds: 29091"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestBackoffCalculation::test_tenacity",
            "value": 70966.1020301608,
            "unit": "iter/sec",
            "range": "stddev: 0.000001490737103560676",
            "extra": "mean: 14.091234707734085 usec\nrounds: 36309"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_small_ours",
            "value": 119984.92867984368,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014688928248628225",
            "extra": "mean: 8.334380084254619 usec\nrounds: 14260"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_small_ref",
            "value": 123024.96639970166,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015611106399347376",
            "extra": "mean: 8.128431401078807 usec\nrounds: 30292"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_medium_ours",
            "value": 5531.254106722762,
            "unit": "iter/sec",
            "range": "stddev: 0.000006886722499475481",
            "extra": "mean: 180.7908262223184 usec\nrounds: 2883"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_medium_ref",
            "value": 5562.472846885032,
            "unit": "iter/sec",
            "range": "stddev: 0.000009554290311028679",
            "extra": "mean: 179.7761584687999 usec\nrounds: 4493"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_large_ours",
            "value": 927.444118862637,
            "unit": "iter/sec",
            "range": "stddev: 0.00002076647406152085",
            "extra": "mean: 1.0782320785281827 msec\nrounds: 815"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_large_ref",
            "value": 928.8571122475263,
            "unit": "iter/sec",
            "range": "stddev: 0.000028508396280405302",
            "extra": "mean: 1.0765918533802594 msec\nrounds: 873"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_small_ours",
            "value": 82763.19281798793,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015752295889137835",
            "extra": "mean: 12.082665807724347 usec\nrounds: 17080"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_small_ref",
            "value": 85306.25599733196,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013582209675614413",
            "extra": "mean: 11.722469686528921 usec\nrounds: 14086"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_medium_ours",
            "value": 7516.5260421760595,
            "unit": "iter/sec",
            "range": "stddev: 0.000007700156687110316",
            "extra": "mean: 133.04018297666892 usec\nrounds: 4629"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_medium_ref",
            "value": 7672.198275878669,
            "unit": "iter/sec",
            "range": "stddev: 0.000006841664269247378",
            "extra": "mean: 130.34073990814238 usec\nrounds: 4806"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_large_ours",
            "value": 1034.0020312557656,
            "unit": "iter/sec",
            "range": "stddev: 0.000028795905674018177",
            "extra": "mean: 967.1160885298541 usec\nrounds: 802"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_large_ref",
            "value": 1075.894203015645,
            "unit": "iter/sec",
            "range": "stddev: 0.000018816511083426737",
            "extra": "mean: 929.4594182188921 usec\nrounds: 966"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestSmallTable::test_zerodep",
            "value": 19219.548630269648,
            "unit": "iter/sec",
            "range": "stddev: 0.000003856013042797325",
            "extra": "mean: 52.0303582168969 usec\nrounds: 7247"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestSmallTable::test_reference",
            "value": 6064.809020958416,
            "unit": "iter/sec",
            "range": "stddev: 0.0000111783738704965",
            "extra": "mean: 164.88565370224484 usec\nrounds: 1337"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestMediumTable::test_zerodep",
            "value": 2578.4296421209833,
            "unit": "iter/sec",
            "range": "stddev: 0.000012925842387176655",
            "extra": "mean: 387.83295990090033 usec\nrounds: 2020"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestMediumTable::test_reference",
            "value": 563.6012524086582,
            "unit": "iter/sec",
            "range": "stddev: 0.00007820429730189338",
            "extra": "mean: 1.7743040770869616 msec\nrounds: 467"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestLargeTable::test_zerodep",
            "value": 168.41745205608817,
            "unit": "iter/sec",
            "range": "stddev: 0.00014465374881591635",
            "extra": "mean: 5.937626937064511 msec\nrounds: 143"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestLargeTable::test_reference",
            "value": 36.66658371429888,
            "unit": "iter/sec",
            "range": "stddev: 0.00028280484965643",
            "extra": "mean: 27.272788972975132 msec\nrounds: 37"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSmall::test_zerodep",
            "value": 3705.6717505714737,
            "unit": "iter/sec",
            "range": "stddev: 0.000034719341471180065",
            "extra": "mean: 269.8566055792136 usec\nrounds: 1828"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSmall::test_beautifulsoup4",
            "value": 1335.1428557163467,
            "unit": "iter/sec",
            "range": "stddev: 0.00009172305644395613",
            "extra": "mean: 748.9835231627466 usec\nrounds: 734"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestMedium::test_zerodep",
            "value": 382.64912735754876,
            "unit": "iter/sec",
            "range": "stddev: 0.008428724241365313",
            "extra": "mean: 2.6133601999975196 msec\nrounds: 420"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestMedium::test_beautifulsoup4",
            "value": 169.1740796122299,
            "unit": "iter/sec",
            "range": "stddev: 0.0006460376005587388",
            "extra": "mean: 5.91107102395436 msec\nrounds: 167"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestLarge::test_zerodep",
            "value": 35.55068026693405,
            "unit": "iter/sec",
            "range": "stddev: 0.0393526148374556",
            "extra": "mean: 28.12885695833245 msec\nrounds: 48"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestLarge::test_beautifulsoup4",
            "value": 11.464042289063611,
            "unit": "iter/sec",
            "range": "stddev: 0.07513380615758536",
            "extra": "mean: 87.22926650000001 msec\nrounds: 18"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeSmall::test_zerodep",
            "value": 3668.9060387900886,
            "unit": "iter/sec",
            "range": "stddev: 0.00003596422616626804",
            "extra": "mean: 272.56080952396763 usec\nrounds: 2730"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeSmall::test_beautifulsoup4",
            "value": 1038.6480547083759,
            "unit": "iter/sec",
            "range": "stddev: 0.0000920595319870241",
            "extra": "mean: 962.7900379409779 usec\nrounds: 738"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeMedium::test_zerodep",
            "value": 445.3194481838636,
            "unit": "iter/sec",
            "range": "stddev: 0.0003860939111217196",
            "extra": "mean: 2.245578997455148 msec\nrounds: 393"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeMedium::test_beautifulsoup4",
            "value": 129.2191325151861,
            "unit": "iter/sec",
            "range": "stddev: 0.0006478811764467231",
            "extra": "mean: 7.738792085471384 msec\nrounds: 117"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeLarge::test_zerodep",
            "value": 34.52721488363977,
            "unit": "iter/sec",
            "range": "stddev: 0.040473685053685905",
            "extra": "mean: 28.962660422223507 msec\nrounds: 45"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeLarge::test_beautifulsoup4",
            "value": 10.040367044694305,
            "unit": "iter/sec",
            "range": "stddev: 0.06991863879597222",
            "extra": "mean: 99.59795249999713 msec\nrounds: 14"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsSmall::test_zerodep",
            "value": 3431.6717352783457,
            "unit": "iter/sec",
            "range": "stddev: 0.000033534854395062533",
            "extra": "mean: 291.4031635717888 usec\nrounds: 2262"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsSmall::test_beautifulsoup4",
            "value": 1161.4096319062605,
            "unit": "iter/sec",
            "range": "stddev: 0.00009418597569957495",
            "extra": "mean: 861.0226508614936 usec\nrounds: 928"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsMedium::test_zerodep",
            "value": 444.23164267981565,
            "unit": "iter/sec",
            "range": "stddev: 0.0002866690648285492",
            "extra": "mean: 2.2510778250003227 msec\nrounds: 400"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsMedium::test_beautifulsoup4",
            "value": 124.38960582169334,
            "unit": "iter/sec",
            "range": "stddev: 0.018571693235000485",
            "extra": "mean: 8.03925692499945 msec\nrounds: 120"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsLarge::test_zerodep",
            "value": 32.706727055575186,
            "unit": "iter/sec",
            "range": "stddev: 0.041716837228044236",
            "extra": "mean: 30.574749906977928 msec\nrounds: 43"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsLarge::test_beautifulsoup4",
            "value": 11.614812649874716,
            "unit": "iter/sec",
            "range": "stddev: 0.0707731394698501",
            "extra": "mean: 86.09695482352757 msec\nrounds: 17"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectSmall::test_zerodep",
            "value": 2396.480204940601,
            "unit": "iter/sec",
            "range": "stddev: 0.00004513123200233073",
            "extra": "mean: 417.2786397060124 usec\nrounds: 1768"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectSmall::test_beautifulsoup4",
            "value": 826.7838274572435,
            "unit": "iter/sec",
            "range": "stddev: 0.00007649101003047718",
            "extra": "mean: 1.2095059999848803 msec\nrounds: 7"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectMedium::test_zerodep",
            "value": 323.698131129139,
            "unit": "iter/sec",
            "range": "stddev: 0.000477294279075263",
            "extra": "mean: 3.0892980336702993 msec\nrounds: 297"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectMedium::test_beautifulsoup4",
            "value": 117.35139227052949,
            "unit": "iter/sec",
            "range": "stddev: 0.0007614074147192889",
            "extra": "mean: 8.521415729731658 msec\nrounds: 111"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectLarge::test_zerodep",
            "value": 24.7112138070111,
            "unit": "iter/sec",
            "range": "stddev: 0.04676146159532499",
            "extra": "mean: 40.46745772222159 msec\nrounds: 36"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectLarge::test_beautifulsoup4",
            "value": 9.022378122562133,
            "unit": "iter/sec",
            "range": "stddev: 0.0746876882203898",
            "extra": "mean: 110.8355232307671 msec\nrounds: 13"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectSmall::test_zerodep",
            "value": 2045.08184161698,
            "unit": "iter/sec",
            "range": "stddev: 0.0000427669707125177",
            "extra": "mean: 488.97798594179113 usec\nrounds: 1565"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectSmall::test_beautifulsoup4",
            "value": 647.452586924076,
            "unit": "iter/sec",
            "range": "stddev: 0.00010278824783107629",
            "extra": "mean: 1.54451464122 msec\nrounds: 393"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectMedium::test_zerodep",
            "value": 242.2450176546781,
            "unit": "iter/sec",
            "range": "stddev: 0.00046951008140151446",
            "extra": "mean: 4.12805187772946 msec\nrounds: 229"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectMedium::test_beautifulsoup4",
            "value": 89.1206305735205,
            "unit": "iter/sec",
            "range": "stddev: 0.0008459947087214067",
            "extra": "mean: 11.220746459766632 msec\nrounds: 87"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectLarge::test_zerodep",
            "value": 8.544026375094191,
            "unit": "iter/sec",
            "range": "stddev: 0.06383970856856944",
            "extra": "mean: 117.04083720001108 msec\nrounds: 10"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectLarge::test_beautifulsoup4",
            "value": 7.829590497423079,
            "unit": "iter/sec",
            "range": "stddev: 0.0644064530874777",
            "extra": "mean: 127.72060050000391 msec\nrounds: 10"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseBlogPost::test_zerodep",
            "value": 318.036660607461,
            "unit": "iter/sec",
            "range": "stddev: 0.0005008461279851638",
            "extra": "mean: 3.1442915986162268 msec\nrounds: 289"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseBlogPost::test_beautifulsoup4",
            "value": 91.25671904411509,
            "unit": "iter/sec",
            "range": "stddev: 0.021320220454090873",
            "extra": "mean: 10.958097228069121 msec\nrounds: 114"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseDocsPage::test_zerodep",
            "value": 219.96690752228636,
            "unit": "iter/sec",
            "range": "stddev: 0.000610574818273779",
            "extra": "mean: 4.546138377195139 msec\nrounds: 228"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseDocsPage::test_beautifulsoup4",
            "value": 60.794134727064645,
            "unit": "iter/sec",
            "range": "stddev: 0.02657620200755955",
            "extra": "mean: 16.44895522387976 msec\nrounds: 67"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseEcommerce::test_zerodep",
            "value": 150.6452367482661,
            "unit": "iter/sec",
            "range": "stddev: 0.0007769713752628152",
            "extra": "mean: 6.638112306670791 msec\nrounds: 150"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseEcommerce::test_beautifulsoup4",
            "value": 44.761840509476265,
            "unit": "iter/sec",
            "range": "stddev: 0.03035978784781045",
            "extra": "mean: 22.340457600001855 msec\nrounds: 50"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSerializeBlogPost::test_zerodep",
            "value": 245.12106277416467,
            "unit": "iter/sec",
            "range": "stddev: 0.013386401108537707",
            "extra": "mean: 4.07961677663466 msec\nrounds: 291"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSerializeBlogPost::test_beautifulsoup4",
            "value": 83.41725699785118,
            "unit": "iter/sec",
            "range": "stddev: 0.0008548389768037395",
            "extra": "mean: 11.9879271506825 msec\nrounds: 73"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSerializeEcommerce::test_zerodep",
            "value": 144.73170721598498,
            "unit": "iter/sec",
            "range": "stddev: 0.0007950175038112146",
            "extra": "mean: 6.90933603448543 msec\nrounds: 145"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSerializeEcommerce::test_beautifulsoup4",
            "value": 32.815325572250856,
            "unit": "iter/sec",
            "range": "stddev: 0.03563959992051761",
            "extra": "mean: 30.47356631578312 msec\nrounds: 38"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSelectEcommerce::test_zerodep",
            "value": 107.70441412449365,
            "unit": "iter/sec",
            "range": "stddev: 0.0007576080385016605",
            "extra": "mean: 9.284670532111317 msec\nrounds: 109"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSelectEcommerce::test_beautifulsoup4",
            "value": 31.433707401597996,
            "unit": "iter/sec",
            "range": "stddev: 0.03598721530528544",
            "extra": "mean: 31.81298302564091 msec\nrounds: 39"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSelectDocsPage::test_zerodep",
            "value": 152.10567748127414,
            "unit": "iter/sec",
            "range": "stddev: 0.0005948386827480315",
            "extra": "mean: 6.57437655555698 msec\nrounds: 153"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSelectDocsPage::test_beautifulsoup4",
            "value": 41.56063640911691,
            "unit": "iter/sec",
            "range": "stddev: 0.03264721480207252",
            "extra": "mean: 24.061229239998738 msec\nrounds: 50"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[5nodes]",
            "value": 3748.6759798450566,
            "unit": "iter/sec",
            "range": "stddev: 0.000044495491543153565",
            "extra": "mean: 266.7608524653904 usec\nrounds: 2474"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[25nodes]",
            "value": 905.4884668564966,
            "unit": "iter/sec",
            "range": "stddev: 0.0001622757655180121",
            "extra": "mean: 1.1043762969964825 msec\nrounds: 899"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[50nodes]",
            "value": 446.2257258444642,
            "unit": "iter/sec",
            "range": "stddev: 0.00048142809961388853",
            "extra": "mean: 2.2410182606741023 msec\nrounds: 445"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[250nodes]",
            "value": 67.46754344565797,
            "unit": "iter/sec",
            "range": "stddev: 0.031572900682260666",
            "extra": "mean: 14.821941765309038 msec\nrounds: 98"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[500nodes]",
            "value": 34.44983062333489,
            "unit": "iter/sec",
            "range": "stddev: 0.04188013052795917",
            "extra": "mean: 29.027718914897697 msec\nrounds: 47"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[2500nodes]",
            "value": 6.19452956732984,
            "unit": "iter/sec",
            "range": "stddev: 0.09965351977801319",
            "extra": "mean: 161.43275919999382 msec\nrounds: 10"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[5000nodes]",
            "value": 3.133809622631108,
            "unit": "iter/sec",
            "range": "stddev: 0.11169244180249414",
            "extra": "mean: 319.1004305999968 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[25000nodes]",
            "value": 0.6579571224318422,
            "unit": "iter/sec",
            "range": "stddev: 0.10122803487610645",
            "extra": "mean: 1.5198558779999984 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[5nodes]",
            "value": 1369.633034670878,
            "unit": "iter/sec",
            "range": "stddev: 0.00009839902642066461",
            "extra": "mean: 730.1225764025905 usec\nrounds: 1034"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[25nodes]",
            "value": 316.15395553532903,
            "unit": "iter/sec",
            "range": "stddev: 0.000685605907365257",
            "extra": "mean: 3.1630159373041713 msec\nrounds: 319"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[50nodes]",
            "value": 163.82333015696915,
            "unit": "iter/sec",
            "range": "stddev: 0.0007946955966043269",
            "extra": "mean: 6.104136688235057 msec\nrounds: 170"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[250nodes]",
            "value": 25.865750558993177,
            "unit": "iter/sec",
            "range": "stddev: 0.057477092334664866",
            "extra": "mean: 38.66116305882 msec\nrounds: 34"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[500nodes]",
            "value": 12.703099088986779,
            "unit": "iter/sec",
            "range": "stddev: 0.06917343497576903",
            "extra": "mean: 78.72094777777268 msec\nrounds: 18"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[2500nodes]",
            "value": 2.489939342816778,
            "unit": "iter/sec",
            "range": "stddev: 0.11576150226284818",
            "extra": "mean: 401.6162091999945 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[5000nodes]",
            "value": 1.2865823373769225,
            "unit": "iter/sec",
            "range": "stddev: 0.007749717421096476",
            "extra": "mean: 777.2530143999916 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[25000nodes]",
            "value": 0.26560863354378383,
            "unit": "iter/sec",
            "range": "stddev: 0.20247561642438966",
            "extra": "mean: 3.7649378585999784 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[5nodes]",
            "value": 3612.6100822455523,
            "unit": "iter/sec",
            "range": "stddev: 0.00003777234381158359",
            "extra": "mean: 276.8081739334605 usec\nrounds: 2179"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[25nodes]",
            "value": 860.2686269610158,
            "unit": "iter/sec",
            "range": "stddev: 0.00015565533777330118",
            "extra": "mean: 1.1624276053546194 msec\nrounds: 859"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[50nodes]",
            "value": 436.46977384623193,
            "unit": "iter/sec",
            "range": "stddev: 0.00041128942406691815",
            "extra": "mean: 2.2911093961624465 msec\nrounds: 313"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[250nodes]",
            "value": 88.64343587155994,
            "unit": "iter/sec",
            "range": "stddev: 0.0007292369598645497",
            "extra": "mean: 11.281151166669032 msec\nrounds: 90"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[500nodes]",
            "value": 28.27789281876644,
            "unit": "iter/sec",
            "range": "stddev: 0.07155437499846892",
            "extra": "mean: 35.363313893613615 msec\nrounds: 47"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[2500nodes]",
            "value": 6.107917609124734,
            "unit": "iter/sec",
            "range": "stddev: 0.09687955324561204",
            "extra": "mean: 163.72192029998587 msec\nrounds: 10"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[5000nodes]",
            "value": 3.042879818754287,
            "unit": "iter/sec",
            "range": "stddev: 0.11175806493356027",
            "extra": "mean: 328.6360485999694 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[25000nodes]",
            "value": 0.6210972075947689,
            "unit": "iter/sec",
            "range": "stddev: 0.1025894085269467",
            "extra": "mean: 1.6100539300000265 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[5nodes]",
            "value": 1043.2393751790403,
            "unit": "iter/sec",
            "range": "stddev: 0.00008367545232930976",
            "extra": "mean: 958.5527768527528 usec\nrounds: 838"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[25nodes]",
            "value": 245.93285874762768,
            "unit": "iter/sec",
            "range": "stddev: 0.000600387947485887",
            "extra": "mean: 4.066150432651961 msec\nrounds: 245"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[50nodes]",
            "value": 126.81337585620882,
            "unit": "iter/sec",
            "range": "stddev: 0.0007226569033895688",
            "extra": "mean: 7.885603496068745 msec\nrounds: 127"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[250nodes]",
            "value": 27.259008419550995,
            "unit": "iter/sec",
            "range": "stddev: 0.0006473687836022213",
            "extra": "mean: 36.68512018517773 msec\nrounds: 27"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[500nodes]",
            "value": 10.847451200673987,
            "unit": "iter/sec",
            "range": "stddev: 0.06228684400550387",
            "extra": "mean: 92.18755461539821 msec\nrounds: 13"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[2500nodes]",
            "value": 1.9856063664538948,
            "unit": "iter/sec",
            "range": "stddev: 0.12499115979665121",
            "extra": "mean: 503.6244931999818 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[5000nodes]",
            "value": 1.0340076132962963,
            "unit": "iter/sec",
            "range": "stddev: 0.017105715324511928",
            "extra": "mean: 967.1108676000131 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[25000nodes]",
            "value": 0.21972727025033498,
            "unit": "iter/sec",
            "range": "stddev: 0.09460114946200261",
            "extra": "mean: 4.551096451800004 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[5nodes]",
            "value": 2362.4959662164756,
            "unit": "iter/sec",
            "range": "stddev: 0.00004499205538381425",
            "extra": "mean: 423.2811459997938 usec\nrounds: 1774"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[25nodes]",
            "value": 639.0443992099985,
            "unit": "iter/sec",
            "range": "stddev: 0.0001606041627558947",
            "extra": "mean: 1.5648364984283147 msec\nrounds: 636"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[50nodes]",
            "value": 329.8781867922353,
            "unit": "iter/sec",
            "range": "stddev: 0.00039910342636529544",
            "extra": "mean: 3.031422021941155 msec\nrounds: 319"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[250nodes]",
            "value": 48.02064919832177,
            "unit": "iter/sec",
            "range": "stddev: 0.0525722465966351",
            "extra": "mean: 20.824374861532444 msec\nrounds: 65"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[500nodes]",
            "value": 24.835052617122404,
            "unit": "iter/sec",
            "range": "stddev: 0.049425671650332764",
            "extra": "mean: 40.26566866665525 msec\nrounds: 36"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[2500nodes]",
            "value": 4.782267739269377,
            "unit": "iter/sec",
            "range": "stddev: 0.10276323281875084",
            "extra": "mean: 209.10581642858364 msec\nrounds: 7"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[5000nodes]",
            "value": 2.297471927828038,
            "unit": "iter/sec",
            "range": "stddev: 0.11819029120214829",
            "extra": "mean: 435.26103100000455 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[25000nodes]",
            "value": 0.5004970969198563,
            "unit": "iter/sec",
            "range": "stddev: 0.13650827352445788",
            "extra": "mean: 1.9980135871999436 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[5nodes]",
            "value": 857.8328649902843,
            "unit": "iter/sec",
            "range": "stddev: 0.0001174263246157527",
            "extra": "mean: 1.1657282447570085 msec\nrounds: 715"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[25nodes]",
            "value": 213.5660114716688,
            "unit": "iter/sec",
            "range": "stddev: 0.0007462631495123907",
            "extra": "mean: 4.682393013331421 msec\nrounds: 225"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[50nodes]",
            "value": 112.76418737087837,
            "unit": "iter/sec",
            "range": "stddev: 0.0009766902947765871",
            "extra": "mean: 8.868063729409293 msec\nrounds: 85"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[250nodes]",
            "value": 18.00145315218265,
            "unit": "iter/sec",
            "range": "stddev: 0.07523488131378962",
            "extra": "mean: 55.55107088000568 msec\nrounds: 25"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[500nodes]",
            "value": 9.863744810203144,
            "unit": "iter/sec",
            "range": "stddev: 0.06442545111891489",
            "extra": "mean: 101.38137383335295 msec\nrounds: 12"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[2500nodes]",
            "value": 1.8148993107728404,
            "unit": "iter/sec",
            "range": "stddev: 0.13605712398665123",
            "extra": "mean: 550.9947543999942 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[5000nodes]",
            "value": 0.944835347025818,
            "unit": "iter/sec",
            "range": "stddev: 0.021127876878485396",
            "extra": "mean: 1.058385466999971 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[25000nodes]",
            "value": 0.20215004338511636,
            "unit": "iter/sec",
            "range": "stddev: 0.07295666164050138",
            "extra": "mean: 4.946820605400012 sec\nrounds: 5"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkSimple::test_ours",
            "value": 160771.49344778774,
            "unit": "iter/sec",
            "range": "stddev: 9.366379403254629e-7",
            "extra": "mean: 6.220008152905295 usec\nrounds: 11775"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkSimple::test_pydantic",
            "value": 695311.1045879608,
            "unit": "iter/sec",
            "range": "stddev: 3.8910200617486734e-7",
            "extra": "mean: 1.438205133502933 usec\nrounds: 55359"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkNested::test_ours",
            "value": 88645.35907340756,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011787999072873073",
            "extra": "mean: 11.280906416904422 usec\nrounds: 10472"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkNested::test_pydantic",
            "value": 478114.9827560123,
            "unit": "iter/sec",
            "range": "stddev: 5.077641039325398e-7",
            "extra": "mean: 2.091547088182994 usec\nrounds: 46795"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConstrained::test_ours",
            "value": 97047.75017582173,
            "unit": "iter/sec",
            "range": "stddev: 0.000001940251165090568",
            "extra": "mean: 10.304205900582927 usec\nrounds: 8135"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConstrained::test_pydantic",
            "value": 660741.366640841,
            "unit": "iter/sec",
            "range": "stddev: 5.404993141512068e-7",
            "extra": "mean: 1.5134514811505206 usec\nrounds: 52897"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkListOfDicts::test_ours",
            "value": 3986.5879306689794,
            "unit": "iter/sec",
            "range": "stddev: 0.00000921888674975365",
            "extra": "mean: 250.84107447046637 usec\nrounds: 658"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkListOfDicts::test_pydantic",
            "value": 32596.051096247684,
            "unit": "iter/sec",
            "range": "stddev: 0.000002795811415894753",
            "extra": "mean: 30.67856278195354 usec\nrounds: 17051"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkJsonSchema::test_ours",
            "value": 102778.05047834203,
            "unit": "iter/sec",
            "range": "stddev: 0.000001693405972409908",
            "extra": "mean: 9.729703913879215 usec\nrounds: 15330"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkJsonSchema::test_pydantic",
            "value": 5564.898570276507,
            "unit": "iter/sec",
            "range": "stddev: 0.000059157209194863726",
            "extra": "mean: 179.69779455482734 usec\nrounds: 1285"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkDiscUnionFlat50::test_ours",
            "value": 2512.653182857021,
            "unit": "iter/sec",
            "range": "stddev: 0.000014471103082556724",
            "extra": "mean: 397.9856857375543 usec\nrounds: 1311"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkDiscUnionFlat500::test_ours",
            "value": 252.84300345072882,
            "unit": "iter/sec",
            "range": "stddev: 0.00007971953589869276",
            "extra": "mean: 3.955023419087286 msec\nrounds: 241"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkDiscUnionFlat2000::test_ours",
            "value": 64.07384832629464,
            "unit": "iter/sec",
            "range": "stddev: 0.0009401655087872492",
            "extra": "mean: 15.606991403224642 msec\nrounds: 62"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConversationSmall::test_ours",
            "value": 1658.6257533603323,
            "unit": "iter/sec",
            "range": "stddev: 0.00001611598740843787",
            "extra": "mean: 602.9087622533451 usec\nrounds: 1367"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConversationMedium::test_ours",
            "value": 111.26215930280871,
            "unit": "iter/sec",
            "range": "stddev: 0.0005914902368672368",
            "extra": "mean: 8.987781706432834 msec\nrounds: 109"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConversationLarge::test_ours",
            "value": 15.381222749390433,
            "unit": "iter/sec",
            "range": "stddev: 0.08938320960294624",
            "extra": "mean: 65.01433704544918 msec\nrounds: 22"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkTools10::test_ours",
            "value": 2323.3409362708653,
            "unit": "iter/sec",
            "range": "stddev: 0.00003945510357682199",
            "extra": "mean: 430.4146603662372 usec\nrounds: 1693"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkTools50::test_ours",
            "value": 305.3388007854993,
            "unit": "iter/sec",
            "range": "stddev: 0.00007603369260341355",
            "extra": "mean: 3.275050525604509 msec\nrounds: 293"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkTools200::test_ours",
            "value": 60.56790923156603,
            "unit": "iter/sec",
            "range": "stddev: 0.0001835387740175917",
            "extra": "mean: 16.51039325423557 msec\nrounds: 59"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestSmallStream::test_zerodep",
            "value": 34048.25718754269,
            "unit": "iter/sec",
            "range": "stddev: 0.000002457431479257675",
            "extra": "mean: 29.370078899834912 usec\nrounds: 16185"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestSmallStream::test_httpx_sse",
            "value": 49412.19352126311,
            "unit": "iter/sec",
            "range": "stddev: 0.000002618357387451804",
            "extra": "mean: 20.237919605201885 usec\nrounds: 22999"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestMediumStream::test_zerodep",
            "value": 2674.1557951711957,
            "unit": "iter/sec",
            "range": "stddev: 0.000027902645176480225",
            "extra": "mean: 373.9497907361009 usec\nrounds: 2418"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestMediumStream::test_httpx_sse",
            "value": 3384.0171945077955,
            "unit": "iter/sec",
            "range": "stddev: 0.000010551583375208529",
            "extra": "mean: 295.50677272650495 usec\nrounds: 2816"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestLargeStream::test_zerodep",
            "value": 357.05404536080744,
            "unit": "iter/sec",
            "range": "stddev: 0.00006848254543378571",
            "extra": "mean: 2.8006964575614535 msec\nrounds: 271"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestLargeStream::test_httpx_sse",
            "value": 480.35207318207995,
            "unit": "iter/sec",
            "range": "stddev: 0.00005798023093836946",
            "extra": "mean: 2.081806357939762 msec\nrounds: 447"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderSmall::test_zerodep",
            "value": 18653.785731212516,
            "unit": "iter/sec",
            "range": "stddev: 0.000008265789964785981",
            "extra": "mean: 53.608421068477604 usec\nrounds: 3636"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderSmall::test_mistune",
            "value": 9067.277162673108,
            "unit": "iter/sec",
            "range": "stddev: 0.000007809600093497088",
            "extra": "mean: 110.28669158991403 usec\nrounds: 321"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderMedium::test_zerodep",
            "value": 2669.4146792994334,
            "unit": "iter/sec",
            "range": "stddev: 0.000013020106058621453",
            "extra": "mean: 374.6139585410694 usec\nrounds: 1399"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderMedium::test_mistune",
            "value": 1098.935914388304,
            "unit": "iter/sec",
            "range": "stddev: 0.0001244663357793837",
            "extra": "mean: 909.9711702084336 usec\nrounds: 141"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderLarge::test_zerodep",
            "value": 165.56378635237726,
            "unit": "iter/sec",
            "range": "stddev: 0.00006230549179033825",
            "extra": "mean: 6.0399681719748335 msec\nrounds: 157"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderLarge::test_mistune",
            "value": 74.16219855758492,
            "unit": "iter/sec",
            "range": "stddev: 0.00038452230874594",
            "extra": "mean: 13.483958397262553 msec\nrounds: 73"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderGFMMedium::test_zerodep",
            "value": 2879.6855800425137,
            "unit": "iter/sec",
            "range": "stddev: 0.000015599117906654456",
            "extra": "mean: 347.2601338599045 usec\nrounds: 2032"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderGFMMedium::test_mistune",
            "value": 1305.7304027306232,
            "unit": "iter/sec",
            "range": "stddev: 0.000027618254177097293",
            "extra": "mean: 765.8548793140905 usec\nrounds: 290"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderGFMLarge::test_zerodep",
            "value": 143.90228992184714,
            "unit": "iter/sec",
            "range": "stddev: 0.0001278328093547272",
            "extra": "mean: 6.94915974264966 msec\nrounds: 136"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderGFMLarge::test_mistune",
            "value": 74.28282368839024,
            "unit": "iter/sec",
            "range": "stddev: 0.00028407605689038744",
            "extra": "mean: 13.462062295786035 msec\nrounds: 71"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseSmall::test_zerodep",
            "value": 95816.52809596428,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011599132025275846",
            "extra": "mean: 10.436612762658838 usec\nrounds: 23913"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseSmall::test_unidiff",
            "value": 47846.25649452204,
            "unit": "iter/sec",
            "range": "stddev: 0.000003078818678790488",
            "extra": "mean: 20.90027670429119 usec\nrounds: 12161"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseMedium::test_zerodep",
            "value": 32898.21292393891,
            "unit": "iter/sec",
            "range": "stddev: 0.0000031690746597370076",
            "extra": "mean: 30.39678788364623 usec\nrounds: 12083"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseMedium::test_unidiff",
            "value": 16652.625245872783,
            "unit": "iter/sec",
            "range": "stddev: 0.000004109113242073435",
            "extra": "mean: 60.05059173765059 usec\nrounds: 9489"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseLarge::test_zerodep",
            "value": 10680.814345815204,
            "unit": "iter/sec",
            "range": "stddev: 0.000005772159507137126",
            "extra": "mean: 93.62581986941895 usec\nrounds: 7056"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseLarge::test_unidiff",
            "value": 5326.994773857343,
            "unit": "iter/sec",
            "range": "stddev: 0.000019550029961550023",
            "extra": "mean: 187.72310513754974 usec\nrounds: 4147"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestApplySmall::test_zerodep",
            "value": 402393.36777533055,
            "unit": "iter/sec",
            "range": "stddev: 5.901662665331979e-7",
            "extra": "mean: 2.4851304223242883 usec\nrounds: 56938"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestApplyMedium::test_zerodep",
            "value": 132254.18298583958,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010559840938347924",
            "extra": "mean: 7.561197516959216 usec\nrounds: 61615"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestApplyLarge::test_zerodep",
            "value": 16503.595393507472,
            "unit": "iter/sec",
            "range": "stddev: 0.0000071137223435623465",
            "extra": "mean: 60.59285726269081 usec\nrounds: 4750"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestCronParsing::test_zerodep",
            "value": 23699.097941126365,
            "unit": "iter/sec",
            "range": "stddev: 0.0000032367742460286505",
            "extra": "mean: 42.19569886095303 usec\nrounds: 12559"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestCronParsing::test_croniter",
            "value": 2872.567451128802,
            "unit": "iter/sec",
            "range": "stddev: 0.00002143304836617511",
            "extra": "mean: 348.12063320115976 usec\nrounds: 1265"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestCronParsing::test_apscheduler",
            "value": 5617.755152463969,
            "unit": "iter/sec",
            "range": "stddev: 0.000009361342324331034",
            "extra": "mean: 178.00704602823353 usec\nrounds: 239"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestNextFireTime::test_zerodep",
            "value": 19060.8626063284,
            "unit": "iter/sec",
            "range": "stddev: 0.0000036287956992281645",
            "extra": "mean: 52.4635228034218 usec\nrounds: 10130"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestNextFireTime::test_croniter",
            "value": 1504.5454776491783,
            "unit": "iter/sec",
            "range": "stddev: 0.000030088885801422962",
            "extra": "mean: 664.6525577694598 usec\nrounds: 1004"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestNextFireTime::test_apscheduler",
            "value": 7803.1030182532595,
            "unit": "iter/sec",
            "range": "stddev: 0.00000963338050717102",
            "extra": "mean: 128.1541455573211 usec\nrounds: 4232"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestBatchNextFireTime::test_zerodep",
            "value": 1507.3991597366266,
            "unit": "iter/sec",
            "range": "stddev: 0.000014086524844505864",
            "extra": "mean: 663.3942931046348 usec\nrounds: 1392"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestBatchNextFireTime::test_croniter",
            "value": 235.96183310493538,
            "unit": "iter/sec",
            "range": "stddev: 0.00007306079461824934",
            "extra": "mean: 4.237973518180318 msec\nrounds: 220"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestBatchNextFireTime::test_apscheduler",
            "value": 1063.4380209985839,
            "unit": "iter/sec",
            "range": "stddev: 0.000017667550169323756",
            "extra": "mean: 940.3462921712967 usec\nrounds: 996"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestJobAddOverhead::test_zerodep",
            "value": 1917.659723418903,
            "unit": "iter/sec",
            "range": "stddev: 0.000019309232922818864",
            "extra": "mean: 521.4689487335888 usec\nrounds: 1502"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestJobAddOverhead::test_schedule",
            "value": 1685.873163341298,
            "unit": "iter/sec",
            "range": "stddev: 0.005006274573101057",
            "extra": "mean: 593.1644335675056 usec\nrounds: 1287"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestIndexingPerformance::test_index_1k_ours",
            "value": 4.825925680421802,
            "unit": "iter/sec",
            "range": "stddev: 0.10694350221459586",
            "extra": "mean: 207.2141318000149 msec\nrounds: 5"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestIndexingPerformance::test_index_1k_rank_bm25",
            "value": 77.91495085093368,
            "unit": "iter/sec",
            "range": "stddev: 0.00015978250604201317",
            "extra": "mean: 12.834507229725304 msec\nrounds: 74"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestIndexingPerformance::test_index_1k_bm25s",
            "value": 19.465871968038506,
            "unit": "iter/sec",
            "range": "stddev: 0.003318656230953043",
            "extra": "mean: 51.371960199981004 msec\nrounds: 5"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestSearchPerformance::test_search_ours",
            "value": 334331.1426913648,
            "unit": "iter/sec",
            "range": "stddev: 5.700705908469078e-7",
            "extra": "mean: 2.9910465173839405 usec\nrounds: 45123"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestSearchPerformance::test_search_rank_bm25",
            "value": 8901.714454015428,
            "unit": "iter/sec",
            "range": "stddev: 0.000008957330946539976",
            "extra": "mean: 112.33791031669357 usec\nrounds: 3858"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestSearchPerformance::test_search_bm25s",
            "value": 25200.745658351323,
            "unit": "iter/sec",
            "range": "stddev: 0.000007667977826034874",
            "extra": "mean: 39.681365526127124 usec\nrounds: 4473"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestLargeSearchPerformance::test_search_1k_ours",
            "value": 333959.1916152343,
            "unit": "iter/sec",
            "range": "stddev: 5.994293233806016e-7",
            "extra": "mean: 2.9943778315050356 usec\nrounds: 57965"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestLargeSearchPerformance::test_search_1k_rank_bm25",
            "value": 2446.2317485232943,
            "unit": "iter/sec",
            "range": "stddev: 0.00002020150011901092",
            "extra": "mean: 408.79201269612554 usec\nrounds: 1339"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestLargeSearchPerformance::test_search_1k_bm25s",
            "value": 25183.415828056306,
            "unit": "iter/sec",
            "range": "stddev: 0.000010112959439976454",
            "extra": "mean: 39.70867204145998 usec\nrounds: 7504"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestCalibrationPerformance::test_calibrate_corpus",
            "value": 703.1136378286393,
            "unit": "iter/sec",
            "range": "stddev: 0.00029177088123661586",
            "extra": "mean: 1.4222452050399808 msec\nrounds: 873"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestCalibrationPerformance::test_search_raw",
            "value": 21888.437619433567,
            "unit": "iter/sec",
            "range": "stddev: 0.000011695387022754792",
            "extra": "mean: 45.686221071902985 usec\nrounds: 15167"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestCalibrationPerformance::test_search_calibrated",
            "value": 13599.744419979443,
            "unit": "iter/sec",
            "range": "stddev: 0.000004077663109222927",
            "extra": "mean: 73.53079360306917 usec\nrounds: 7660"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestRRFPerformance::test_rrf_2_lists_1000_results",
            "value": 1160.9552224117879,
            "unit": "iter/sec",
            "range": "stddev: 0.000028544974890597818",
            "extra": "mean: 861.359663745328 usec\nrounds: 913"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestRRFPerformance::test_rrf_10_lists_100_results",
            "value": 2412.370155257367,
            "unit": "iter/sec",
            "range": "stddev: 0.00001573598992775529",
            "extra": "mean: 414.530082715815 usec\nrounds: 2031"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestRRFPerformance::test_rrf_overlapping_docs",
            "value": 1234.8150218388255,
            "unit": "iter/sec",
            "range": "stddev: 0.00003877875565540365",
            "extra": "mean: 809.8378966194058 usec\nrounds: 1006"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestMMRPerformance::test_mmr_100_candidates",
            "value": 251.06396457966838,
            "unit": "iter/sec",
            "range": "stddev: 0.000051909377591465094",
            "extra": "mean: 3.9830487090180435 msec\nrounds: 244"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestMMRPerformance::test_mmr_500_candidates",
            "value": 41.062196786260074,
            "unit": "iter/sec",
            "range": "stddev: 0.0001818796130196561",
            "extra": "mean: 24.353300073185867 msec\nrounds: 41"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_broad_query_ours",
            "value": 220.75888515905137,
            "unit": "iter/sec",
            "range": "stddev: 0.00017616401472984094",
            "extra": "mean: 4.529828999994834 msec\nrounds: 160"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_broad_query_rank_bm25",
            "value": 2778.1597012458906,
            "unit": "iter/sec",
            "range": "stddev: 0.00003625403227631243",
            "extra": "mean: 359.9505095230994 usec\nrounds: 1260"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_broad_query_bm25s",
            "value": 15630.170427840972,
            "unit": "iter/sec",
            "range": "stddev: 0.00001154864552075548",
            "extra": "mean: 63.97882893322565 usec\nrounds: 5302"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_selective_query_ours",
            "value": 56933.09195390051,
            "unit": "iter/sec",
            "range": "stddev: 0.000002092488276073032",
            "extra": "mean: 17.564477278165633 usec\nrounds: 15712"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_selective_query_rank_bm25",
            "value": 3029.6569368139308,
            "unit": "iter/sec",
            "range": "stddev: 0.000013400830629082799",
            "extra": "mean: 330.07037458558824 usec\nrounds: 1503"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_selective_query_bm25s",
            "value": 14823.065427774323,
            "unit": "iter/sec",
            "range": "stddev: 0.000007236502785098344",
            "extra": "mean: 67.46242906857017 usec\nrounds: 5167"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_broad_query_ours",
            "value": 15.568102553207702,
            "unit": "iter/sec",
            "range": "stddev: 0.0009318914053686806",
            "extra": "mean: 64.23390368750859 msec\nrounds: 16"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_broad_query_rank_bm25",
            "value": 174.47067589985443,
            "unit": "iter/sec",
            "range": "stddev: 0.0008750852154713629",
            "extra": "mean: 5.731622204375459 msec\nrounds: 137"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_broad_query_bm25s",
            "value": 6052.749712141057,
            "unit": "iter/sec",
            "range": "stddev: 0.000020361745533727232",
            "extra": "mean: 165.21416671073072 usec\nrounds: 3755"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_selective_query_ours",
            "value": 6205.023328644421,
            "unit": "iter/sec",
            "range": "stddev: 0.000018618138773170927",
            "extra": "mean: 161.15974864811102 usec\nrounds: 3330"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_selective_query_rank_bm25",
            "value": 357.8993719936537,
            "unit": "iter/sec",
            "range": "stddev: 0.00006990116226900306",
            "extra": "mean: 2.7940814604663013 msec\nrounds: 215"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_selective_query_bm25s",
            "value": 2986.3918327221973,
            "unit": "iter/sec",
            "range": "stddev: 0.000012147326339574081",
            "extra": "mean: 334.852241773132 usec\nrounds: 2188"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseSmall::test_zerodep",
            "value": 64937.76988886167,
            "unit": "iter/sec",
            "range": "stddev: 0.000001421642403936068",
            "extra": "mean: 15.399358519879247 usec\nrounds: 15352"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseSmall::test_python_frontmatter",
            "value": 52567.33887982639,
            "unit": "iter/sec",
            "range": "stddev: 0.0000027269475221707202",
            "extra": "mean: 19.023219004600726 usec\nrounds: 3557"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseMedium::test_zerodep",
            "value": 10278.566179352976,
            "unit": "iter/sec",
            "range": "stddev: 0.000007585015155916623",
            "extra": "mean: 97.28983425808411 usec\nrounds: 5768"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseMedium::test_python_frontmatter",
            "value": 12276.228625514332,
            "unit": "iter/sec",
            "range": "stddev: 0.000011368466460228957",
            "extra": "mean: 81.45824181879829 usec\nrounds: 4706"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseLarge::test_zerodep",
            "value": 2075.575126848347,
            "unit": "iter/sec",
            "range": "stddev: 0.00002367752123279302",
            "extra": "mean: 481.7941721620301 usec\nrounds: 1789"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseLarge::test_python_frontmatter",
            "value": 2913.5348804914383,
            "unit": "iter/sec",
            "range": "stddev: 0.00001649411354568013",
            "extra": "mean: 343.2256832399157 usec\nrounds: 1629"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeSmall::test_zerodep",
            "value": 39591.22800363821,
            "unit": "iter/sec",
            "range": "stddev: 0.000002661929947045684",
            "extra": "mean: 25.258120306551387 usec\nrounds: 12651"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeSmall::test_python_frontmatter",
            "value": 19824.87814285766,
            "unit": "iter/sec",
            "range": "stddev: 0.000006069582324216211",
            "extra": "mean: 50.441671963581356 usec\nrounds: 5286"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeMedium::test_zerodep",
            "value": 6825.5793732903785,
            "unit": "iter/sec",
            "range": "stddev: 0.0000063944143097121915",
            "extra": "mean: 146.5077095012865 usec\nrounds: 4210"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeMedium::test_python_frontmatter",
            "value": 5405.572331763014,
            "unit": "iter/sec",
            "range": "stddev: 0.000054820351215888444",
            "extra": "mean: 184.9942871218324 usec\nrounds: 2741"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeLarge::test_zerodep",
            "value": 1383.9872850375077,
            "unit": "iter/sec",
            "range": "stddev: 0.00007166009119781812",
            "extra": "mean: 722.5499907485774 usec\nrounds: 1189"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeLarge::test_python_frontmatter",
            "value": 1424.9168443284784,
            "unit": "iter/sec",
            "range": "stddev: 0.000023098176947782047",
            "extra": "mean: 701.7953391317166 usec\nrounds: 1035"
          },
          {
            "name": "config/test_config_benchmark.py::TestEnvLookup::test_zerodep",
            "value": 1205622.2106934565,
            "unit": "iter/sec",
            "range": "stddev: 3.1022225090280503e-7",
            "extra": "mean: 829.4472274401901 nsec\nrounds: 122175"
          },
          {
            "name": "config/test_config_benchmark.py::TestEnvLookup::test_decouple",
            "value": 611458.967746083,
            "unit": "iter/sec",
            "range": "stddev: 4.5390600304085576e-7",
            "extra": "mean: 1.635432715438175 usec\nrounds: 4414"
          },
          {
            "name": "config/test_config_benchmark.py::TestDotenvLookup::test_zerodep",
            "value": 1213470.7889291893,
            "unit": "iter/sec",
            "range": "stddev: 4.056440590675034e-7",
            "extra": "mean: 824.0824658683678 nsec\nrounds: 172981"
          },
          {
            "name": "config/test_config_benchmark.py::TestDotenvLookup::test_decouple",
            "value": 645565.7173679925,
            "unit": "iter/sec",
            "range": "stddev: 5.106510625890172e-7",
            "extra": "mean: 1.5490289727234212 usec\nrounds: 107101"
          },
          {
            "name": "config/test_config_benchmark.py::TestCastInt::test_zerodep",
            "value": 864427.2905250846,
            "unit": "iter/sec",
            "range": "stddev: 5.357851897564179e-7",
            "extra": "mean: 1.156835295415724 usec\nrounds: 111533"
          },
          {
            "name": "config/test_config_benchmark.py::TestCastInt::test_decouple",
            "value": 467089.6466023502,
            "unit": "iter/sec",
            "range": "stddev: 5.839427695995557e-7",
            "extra": "mean: 2.1409166468879905 usec\nrounds: 84232"
          },
          {
            "name": "config/test_config_benchmark.py::TestCastBool::test_zerodep",
            "value": 818022.1331314216,
            "unit": "iter/sec",
            "range": "stddev: 3.771117089650068e-7",
            "extra": "mean: 1.2224608106530808 usec\nrounds: 86044"
          },
          {
            "name": "config/test_config_benchmark.py::TestCastBool::test_decouple",
            "value": 408288.4079336597,
            "unit": "iter/sec",
            "range": "stddev: 0.000019999452535521066",
            "extra": "mean: 2.449249061615494 usec\nrounds: 65799"
          },
          {
            "name": "config/test_config_benchmark.py::TestCsvCast::test_zerodep",
            "value": 386560.13106325513,
            "unit": "iter/sec",
            "range": "stddev: 6.560235196442696e-7",
            "extra": "mean: 2.586919652705633 usec\nrounds: 64856"
          },
          {
            "name": "config/test_config_benchmark.py::TestCsvCast::test_decouple",
            "value": 84245.75637460226,
            "unit": "iter/sec",
            "range": "stddev: 0.000002209334038854001",
            "extra": "mean: 11.870034088761198 usec\nrounds: 16633"
          },
          {
            "name": "config/test_config_benchmark.py::TestNestedJsonLookup::test_zerodep",
            "value": 488169.6076598529,
            "unit": "iter/sec",
            "range": "stddev: 4.4794576880329533e-7",
            "extra": "mean: 2.0484683690033827 usec\nrounds: 68414"
          },
          {
            "name": "config/test_config_benchmark.py::TestConfigInit::test_zerodep_env_only",
            "value": 1854888.8813850225,
            "unit": "iter/sec",
            "range": "stddev: 6.295573242681537e-8",
            "extra": "mean: 539.1158521869581 nsec\nrounds: 75160"
          },
          {
            "name": "config/test_config_benchmark.py::TestConfigInit::test_zerodep_with_dotenv",
            "value": 561.3261823007252,
            "unit": "iter/sec",
            "range": "stddev: 0.00048151563282949027",
            "extra": "mean: 1.7814953792129713 msec\nrounds: 356"
          },
          {
            "name": "config/test_config_benchmark.py::TestConfigInit::test_zerodep_with_json",
            "value": 19436.54994093631,
            "unit": "iter/sec",
            "range": "stddev: 0.0000059763066563305905",
            "extra": "mean: 51.44946006563895 usec\nrounds: 7575"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestLRUGetSet::test_zerodep",
            "value": 1087.1722617149792,
            "unit": "iter/sec",
            "range": "stddev: 0.00007837113896678502",
            "extra": "mean: 919.8174339202992 usec\nrounds: 1309"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestLRUGetSet::test_cachetools",
            "value": 1008.2304148651549,
            "unit": "iter/sec",
            "range": "stddev: 0.000022587963304952664",
            "extra": "mean: 991.8367718888387 usec\nrounds: 1245"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestEvictionPressure::test_zerodep_lru",
            "value": 627.6589046266629,
            "unit": "iter/sec",
            "range": "stddev: 0.00013146015240925445",
            "extra": "mean: 1.5932220392775418 msec\nrounds: 611"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestEvictionPressure::test_cachetools_lru",
            "value": 568.6781752580855,
            "unit": "iter/sec",
            "range": "stddev: 0.00017741065108935742",
            "extra": "mean: 1.7584638263041585 msec\nrounds: 593"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestEvictionPressure::test_zerodep_lfu",
            "value": 563.3036551231756,
            "unit": "iter/sec",
            "range": "stddev: 0.00004181523641252845",
            "extra": "mean: 1.7752414544182806 msec\nrounds: 702"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestEvictionPressure::test_cachetools_lfu",
            "value": 503.2425249641353,
            "unit": "iter/sec",
            "range": "stddev: 0.0003121851187664789",
            "extra": "mean: 1.9871134699343367 msec\nrounds: 449"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestTTLExpiry::test_zerodep",
            "value": 298.9955003855372,
            "unit": "iter/sec",
            "range": "stddev: 0.0001443799015428505",
            "extra": "mean: 3.3445319368035924 msec\nrounds: 269"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestTTLExpiry::test_cachetools",
            "value": 297.61448732847765,
            "unit": "iter/sec",
            "range": "stddev: 0.0001682926497928636",
            "extra": "mean: 3.3600514846452962 msec\nrounds: 293"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestDecoratorOverhead::test_zerodep_lru",
            "value": 4704.3173277070555,
            "unit": "iter/sec",
            "range": "stddev: 0.00001909658742164115",
            "extra": "mean: 212.57069418134103 usec\nrounds: 1805"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestDecoratorOverhead::test_cachetools_lru",
            "value": 3905.5837144501274,
            "unit": "iter/sec",
            "range": "stddev: 0.00002658714983892308",
            "extra": "mean: 256.04367313908455 usec\nrounds: 2472"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestDecoratorOverhead::test_zerodep_ttl",
            "value": 3422.1635097177127,
            "unit": "iter/sec",
            "range": "stddev: 0.00003108726148234515",
            "extra": "mean: 292.2128054841213 usec\nrounds: 2005"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestDecoratorOverhead::test_cachetools_ttl",
            "value": 3581.925566944757,
            "unit": "iter/sec",
            "range": "stddev: 0.000008648451352266398",
            "extra": "mean: 279.1794472862151 usec\nrounds: 1916"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestKeyFunction::test_zerodep_hashkey",
            "value": 1616.9891120534312,
            "unit": "iter/sec",
            "range": "stddev: 0.00004815670354427725",
            "extra": "mean: 618.4333540317348 usec\nrounds: 1562"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestKeyFunction::test_cachetools_hashkey",
            "value": 1577.1791288086285,
            "unit": "iter/sec",
            "range": "stddev: 0.00001533021875377949",
            "extra": "mean: 634.0433890698142 usec\nrounds: 1537"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestKeyFunction::test_zerodep_typedkey",
            "value": 805.1315914107718,
            "unit": "iter/sec",
            "range": "stddev: 0.000032343113355304945",
            "extra": "mean: 1.2420329927034348 msec\nrounds: 548"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestKeyFunction::test_cachetools_typedkey",
            "value": 639.3522633944702,
            "unit": "iter/sec",
            "range": "stddev: 0.00002692124817720974",
            "extra": "mean: 1.5640829903233109 msec\nrounds: 620"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestMixedWorkload::test_zerodep",
            "value": 1313.5538344033664,
            "unit": "iter/sec",
            "range": "stddev: 0.00005050864952345634",
            "extra": "mean: 761.2935030213005 usec\nrounds: 1324"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestMixedWorkload::test_cachetools",
            "value": 1234.716530417865,
            "unit": "iter/sec",
            "range": "stddev: 0.00003246379919156893",
            "extra": "mean: 809.9024961312941 usec\nrounds: 1292"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestThreadedContention::test_zerodep",
            "value": 85.13325064906414,
            "unit": "iter/sec",
            "range": "stddev: 0.004697362295848317",
            "extra": "mean: 11.746291752939108 msec\nrounds: 85"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestThreadedContention::test_cachetools",
            "value": 79.53938355830226,
            "unit": "iter/sec",
            "range": "stddev: 0.004031389987490451",
            "extra": "mean: 12.572388108426832 msec\nrounds: 83"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestSimpleCommand::test_zerodep",
            "value": 405.93096924615077,
            "unit": "iter/sec",
            "range": "stddev: 0.00009278753369580895",
            "extra": "mean: 2.463473042860187 msec\nrounds: 280"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestSimpleCommand::test_sh",
            "value": 8.793038206965686,
            "unit": "iter/sec",
            "range": "stddev: 0.001267243947292639",
            "extra": "mean: 113.72633399998398 msec\nrounds: 9"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestSimpleCommand::test_subprocess",
            "value": 419.63163555891987,
            "unit": "iter/sec",
            "range": "stddev: 0.00009567261662195418",
            "extra": "mean: 2.3830424478556536 msec\nrounds: 326"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestOutputCapture::test_zerodep",
            "value": 82.02535050877863,
            "unit": "iter/sec",
            "range": "stddev: 0.00051925726830738",
            "extra": "mean: 12.191352963410703 msec\nrounds: 82"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestOutputCapture::test_sh",
            "value": 8.00951576928694,
            "unit": "iter/sec",
            "range": "stddev: 0.0018226771123206861",
            "extra": "mean: 124.85149274998264 msec\nrounds: 8"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestOutputCapture::test_subprocess",
            "value": 84.83436941294508,
            "unit": "iter/sec",
            "range": "stddev: 0.00039271209605378085",
            "extra": "mean: 11.787675289154771 msec\nrounds: 83"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStdinInput::test_zerodep",
            "value": 83.51633909840159,
            "unit": "iter/sec",
            "range": "stddev: 0.00032435588860156556",
            "extra": "mean: 11.97370491565451 msec\nrounds: 83"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStdinInput::test_sh",
            "value": 8.096348244341895,
            "unit": "iter/sec",
            "range": "stddev: 0.0023330124526940985",
            "extra": "mean: 123.51247374998309 msec\nrounds: 8"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStdinInput::test_subprocess",
            "value": 86.1162229130119,
            "unit": "iter/sec",
            "range": "stddev: 0.00030246606458303286",
            "extra": "mean: 11.61221389156982 msec\nrounds: 83"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStreamingLines::test_zerodep",
            "value": 87.1336338320778,
            "unit": "iter/sec",
            "range": "stddev: 0.00030663807520478416",
            "extra": "mean: 11.476624536596052 msec\nrounds: 82"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStreamingLines::test_sh",
            "value": 8.230955715382027,
            "unit": "iter/sec",
            "range": "stddev: 0.0017940831548412335",
            "extra": "mean: 121.4925744444473 msec\nrounds: 9"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStreamingLines::test_subprocess",
            "value": 88.06582481391895,
            "unit": "iter/sec",
            "range": "stddev: 0.0002286881528644068",
            "extra": "mean: 11.355142611938023 msec\nrounds: 67"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestEnvPassing::test_zerodep",
            "value": 81.91665003913552,
            "unit": "iter/sec",
            "range": "stddev: 0.0004627775620024042",
            "extra": "mean: 12.207530453482313 msec\nrounds: 86"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestEnvPassing::test_sh",
            "value": 7.918984926773807,
            "unit": "iter/sec",
            "range": "stddev: 0.009526759247450667",
            "extra": "mean: 126.27881088888493 msec\nrounds: 9"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestEnvPassing::test_subprocess",
            "value": 84.04014824789992,
            "unit": "iter/sec",
            "range": "stddev: 0.0005147625008547571",
            "extra": "mean: 11.899074678571727 msec\nrounds: 84"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseSmall::test_zerodep",
            "value": 67578.02881564699,
            "unit": "iter/sec",
            "range": "stddev: 0.000002370233905711584",
            "extra": "mean: 14.79770892294006 usec\nrounds: 8630"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseSmall::test_xmltodict",
            "value": 60113.33915175479,
            "unit": "iter/sec",
            "range": "stddev: 0.0000024535657018906336",
            "extra": "mean: 16.635242927955176 usec\nrounds: 14317"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseMedium::test_zerodep",
            "value": 2637.646266176245,
            "unit": "iter/sec",
            "range": "stddev: 0.000014254256830057519",
            "extra": "mean: 379.1258944853453 usec\nrounds: 2104"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseMedium::test_xmltodict",
            "value": 2367.8110219420228,
            "unit": "iter/sec",
            "range": "stddev: 0.00001852766091193036",
            "extra": "mean: 422.33100139039965 usec\nrounds: 2157"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseLarge::test_zerodep",
            "value": 194.80130641216508,
            "unit": "iter/sec",
            "range": "stddev: 0.00005306393503288755",
            "extra": "mean: 5.133435798855358 msec\nrounds: 174"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseLarge::test_xmltodict",
            "value": 177.57446788761627,
            "unit": "iter/sec",
            "range": "stddev: 0.0004106580258482767",
            "extra": "mean: 5.631440217142491 msec\nrounds: 175"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseSmall::test_zerodep",
            "value": 71199.87336290017,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018445170998292315",
            "extra": "mean: 14.044968800760058 usec\nrounds: 8077"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseSmall::test_xmltodict",
            "value": 52811.04454346489,
            "unit": "iter/sec",
            "range": "stddev: 0.0000030028927407951996",
            "extra": "mean: 18.935433083073626 usec\nrounds: 8518"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseMedium::test_zerodep",
            "value": 3820.403286690107,
            "unit": "iter/sec",
            "range": "stddev: 0.000010635516508932085",
            "extra": "mean: 261.75247086711954 usec\nrounds: 2952"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseMedium::test_xmltodict",
            "value": 2279.6729002339885,
            "unit": "iter/sec",
            "range": "stddev: 0.000017089844862893874",
            "extra": "mean: 438.65942341875393 usec\nrounds: 2024"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseLarge::test_zerodep",
            "value": 261.3261548637741,
            "unit": "iter/sec",
            "range": "stddev: 0.00006517610255161328",
            "extra": "mean: 3.8266357246992246 msec\nrounds: 247"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseLarge::test_xmltodict",
            "value": 155.6946248850546,
            "unit": "iter/sec",
            "range": "stddev: 0.00046698280921453735",
            "extra": "mean: 6.4228293092216555 msec\nrounds: 152"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestExtractTags::test_extract_all",
            "value": 1329.2778932975232,
            "unit": "iter/sec",
            "range": "stddev: 0.0000734540564039511",
            "extra": "mean: 752.288144595042 usec\nrounds: 657"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestExtractTags::test_extract_filtered",
            "value": 2289.774459595646,
            "unit": "iter/sec",
            "range": "stddev: 0.000013391892887727267",
            "extra": "mean: 436.72423535398815 usec\nrounds: 1997"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestExtractTags::test_extract_first_only",
            "value": 105957.44681274315,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014971222428027768",
            "extra": "mean: 9.43775100363907 usec\nrounds: 39097"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchSuccess::test_zerodep",
            "value": 133710.6173166065,
            "unit": "iter/sec",
            "range": "stddev: 0.000001113285450328502",
            "extra": "mean: 7.478837657537332 usec\nrounds: 10638"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchSuccess::test_jsonrpcserver",
            "value": 7336.9999551742685,
            "unit": "iter/sec",
            "range": "stddev: 0.000011630383375505541",
            "extra": "mean: 136.2954894520301 usec\nrounds: 1185"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchError::test_zerodep",
            "value": 104890.50664244188,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014220493302894467",
            "extra": "mean: 9.533751261292599 usec\nrounds: 16849"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchError::test_jsonrpcserver",
            "value": 7663.6754147111005,
            "unit": "iter/sec",
            "range": "stddev: 0.000012288205666376814",
            "extra": "mean: 130.48569333722196 usec\nrounds: 3362"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchNotFound::test_zerodep",
            "value": 128752.46026387214,
            "unit": "iter/sec",
            "range": "stddev: 0.000001352752834894132",
            "extra": "mean: 7.7668418758798605 usec\nrounds: 29635"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchNotFound::test_jsonrpcserver",
            "value": 9630.46691367413,
            "unit": "iter/sec",
            "range": "stddev: 0.000010968500846687873",
            "extra": "mean: 103.83712534021767 usec\nrounds: 4037"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchBatch::test_zerodep",
            "value": 7034.930343674034,
            "unit": "iter/sec",
            "range": "stddev: 0.000008346422905121034",
            "extra": "mean: 142.14781826506956 usec\nrounds: 5442"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchBatch::test_jsonrpcserver",
            "value": 369.14694365227047,
            "unit": "iter/sec",
            "range": "stddev: 0.0001735222555154011",
            "extra": "mean: 2.708948339396198 msec\nrounds: 330"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestSerializeToDict::test_request_to_dict",
            "value": 2690277.0697483686,
            "unit": "iter/sec",
            "range": "stddev: 6.706190995595625e-8",
            "extra": "mean: 371.7089259113128 nsec\nrounds: 121125"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestSerializeToDict::test_response_to_dict",
            "value": 3275781.7519908133,
            "unit": "iter/sec",
            "range": "stddev: 9.317568074608318e-8",
            "extra": "mean: 305.2706424633641 nsec\nrounds: 163372"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDeserializeFromDict::test_request_from_dict",
            "value": 1097536.3258857878,
            "unit": "iter/sec",
            "range": "stddev: 2.804004619727511e-7",
            "extra": "mean: 911.1315738847466 nsec\nrounds: 179534"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDeserializeFromDict::test_response_from_dict",
            "value": 1095035.1697413325,
            "unit": "iter/sec",
            "range": "stddev: 3.127290026288388e-7",
            "extra": "mean: 913.212678124501 nsec\nrounds: 148083"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestJsonRoundTrip::test_json_round_trip",
            "value": 153691.18946705366,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010755386445957982",
            "extra": "mean: 6.506553846499882 usec\nrounds: 18265"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestIdGeneration::test_next_id",
            "value": 4468546.893481814,
            "unit": "iter/sec",
            "range": "stddev: 4.4212023869713883e-7",
            "extra": "mean: 223.7863949595519 nsec\nrounds: 182449"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeSmall::test_zerodep",
            "value": 230639.9417572073,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018012839139067236",
            "extra": "mean: 4.335762454591198 usec\nrounds: 20956"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeSmall::test_a2a_protocol",
            "value": 169642.4483408316,
            "unit": "iter/sec",
            "range": "stddev: 0.00003321295937543134",
            "extra": "mean: 5.894751047160571 usec\nrounds: 17907"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeMedium::test_zerodep",
            "value": 11680.112469406266,
            "unit": "iter/sec",
            "range": "stddev: 0.000013625636839499942",
            "extra": "mean: 85.61561394372711 usec\nrounds: 5178"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeMedium::test_a2a_protocol",
            "value": 9675.638621930008,
            "unit": "iter/sec",
            "range": "stddev: 0.00009093371323415042",
            "extra": "mean: 103.35235110305611 usec\nrounds: 5759"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeLarge::test_zerodep",
            "value": 647.4277277315329,
            "unit": "iter/sec",
            "range": "stddev: 0.000025390566351840194",
            "extra": "mean: 1.5445739457341674 msec\nrounds: 516"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeLarge::test_a2a_protocol",
            "value": 528.0912216568323,
            "unit": "iter/sec",
            "range": "stddev: 0.00006663272109811462",
            "extra": "mean: 1.8936122377921794 msec\nrounds: 471"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeSmall::test_zerodep",
            "value": 548716.4998231287,
            "unit": "iter/sec",
            "range": "stddev: 9.204915211314366e-7",
            "extra": "mean: 1.822434718697791 usec\nrounds: 61350"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeSmall::test_a2a_protocol",
            "value": 899315.2606322959,
            "unit": "iter/sec",
            "range": "stddev: 4.957163704642794e-7",
            "extra": "mean: 1.1119571120108804 usec\nrounds: 61159"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeMedium::test_zerodep",
            "value": 26062.629636492828,
            "unit": "iter/sec",
            "range": "stddev: 0.000003232314187381975",
            "extra": "mean: 38.369113706001585 usec\nrounds: 11002"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeMedium::test_a2a_protocol",
            "value": 29134.720107347686,
            "unit": "iter/sec",
            "range": "stddev: 0.00000238473566398367",
            "extra": "mean: 34.323308970035484 usec\nrounds: 13791"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeLarge::test_zerodep",
            "value": 1480.1468396083285,
            "unit": "iter/sec",
            "range": "stddev: 0.00003058532079439878",
            "extra": "mean: 675.6086445211184 usec\nrounds: 602"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeLarge::test_a2a_protocol",
            "value": 1774.957851977591,
            "unit": "iter/sec",
            "range": "stddev: 0.000027210338126581207",
            "extra": "mean: 563.3936596780807 usec\nrounds: 1431"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripSmall::test_zerodep",
            "value": 89775.4386846861,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015561469279125184",
            "extra": "mean: 11.138904077230425 usec\nrounds: 16482"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripSmall::test_a2a_protocol",
            "value": 82242.01127784555,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015679422529339697",
            "extra": "mean: 12.159235705235982 usec\nrounds: 18591"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripMedium::test_zerodep",
            "value": 5951.166053000751,
            "unit": "iter/sec",
            "range": "stddev: 0.000008650780029693081",
            "extra": "mean: 168.0342963200919 usec\nrounds: 3152"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripMedium::test_a2a_protocol",
            "value": 6016.693230768166,
            "unit": "iter/sec",
            "range": "stddev: 0.000010287204632877161",
            "extra": "mean: 166.2042523434966 usec\nrounds: 4161"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripLarge::test_zerodep",
            "value": 339.9434444883772,
            "unit": "iter/sec",
            "range": "stddev: 0.00006309624024719015",
            "extra": "mean: 2.9416657865105273 msec\nrounds: 267"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripLarge::test_a2a_protocol",
            "value": 334.30223194565343,
            "unit": "iter/sec",
            "range": "stddev: 0.00005402839921489556",
            "extra": "mean: 2.9913051856697357 msec\nrounds: 307"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeSmall::test_zerodep",
            "value": 249115.35324371568,
            "unit": "iter/sec",
            "range": "stddev: 8.320195808528196e-7",
            "extra": "mean: 4.014204612357534 usec\nrounds: 31567"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeSmall::test_acp_ref",
            "value": 800974.1740821651,
            "unit": "iter/sec",
            "range": "stddev: 3.887431000678583e-7",
            "extra": "mean: 1.2484797042874674 usec\nrounds: 10963"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeMedium::test_zerodep",
            "value": 15903.853286985517,
            "unit": "iter/sec",
            "range": "stddev: 0.000004130058410432299",
            "extra": "mean: 62.877843624118604 usec\nrounds: 6689"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeMedium::test_acp_ref",
            "value": 67542.00668729462,
            "unit": "iter/sec",
            "range": "stddev: 0.000001817040009193537",
            "extra": "mean: 14.805600974069234 usec\nrounds: 7804"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeLarge::test_zerodep",
            "value": 1915.3122360573923,
            "unit": "iter/sec",
            "range": "stddev: 0.000022219768680935725",
            "extra": "mean: 522.1080830447089 usec\nrounds: 1445"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeLarge::test_acp_ref",
            "value": 13359.712774857862,
            "unit": "iter/sec",
            "range": "stddev: 0.000005979720904015328",
            "extra": "mean: 74.85190863398927 usec\nrounds: 5363"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeSmall::test_zerodep",
            "value": 591785.5205379132,
            "unit": "iter/sec",
            "range": "stddev: 4.301333756645058e-7",
            "extra": "mean: 1.6898013981332856 usec\nrounds: 19325"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeSmall::test_acp_ref",
            "value": 615752.472871256,
            "unit": "iter/sec",
            "range": "stddev: 3.974831878750382e-7",
            "extra": "mean: 1.6240292066339523 usec\nrounds: 24652"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeMedium::test_zerodep",
            "value": 166746.79078973623,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010647172310490516",
            "extra": "mean: 5.997116917596192 usec\nrounds: 37736"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeMedium::test_acp_ref",
            "value": 26087.458959825875,
            "unit": "iter/sec",
            "range": "stddev: 0.0000034329879538075564",
            "extra": "mean: 38.33259504269766 usec\nrounds: 4761"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeLarge::test_zerodep",
            "value": 6480.143652772253,
            "unit": "iter/sec",
            "range": "stddev: 0.000012648756005930667",
            "extra": "mean: 154.31756664409633 usec\nrounds: 4419"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeLarge::test_acp_ref",
            "value": 5649.636699460903,
            "unit": "iter/sec",
            "range": "stddev: 0.000009303839582086051",
            "extra": "mean: 177.00253187880585 usec\nrounds: 2745"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripSmall::test_zerodep",
            "value": 96886.29869819232,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017934831623628428",
            "extra": "mean: 10.321376845193258 usec\nrounds: 18830"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripSmall::test_acp_ref",
            "value": 145402.5232713903,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015424026069255537",
            "extra": "mean: 6.877459740733138 usec\nrounds: 17499"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripMedium::test_zerodep",
            "value": 11172.060669103565,
            "unit": "iter/sec",
            "range": "stddev: 0.000008308331552648482",
            "extra": "mean: 89.50900193063838 usec\nrounds: 5181"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripMedium::test_acp_ref",
            "value": 15020.23905117413,
            "unit": "iter/sec",
            "range": "stddev: 0.0000068942271523601095",
            "extra": "mean: 66.57683653322616 usec\nrounds: 4686"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripLarge::test_zerodep",
            "value": 1069.1666813172953,
            "unit": "iter/sec",
            "range": "stddev: 0.00005953388754273457",
            "extra": "mean: 935.307859358209 usec\nrounds: 839"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripLarge::test_acp_ref",
            "value": 2006.1388597191576,
            "unit": "iter/sec",
            "range": "stddev: 0.000020875563207001455",
            "extra": "mean: 498.46998135512496 usec\nrounds: 590"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_parse_zerodep",
            "value": 402489.1872585802,
            "unit": "iter/sec",
            "range": "stddev: 6.296861852700282e-7",
            "extra": "mean: 2.484538794224918 usec\nrounds: 15930"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_parse_reference",
            "value": 192617.790340521,
            "unit": "iter/sec",
            "range": "stddev: 8.324975953725555e-7",
            "extra": "mean: 5.191628448401062 usec\nrounds: 14356"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_list_parse_zerodep",
            "value": 8222.024600466684,
            "unit": "iter/sec",
            "range": "stddev: 0.000007621281713916213",
            "extra": "mean: 121.62454487709023 usec\nrounds: 1571"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_list_parse_reference",
            "value": 4288.727968065394,
            "unit": "iter/sec",
            "range": "stddev: 0.000009917543683990718",
            "extra": "mean: 233.16937036952962 usec\nrounds: 1917"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_call_result_parse_zerodep",
            "value": 97127.46184273266,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015798415808084908",
            "extra": "mean: 10.295749328024087 usec\nrounds: 14146"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_call_result_parse_reference",
            "value": 73333.74934120836,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015971510450538087",
            "extra": "mean: 13.6362862799662 usec\nrounds: 11115"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_initialize_parse_zerodep",
            "value": 147923.92815495373,
            "unit": "iter/sec",
            "range": "stddev: 9.211238013359038e-7",
            "extra": "mean: 6.760231508674356 usec\nrounds: 15399"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_initialize_parse_reference",
            "value": 193049.06057418766,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011658747681161188",
            "extra": "mean: 5.180030387227425 usec\nrounds: 16586"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_round_trip_zerodep",
            "value": 309037.6713080654,
            "unit": "iter/sec",
            "range": "stddev: 7.413937656893038e-7",
            "extra": "mean: 3.235851460332634 usec\nrounds: 44069"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_round_trip_reference",
            "value": 89745.44245967684,
            "unit": "iter/sec",
            "range": "stddev: 0.000001727268219443593",
            "extra": "mean: 11.142627108327043 usec\nrounds: 8654"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_json_serialize_zerodep",
            "value": 147016.12498076656,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011960736588468742",
            "extra": "mean: 6.801974954317598 usec\nrounds: 32261"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_round_trip_zerodep",
            "value": 4276.134966182848,
            "unit": "iter/sec",
            "range": "stddev: 0.000027402712058671784",
            "extra": "mean: 233.856042409406 usec\nrounds: 2075"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_transport_ping_zerodep",
            "value": 4902.968034072925,
            "unit": "iter/sec",
            "range": "stddev: 0.000022728423258597553",
            "extra": "mean: 203.95809090545796 usec\nrounds: 55"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_throughput_zerodep",
            "value": 1627.2459032091385,
            "unit": "iter/sec",
            "range": "stddev: 0.00006241962971033637",
            "extra": "mean: 614.5352697019371 usec\nrounds: 1142"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_round_trip_sdk",
            "value": 2179.04361668511,
            "unit": "iter/sec",
            "range": "stddev: 0.00041514915715090554",
            "extra": "mean: 458.9169268310742 usec\nrounds: 164"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_start_initialize_shutdown_zerodep",
            "value": 43.79008780009799,
            "unit": "iter/sec",
            "range": "stddev: 0.00023035016523967425",
            "extra": "mean: 22.83621819999553 msec\nrounds: 5"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_start_initialize_shutdown_sdk",
            "value": 30.757846958820792,
            "unit": "iter/sec",
            "range": "stddev: 0.0003011909415619143",
            "extra": "mean: 32.512028600012854 msec\nrounds: 5"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_tools_list_encode_parse_zerodep",
            "value": 2028.1104210832489,
            "unit": "iter/sec",
            "range": "stddev: 0.000051986587287401",
            "extra": "mean: 493.06980014721427 usec\nrounds: 1346"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_tools_list_encode_parse_sdk",
            "value": 1063.417173995685,
            "unit": "iter/sec",
            "range": "stddev: 0.00004342859119074496",
            "extra": "mean: 940.3647265189434 usec\nrounds: 724"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteSmall::test_zerodep_json",
            "value": 2297.503818848336,
            "unit": "iter/sec",
            "range": "stddev: 0.00006292203827264664",
            "extra": "mean: 435.2549892610266 usec\nrounds: 1490"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteSmall::test_zerodep_sqlite",
            "value": 186.78282861230116,
            "unit": "iter/sec",
            "range": "stddev: 0.0021671917951593977",
            "extra": "mean: 5.353811201112424 msec\nrounds: 179"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteSmall::test_zerodep_sqlite_batched",
            "value": 303.0828164083401,
            "unit": "iter/sec",
            "range": "stddev: 0.0016453215768047493",
            "extra": "mean: 3.2994282283978484 msec\nrounds: 324"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteSmall::test_shelve",
            "value": 2410.8166594217605,
            "unit": "iter/sec",
            "range": "stddev: 0.000017569735931392063",
            "extra": "mean: 414.79719998278597 usec\nrounds: 5"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteLarge::test_zerodep_json",
            "value": 73.01655767165252,
            "unit": "iter/sec",
            "range": "stddev: 0.000986329898324397",
            "extra": "mean: 13.695523753624359 msec\nrounds: 69"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteLarge::test_zerodep_sqlite",
            "value": 12.98557636195465,
            "unit": "iter/sec",
            "range": "stddev: 0.003485253684869197",
            "extra": "mean: 77.00851869230974 msec\nrounds: 13"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteLarge::test_zerodep_sqlite_batched",
            "value": 44.266233293809,
            "unit": "iter/sec",
            "range": "stddev: 0.002392932777101389",
            "extra": "mean: 22.590582608705006 msec\nrounds: 46"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteLarge::test_shelve",
            "value": 91.04607386569623,
            "unit": "iter/sec",
            "range": "stddev: 0.002573523649187788",
            "extra": "mean: 10.983449999998008 msec\nrounds: 85"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestReadSmall::test_zerodep_json",
            "value": 1912.0751132566952,
            "unit": "iter/sec",
            "range": "stddev: 0.0002529380227649545",
            "extra": "mean: 522.9920064681844 usec\nrounds: 2165"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestReadSmall::test_zerodep_sqlite",
            "value": 1140.480553262709,
            "unit": "iter/sec",
            "range": "stddev: 0.0007410883591317412",
            "extra": "mean: 876.82336813125 usec\nrounds: 1092"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestReadSmall::test_shelve",
            "value": 5137.240025925412,
            "unit": "iter/sec",
            "range": "stddev: 0.00037318801376212766",
            "extra": "mean: 194.65705222131646 usec\nrounds: 3600"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestIterateSmall::test_zerodep_json",
            "value": 1884.0761567090512,
            "unit": "iter/sec",
            "range": "stddev: 0.00032644732246721184",
            "extra": "mean: 530.7641076179838 usec\nrounds: 2035"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestIterateSmall::test_zerodep_sqlite",
            "value": 1083.9093243558464,
            "unit": "iter/sec",
            "range": "stddev: 0.0008124187279418066",
            "extra": "mean: 922.5863986309807 usec\nrounds: 1021"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestIterateSmall::test_shelve",
            "value": 4847.388314325189,
            "unit": "iter/sec",
            "range": "stddev: 0.000018196597412995352",
            "extra": "mean: 206.2966560868997 usec\nrounds: 3844"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_encode_small",
            "value": 506254.9872579253,
            "unit": "iter/sec",
            "range": "stddev: 6.34696637600252e-7",
            "extra": "mean: 1.9752891826634449 usec\nrounds: 28093"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_encode_medium",
            "value": 55381.969290865105,
            "unit": "iter/sec",
            "range": "stddev: 0.0000021576991861531083",
            "extra": "mean: 18.056418231500906 usec\nrounds: 16510"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_encode_large",
            "value": 8104.278835947712,
            "unit": "iter/sec",
            "range": "stddev: 0.000006008875117157459",
            "extra": "mean: 123.39160833957911 usec\nrounds: 5732"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_decode_small",
            "value": 196035.65304852862,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010140709677249187",
            "extra": "mean: 5.101112907010084 usec\nrounds: 19122"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_decode_medium",
            "value": 21938.51666878046,
            "unit": "iter/sec",
            "range": "stddev: 0.000002795868888082061",
            "extra": "mean: 45.581933140586806 usec\nrounds: 12818"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_decode_large",
            "value": 2596.032280525034,
            "unit": "iter/sec",
            "range": "stddev: 0.00002363039973634969",
            "extra": "mean: 385.2032224336422 usec\nrounds: 2113"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_roundtrip_small",
            "value": 137201.5037919534,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012769103825595773",
            "extra": "mean: 7.2885498508555555 usec\nrounds: 32136"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_roundtrip_medium",
            "value": 15253.620394917585,
            "unit": "iter/sec",
            "range": "stddev: 0.000004881878771494981",
            "extra": "mean: 65.55820678041745 usec\nrounds: 8908"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_roundtrip_large",
            "value": 1927.502543358489,
            "unit": "iter/sec",
            "range": "stddev: 0.000019532547532737284",
            "extra": "mean: 518.8060599170965 usec\nrounds: 1719"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_to_dict_large",
            "value": 9765.004758702697,
            "unit": "iter/sec",
            "range": "stddev: 0.000005882634608872027",
            "extra": "mean: 102.40650411447955 usec\nrounds: 6683"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_from_dict_large",
            "value": 6019.381420669396,
            "unit": "iter/sec",
            "range": "stddev: 0.000007536409589128103",
            "extra": "mean: 166.13002734237654 usec\nrounds: 4718"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_zerodep_small",
            "value": 492602.1649499166,
            "unit": "iter/sec",
            "range": "stddev: 5.58766721708271e-7",
            "extra": "mean: 2.0300357390870807 usec\nrounds: 55206"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_google_small",
            "value": 5792513.7932099225,
            "unit": "iter/sec",
            "range": "stddev: 2.690384635292562e-8",
            "extra": "mean: 172.63661955750814 nsec\nrounds: 194213"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_zerodep_medium",
            "value": 56169.75739057099,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016320628987398196",
            "extra": "mean: 17.80317463446738 usec\nrounds: 21210"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_google_medium",
            "value": 3016616.800276518,
            "unit": "iter/sec",
            "range": "stddev: 4.7987571115889776e-8",
            "extra": "mean: 331.49719245359074 nsec\nrounds: 152161"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_zerodep_large",
            "value": 8088.732839031924,
            "unit": "iter/sec",
            "range": "stddev: 0.000008563175748773147",
            "extra": "mean: 123.62875865729322 usec\nrounds: 5892"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_google_large",
            "value": 403355.3095842313,
            "unit": "iter/sec",
            "range": "stddev: 5.350591547776847e-7",
            "extra": "mean: 2.4792037596598773 usec\nrounds: 155232"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_zerodep_small",
            "value": 199878.79152243314,
            "unit": "iter/sec",
            "range": "stddev: 7.894131309733482e-7",
            "extra": "mean: 5.003032049489684 usec\nrounds: 44088"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_google_small",
            "value": 1347134.860587842,
            "unit": "iter/sec",
            "range": "stddev: 0.00001992128802037762",
            "extra": "mean: 742.3161772857954 nsec\nrounds: 144030"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_zerodep_medium",
            "value": 22151.017112245725,
            "unit": "iter/sec",
            "range": "stddev: 0.000003454551288184611",
            "extra": "mean: 45.14465385190692 usec\nrounds: 13136"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_google_medium",
            "value": 800140.3678517049,
            "unit": "iter/sec",
            "range": "stddev: 0.000001164183285601572",
            "extra": "mean: 1.249780713707643 usec\nrounds: 107216"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_zerodep_large",
            "value": 2644.944563704849,
            "unit": "iter/sec",
            "range": "stddev: 0.00012149802567996515",
            "extra": "mean: 378.0797577848935 usec\nrounds: 2312"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_google_large",
            "value": 221382.66949855062,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018172595633520092",
            "extra": "mean: 4.517065415576927 usec\nrounds: 63456"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_zerodep_small",
            "value": 137561.72060292133,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013933809922254073",
            "extra": "mean: 7.2694641766407475 usec\nrounds: 23965"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_google_small",
            "value": 958663.2139907213,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011214578687256733",
            "extra": "mean: 1.0431191949435528 usec\nrounds: 51185"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_zerodep_medium",
            "value": 15190.089396607042,
            "unit": "iter/sec",
            "range": "stddev: 0.000005095071269805267",
            "extra": "mean: 65.83239728815332 usec\nrounds: 8037"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_google_medium",
            "value": 557130.3793555783,
            "unit": "iter/sec",
            "range": "stddev: 0.000001226744125488436",
            "extra": "mean: 1.7949119937718712 usec\nrounds: 85676"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_zerodep_large",
            "value": 1938.3436151243727,
            "unit": "iter/sec",
            "range": "stddev: 0.00001433279719793004",
            "extra": "mean: 515.9044001266183 usec\nrounds: 1597"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_google_large",
            "value": 141785.49551446614,
            "unit": "iter/sec",
            "range": "stddev: 0.000002576220932812629",
            "extra": "mean: 7.05290760787285 usec\nrounds: 27773"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[10items]",
            "value": 183166.0707689645,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010605254813600096",
            "extra": "mean: 5.459526405746534 usec\nrounds: 27475"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[50items]",
            "value": 96483.54209772295,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013776423552025952",
            "extra": "mean: 10.364461940951072 usec\nrounds: 30019"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[100items]",
            "value": 60773.45995643446,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017832718160596868",
            "extra": "mean: 16.454551060888278 usec\nrounds: 29514"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[500items]",
            "value": 11562.829280710697,
            "unit": "iter/sec",
            "range": "stddev: 0.000004606845055470919",
            "extra": "mean: 86.48402356577353 usec\nrounds: 5771"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[1Kitems]",
            "value": 5570.835664009188,
            "unit": "iter/sec",
            "range": "stddev: 0.000008670634335215838",
            "extra": "mean: 179.50628241658194 usec\nrounds: 4203"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[5Kitems]",
            "value": 1113.0660248594593,
            "unit": "iter/sec",
            "range": "stddev: 0.000025643239805367724",
            "extra": "mean: 898.4193009810577 usec\nrounds: 1020"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[10Kitems]",
            "value": 560.201183125314,
            "unit": "iter/sec",
            "range": "stddev: 0.000149653171879875",
            "extra": "mean: 1.7850729882809002 msec\nrounds: 512"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[50Kitems]",
            "value": 82.00102998901521,
            "unit": "iter/sec",
            "range": "stddev: 0.00014395432851257688",
            "extra": "mean: 12.19496877214785 msec\nrounds: 79"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[10items]",
            "value": 87157.51143469039,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014657664188709436",
            "extra": "mean: 11.473480409652684 usec\nrounds: 23251"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[50items]",
            "value": 41046.91613309209,
            "unit": "iter/sec",
            "range": "stddev: 0.0000022732623945085536",
            "extra": "mean: 24.362366146035473 usec\nrounds: 22532"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[100items]",
            "value": 24294.9304606194,
            "unit": "iter/sec",
            "range": "stddev: 0.00000306884754698888",
            "extra": "mean: 41.1608504754084 usec\nrounds: 16412"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[500items]",
            "value": 4072.013328258662,
            "unit": "iter/sec",
            "range": "stddev: 0.000022992591665595474",
            "extra": "mean: 245.57876396432022 usec\nrounds: 3724"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[1Kitems]",
            "value": 1946.1546090953034,
            "unit": "iter/sec",
            "range": "stddev: 0.00006134740511134332",
            "extra": "mean: 513.833790659039 usec\nrounds: 1820"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[5Kitems]",
            "value": 377.8328443852576,
            "unit": "iter/sec",
            "range": "stddev: 0.00027033930102996314",
            "extra": "mean: 2.64667303242793 msec\nrounds: 370"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[10Kitems]",
            "value": 191.42583353859007,
            "unit": "iter/sec",
            "range": "stddev: 0.0000781372088694804",
            "extra": "mean: 5.223955312167452 msec\nrounds: 189"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[50Kitems]",
            "value": 31.240378593243594,
            "unit": "iter/sec",
            "range": "stddev: 0.001592547499266067",
            "extra": "mean: 32.00985535483464 msec\nrounds: 31"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[10items]",
            "value": 56821.29630350703,
            "unit": "iter/sec",
            "range": "stddev: 0.000002161936675589116",
            "extra": "mean: 17.599035309905094 usec\nrounds: 14670"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[50items]",
            "value": 27362.747696449485,
            "unit": "iter/sec",
            "range": "stddev: 0.0000035232523237126454",
            "extra": "mean: 36.54603737510459 usec\nrounds: 15866"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[100items]",
            "value": 16570.399271016668,
            "unit": "iter/sec",
            "range": "stddev: 0.000004466604025354651",
            "extra": "mean: 60.348576014646966 usec\nrounds: 11557"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[500items]",
            "value": 2915.03370700608,
            "unit": "iter/sec",
            "range": "stddev: 0.00006794723629029586",
            "extra": "mean: 343.0492064625427 usec\nrounds: 2630"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[1Kitems]",
            "value": 1430.6720045063068,
            "unit": "iter/sec",
            "range": "stddev: 0.000021378345554313117",
            "extra": "mean: 698.9722290295865 usec\nrounds: 1371"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[5Kitems]",
            "value": 277.8308998014045,
            "unit": "iter/sec",
            "range": "stddev: 0.00028056661980857187",
            "extra": "mean: 3.599311670209495 msec\nrounds: 282"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[10Kitems]",
            "value": 140.9139382113034,
            "unit": "iter/sec",
            "range": "stddev: 0.00008629277178652966",
            "extra": "mean: 7.096530071428982 msec\nrounds: 140"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[50Kitems]",
            "value": 21.668181016438112,
            "unit": "iter/sec",
            "range": "stddev: 0.004516119415637971",
            "extra": "mean: 46.15062054546115 msec\nrounds: 22"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[10items]",
            "value": 4707002.098877596,
            "unit": "iter/sec",
            "range": "stddev: 3.61681519028244e-8",
            "extra": "mean: 212.44944850108612 nsec\nrounds: 198808"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[50items]",
            "value": 4103462.9602319836,
            "unit": "iter/sec",
            "range": "stddev: 4.901638288410507e-8",
            "extra": "mean: 243.69660691258352 nsec\nrounds: 197239"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[100items]",
            "value": 3149956.1703089504,
            "unit": "iter/sec",
            "range": "stddev: 5.018866409549979e-8",
            "extra": "mean: 317.46473472420394 nsec\nrounds: 197629"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[500items]",
            "value": 300776.2375842452,
            "unit": "iter/sec",
            "range": "stddev: 6.124229375620295e-7",
            "extra": "mean: 3.3247307301658338 usec\nrounds: 157953"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[1Kitems]",
            "value": 142906.69982987983,
            "unit": "iter/sec",
            "range": "stddev: 9.452047620951493e-7",
            "extra": "mean: 6.997572550415259 usec\nrounds: 102260"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[5Kitems]",
            "value": 27432.396053986708,
            "unit": "iter/sec",
            "range": "stddev: 0.000002307873096149264",
            "extra": "mean: 36.453250311493356 usec\nrounds: 20830"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[10Kitems]",
            "value": 13631.436996479386,
            "unit": "iter/sec",
            "range": "stddev: 0.000003797685681740938",
            "extra": "mean: 73.35983728335256 usec\nrounds: 9747"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[50Kitems]",
            "value": 2472.7240437645087,
            "unit": "iter/sec",
            "range": "stddev: 0.00002346546660228247",
            "extra": "mean: 404.4122927998008 usec\nrounds: 1875"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[10items]",
            "value": 1210666.4405845678,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011485680796881703",
            "extra": "mean: 825.9913436744409 nsec\nrounds: 171204"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[50items]",
            "value": 1121615.83757088,
            "unit": "iter/sec",
            "range": "stddev: 0.0000023179439471295136",
            "extra": "mean: 891.5708627703872 nsec\nrounds: 179857"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[100items]",
            "value": 892881.8992959196,
            "unit": "iter/sec",
            "range": "stddev: 5.088250452538879e-7",
            "extra": "mean: 1.1199689463842286 usec\nrounds: 172682"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[500items]",
            "value": 270169.30562364863,
            "unit": "iter/sec",
            "range": "stddev: 0.0000020207268072712097",
            "extra": "mean: 3.7013827225547984 usec\nrounds: 138620"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[1Kitems]",
            "value": 142701.6834201358,
            "unit": "iter/sec",
            "range": "stddev: 0.00004984933972355316",
            "extra": "mean: 7.007625810943277 usec\nrounds: 70141"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[5Kitems]",
            "value": 32839.02921881312,
            "unit": "iter/sec",
            "range": "stddev: 0.0000501983380770054",
            "extra": "mean: 30.451570091697803 usec\nrounds: 22649"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[10Kitems]",
            "value": 16947.42230301576,
            "unit": "iter/sec",
            "range": "stddev: 0.000005822190664802967",
            "extra": "mean: 59.006023578113826 usec\nrounds: 11324"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[50Kitems]",
            "value": 3029.8834414840503,
            "unit": "iter/sec",
            "range": "stddev: 0.00003411148884311335",
            "extra": "mean: 330.0456995501436 usec\nrounds: 2889"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParseSimple::test_zerodep",
            "value": 76816.51801040498,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017984298457093178",
            "extra": "mean: 13.018033437346737 usec\nrounds: 22400"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParseSimple::test_packaging",
            "value": 172989.9604078132,
            "unit": "iter/sec",
            "range": "stddev: 8.220965608827062e-7",
            "extra": "mean: 5.780682287241187 usec\nrounds: 44600"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParsePrerelease::test_zerodep",
            "value": 51980.37393192631,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017944232890094419",
            "extra": "mean: 19.23803013248046 usec\nrounds: 19746"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParsePrerelease::test_packaging",
            "value": 48543.154692690965,
            "unit": "iter/sec",
            "range": "stddev: 0.0000024590473275628508",
            "extra": "mean: 20.600226877108337 usec\nrounds: 19526"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParseComplex::test_zerodep",
            "value": 27824.77425774106,
            "unit": "iter/sec",
            "range": "stddev: 0.0000034955203816354737",
            "extra": "mean: 35.93919543558534 usec\nrounds: 1402"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParseComplex::test_packaging",
            "value": 45959.45000259877,
            "unit": "iter/sec",
            "range": "stddev: 0.0000034593214070347338",
            "extra": "mean: 21.758310857581087 usec\nrounds: 13051"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestSort::test_zerodep",
            "value": 600078.9837641651,
            "unit": "iter/sec",
            "range": "stddev: 4.655142191149353e-7",
            "extra": "mean: 1.666447296199606 usec\nrounds: 73287"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestSort::test_packaging",
            "value": 546398.1956292345,
            "unit": "iter/sec",
            "range": "stddev: 4.932131566564625e-7",
            "extra": "mean: 1.83016709791363 usec\nrounds: 30533"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestCompare::test_zerodep",
            "value": 311591.6124353876,
            "unit": "iter/sec",
            "range": "stddev: 6.493055392488249e-7",
            "extra": "mean: 3.2093290065930846 usec\nrounds: 73497"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestCompare::test_packaging",
            "value": 275316.47340447415,
            "unit": "iter/sec",
            "range": "stddev: 7.07677107109576e-7",
            "extra": "mean: 3.6321836744250158 usec\nrounds: 54455"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestPropertyAccess::test_zerodep",
            "value": 628018.7029636519,
            "unit": "iter/sec",
            "range": "stddev: 6.941051303508462e-7",
            "extra": "mean: 1.5923092660790987 usec\nrounds: 24972"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestPropertyAccess::test_packaging",
            "value": 111757.08973160062,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012373290922156574",
            "extra": "mean: 8.947978176611718 usec\nrounds: 26897"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSmall::test_zerodep",
            "value": 3497.1332973432727,
            "unit": "iter/sec",
            "range": "stddev: 0.00044452207335706823",
            "extra": "mean: 285.9484940879111 usec\nrounds: 1607"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSmall::test_readability_lxml",
            "value": 1323.7920980476829,
            "unit": "iter/sec",
            "range": "stddev: 0.0000777626726292879",
            "extra": "mean: 755.4056271183302 usec\nrounds: 590"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSmall::test_mozilla_js",
            "value": 52.785498683421764,
            "unit": "iter/sec",
            "range": "stddev: 0.004132558097347293",
            "extra": "mean: 18.94459699997242 msec\nrounds: 6"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestMedium::test_zerodep",
            "value": 360.6546055245045,
            "unit": "iter/sec",
            "range": "stddev: 0.00014855073517624118",
            "extra": "mean: 2.7727359769763305 msec\nrounds: 304"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestMedium::test_readability_lxml",
            "value": 246.7460269116333,
            "unit": "iter/sec",
            "range": "stddev: 0.000155747990992532",
            "extra": "mean: 4.052750159815656 msec\nrounds: 219"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestMedium::test_mozilla_js",
            "value": 33.01282495623246,
            "unit": "iter/sec",
            "range": "stddev: 0.00582949609277391",
            "extra": "mean: 30.29125805882332 msec\nrounds: 17"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestLarge::test_zerodep",
            "value": 28.26492668609059,
            "unit": "iter/sec",
            "range": "stddev: 0.0008298042479858203",
            "extra": "mean: 35.37953631035274 msec\nrounds: 29"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestLarge::test_readability_lxml",
            "value": 26.95215754856023,
            "unit": "iter/sec",
            "range": "stddev: 0.0009137734146546643",
            "extra": "mean: 37.1027810370387 msec\nrounds: 27"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestLarge::test_mozilla_js",
            "value": 1.2695755459867213,
            "unit": "iter/sec",
            "range": "stddev: 0.16551055748969257",
            "extra": "mean: 787.6648248000038 msec\nrounds: 5"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestIsProbablyReadable::test_zerodep",
            "value": 604.0753095054185,
            "unit": "iter/sec",
            "range": "stddev: 0.00025588153221889933",
            "extra": "mean: 1.655422733332275 msec\nrounds: 540"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticSmall::test_zerodep",
            "value": 2252.9530177982892,
            "unit": "iter/sec",
            "range": "stddev: 0.000058852563594197656",
            "extra": "mean: 443.86189685271626 usec\nrounds: 1842"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticSmall::test_readability_lxml",
            "value": 1153.2401479076516,
            "unit": "iter/sec",
            "range": "stddev: 0.0000701896187350327",
            "extra": "mean: 867.1220836478174 usec\nrounds: 801"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticSmall::test_mozilla_js",
            "value": 89.74887972000579,
            "unit": "iter/sec",
            "range": "stddev: 0.0032068446538086968",
            "extra": "mean: 11.142200360826248 msec\nrounds: 97"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticMedium::test_zerodep",
            "value": 900.6813332872027,
            "unit": "iter/sec",
            "range": "stddev: 0.00009349780150085519",
            "extra": "mean: 1.110270595206315 msec\nrounds: 751"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticMedium::test_readability_lxml",
            "value": 369.85485259066957,
            "unit": "iter/sec",
            "range": "stddev: 0.0001611697260556308",
            "extra": "mean: 2.7037633628312365 msec\nrounds: 339"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticMedium::test_mozilla_js",
            "value": 62.05271378545892,
            "unit": "iter/sec",
            "range": "stddev: 0.003429522010355622",
            "extra": "mean: 16.115330643836153 msec\nrounds: 73"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticLarge::test_zerodep",
            "value": 178.656150621059,
            "unit": "iter/sec",
            "range": "stddev: 0.0009072671693697264",
            "extra": "mean: 5.597344376466855 msec\nrounds: 170"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticLarge::test_readability_lxml",
            "value": 67.01624308646872,
            "unit": "iter/sec",
            "range": "stddev: 0.002188092693546627",
            "extra": "mean: 14.921755591547186 msec\nrounds: 71"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticLarge::test_mozilla_js",
            "value": 19.271522515607405,
            "unit": "iter/sec",
            "range": "stddev: 0.004018001690609719",
            "extra": "mean: 51.89003614997887 msec\nrounds: 20"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfTiny::test_zerodep",
            "value": 51423.507025232604,
            "unit": "iter/sec",
            "range": "stddev: 0.0000022771517378375734",
            "extra": "mean: 19.44635941514681 usec\nrounds: 12167"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfTiny::test_allof_merge_js",
            "value": 5133.249972402216,
            "unit": "iter/sec",
            "range": "stddev: 0.00013643752300240172",
            "extra": "mean: 194.80835832587132 usec\nrounds: 787"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfSmall::test_zerodep",
            "value": 26392.584868055943,
            "unit": "iter/sec",
            "range": "stddev: 0.0000037217531890107645",
            "extra": "mean: 37.88943011831866 usec\nrounds: 10346"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfSmall::test_allof_merge_js",
            "value": 4861.901107107832,
            "unit": "iter/sec",
            "range": "stddev: 0.0001917017102952295",
            "extra": "mean: 205.680859805654 usec\nrounds: 1341"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfMedium::test_zerodep",
            "value": 10054.420428927651,
            "unit": "iter/sec",
            "range": "stddev: 0.00000847291609913006",
            "extra": "mean: 99.45874126398098 usec\nrounds: 5523"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfMedium::test_allof_merge_js",
            "value": 2521.9223890133576,
            "unit": "iter/sec",
            "range": "stddev: 0.0001061679536908398",
            "extra": "mean: 396.52290822130584 usec\nrounds: 523"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfLarge::test_zerodep",
            "value": 3459.152879266672,
            "unit": "iter/sec",
            "range": "stddev: 0.000013813097155442066",
            "extra": "mean: 289.0881192310865 usec\nrounds: 2340"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfLarge::test_allof_merge_js",
            "value": 1148.1970434809157,
            "unit": "iter/sec",
            "range": "stddev: 0.00026684101660287866",
            "extra": "mean: 870.9306522583996 usec\nrounds: 509"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfXlarge::test_zerodep",
            "value": 567.1262822139529,
            "unit": "iter/sec",
            "range": "stddev: 0.000046446696039572755",
            "extra": "mean: 1.763275713649155 msec\nrounds: 447"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfXlarge::test_allof_merge_js",
            "value": 276.4714575102918,
            "unit": "iter/sec",
            "range": "stddev: 0.00037916300498351204",
            "extra": "mean: 3.617009904043257 msec\nrounds: 198"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchValidateMedium::test_ours",
            "value": 35867.309461236924,
            "unit": "iter/sec",
            "range": "stddev: 0.0000029879258420040803",
            "extra": "mean: 27.88054122321987 usec\nrounds: 8830"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchValidateMedium::test_jsonschema_ref",
            "value": 251.48575329486385,
            "unit": "iter/sec",
            "range": "stddev: 0.00015239519264188256",
            "extra": "mean: 3.976368390250372 msec\nrounds: 205"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchValidateLarge::test_ours",
            "value": 11162.44133174255,
            "unit": "iter/sec",
            "range": "stddev: 0.000006527546890651871",
            "extra": "mean: 89.58613714334224 usec\nrounds: 4725"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchValidateLarge::test_jsonschema_ref",
            "value": 86.2865631248803,
            "unit": "iter/sec",
            "range": "stddev: 0.0005203074938866742",
            "extra": "mean: 11.589289963406305 msec\nrounds: 82"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchResolveOnceVsEveryTime::test_resolve_every_time",
            "value": 1521.9240271809813,
            "unit": "iter/sec",
            "range": "stddev: 0.00005367700817329582",
            "extra": "mean: 657.0630216360228 usec\nrounds: 1294"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchResolveOnceVsEveryTime::test_resolve_once",
            "value": 5530.327657484286,
            "unit": "iter/sec",
            "range": "stddev: 0.000009101739405590583",
            "extra": "mean: 180.8211125875486 usec\nrounds: 4894"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeSmallRGBA::test_zerodep",
            "value": 684.3639876423229,
            "unit": "iter/sec",
            "range": "stddev: 0.0000566336990959651",
            "extra": "mean: 1.4612107271235342 msec\nrounds: 612"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeSmallRGBA::test_pillow",
            "value": 16940.708391112355,
            "unit": "iter/sec",
            "range": "stddev: 0.000006140801075130395",
            "extra": "mean: 59.02940874211804 usec\nrounds: 2860"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumRGBA::test_zerodep",
            "value": 38.75689226309969,
            "unit": "iter/sec",
            "range": "stddev: 0.00020256662916189847",
            "extra": "mean: 25.801862368415353 msec\nrounds: 38"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumRGBA::test_pillow",
            "value": 801.589206603308,
            "unit": "iter/sec",
            "range": "stddev: 0.0000400040761503945",
            "extra": "mean: 1.2475217876715772 msec\nrounds: 730"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeLargeRGBA::test_zerodep",
            "value": 2.1160994223750436,
            "unit": "iter/sec",
            "range": "stddev: 0.001820322720513361",
            "extra": "mean: 472.56758800001535 msec\nrounds: 5"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeLargeRGBA::test_pillow",
            "value": 45.49281664719448,
            "unit": "iter/sec",
            "range": "stddev: 0.00017923384210441286",
            "extra": "mean: 21.981492325594868 msec\nrounds: 43"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumRGB::test_zerodep",
            "value": 44.729088924546076,
            "unit": "iter/sec",
            "range": "stddev: 0.0011016167770979953",
            "extra": "mean: 22.35681575555696 msec\nrounds: 45"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumRGB::test_pillow",
            "value": 988.3328839187886,
            "unit": "iter/sec",
            "range": "stddev: 0.000017652744827483713",
            "extra": "mean: 1.011804844573167 msec\nrounds: 875"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumGray::test_zerodep",
            "value": 172.4813020960924,
            "unit": "iter/sec",
            "range": "stddev: 0.00039860041012081593",
            "extra": "mean: 5.797729886355347 msec\nrounds: 176"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumGray::test_pillow",
            "value": 3592.674719539704,
            "unit": "iter/sec",
            "range": "stddev: 0.000010398030003027445",
            "extra": "mean: 278.3441524948634 usec\nrounds: 2387"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeSmallRGBA::test_zerodep",
            "value": 73.5140843994802,
            "unit": "iter/sec",
            "range": "stddev: 0.00010233450044771208",
            "extra": "mean: 13.602835540546716 msec\nrounds: 74"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeSmallRGBA::test_pillow",
            "value": 1891.8336983643858,
            "unit": "iter/sec",
            "range": "stddev: 0.000014027061476553287",
            "extra": "mean: 528.5876876305595 usec\nrounds: 1415"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeMediumRGBA::test_zerodep",
            "value": 4.214825242323672,
            "unit": "iter/sec",
            "range": "stddev: 0.0033276226487102883",
            "extra": "mean: 237.25776100000076 msec\nrounds: 5"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeMediumRGBA::test_pillow",
            "value": 90.11394394563183,
            "unit": "iter/sec",
            "range": "stddev: 0.00010744695868706597",
            "extra": "mean: 11.097061744443534 msec\nrounds: 90"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeLargeRGBA::test_zerodep",
            "value": 0.2672686622451493,
            "unit": "iter/sec",
            "range": "stddev: 0.03489004155350967",
            "extra": "mean: 3.7415535050000015 sec\nrounds: 5"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeLargeRGBA::test_pillow",
            "value": 5.582370061806966,
            "unit": "iter/sec",
            "range": "stddev: 0.0011107683953682685",
            "extra": "mean: 179.1353831666811 msec\nrounds: 6"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeBmpMediumRGB::test_zerodep",
            "value": 1621.0349440844266,
            "unit": "iter/sec",
            "range": "stddev: 0.00004639644072957368",
            "extra": "mean: 616.8898478402685 usec\nrounds: 1413"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeBmpMediumRGB::test_pillow",
            "value": 10643.93155795566,
            "unit": "iter/sec",
            "range": "stddev: 0.000009029349949969975",
            "extra": "mean: 93.95024710136958 usec\nrounds: 4658"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeBmpMediumRGB::test_zerodep",
            "value": 1690.786977766248,
            "unit": "iter/sec",
            "range": "stddev: 0.000050837400642543035",
            "extra": "mean: 591.4405617916052 usec\nrounds: 1497"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeBmpMediumRGB::test_pillow",
            "value": 11904.581418896203,
            "unit": "iter/sec",
            "range": "stddev: 0.0000063328658883557105",
            "extra": "mean: 84.00127352757612 usec\nrounds: 4548"
          },
          {
            "name": "png/test_png_benchmark.py::TestMatrixRoundTrip::test_zerodep_encode",
            "value": 12.018972055562651,
            "unit": "iter/sec",
            "range": "stddev: 0.0005203244299019627",
            "extra": "mean: 83.20179091665143 msec\nrounds: 12"
          },
          {
            "name": "png/test_png_benchmark.py::TestMatrixRoundTrip::test_zerodep_decode",
            "value": 60.958932642127166,
            "unit": "iter/sec",
            "range": "stddev: 0.00016449962836954655",
            "extra": "mean: 16.40448670370789 msec\nrounds: 54"
          },
          {
            "name": "png/test_png_benchmark.py::TestMatrixRoundTrip::test_pillow_encode",
            "value": 387.46196115344196,
            "unit": "iter/sec",
            "range": "stddev: 0.000028932030923251705",
            "extra": "mean: 2.5808985145872985 msec\nrounds: 377"
          },
          {
            "name": "png/test_png_benchmark.py::TestMatrixRoundTrip::test_pillow_decode",
            "value": 3948.0361831057694,
            "unit": "iter/sec",
            "range": "stddev: 0.000013161062806227392",
            "extra": "mean: 253.29048509715992 usec\nrounds: 2080"
          },
          {
            "name": "llmstxt/test_llmstxt_benchmark.py::TestParseSmall::test_zerodep",
            "value": 84812.66857528847,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015973332127194003",
            "extra": "mean: 11.79069137663434 usec\nrounds: 15446"
          },
          {
            "name": "llmstxt/test_llmstxt_benchmark.py::TestParseMedium::test_zerodep",
            "value": 20780.414797963393,
            "unit": "iter/sec",
            "range": "stddev: 0.00000414557986780711",
            "extra": "mean: 48.12223479283032 usec\nrounds: 13284"
          },
          {
            "name": "llmstxt/test_llmstxt_benchmark.py::TestParseLarge::test_zerodep",
            "value": 840.4468212982748,
            "unit": "iter/sec",
            "range": "stddev: 0.00006528793942818283",
            "extra": "mean: 1.1898432770026501 msec\nrounds: 574"
          },
          {
            "name": "llmstxt/test_llmstxt_benchmark.py::TestCandidateUrls::test_zerodep",
            "value": 79769.75433007615,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018564114900313386",
            "extra": "mean: 12.536079725933956 usec\nrounds: 14437"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateDefault::test_zerodep",
            "value": 184934.1939047674,
            "unit": "iter/sec",
            "range": "stddev: 0.000014986492103809083",
            "extra": "mean: 5.407328838900144 usec\nrounds: 17726"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateDefault::test_ua_generator",
            "value": 74868.81342106644,
            "unit": "iter/sec",
            "range": "stddev: 0.0000033537958707013937",
            "extra": "mean: 13.356696257171105 usec\nrounds: 6973"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateChromeDesktop::test_zerodep",
            "value": 203857.23449149143,
            "unit": "iter/sec",
            "range": "stddev: 0.0000059115346765893605",
            "extra": "mean: 4.905393730541055 usec\nrounds: 47690"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateChromeDesktop::test_ua_generator",
            "value": 83218.85243009386,
            "unit": "iter/sec",
            "range": "stddev: 0.000001958175295945588",
            "extra": "mean: 12.016507928176823 usec\nrounds: 20812"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateEdgeMobile::test_zerodep",
            "value": 193691.39235848872,
            "unit": "iter/sec",
            "range": "stddev: 0.000006111466021863709",
            "extra": "mean: 5.162852039130246 usec\nrounds: 45681"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateEdgeMobile::test_ua_generator",
            "value": 67191.4167915877,
            "unit": "iter/sec",
            "range": "stddev: 0.0000033857735401473583",
            "extra": "mean: 14.882853312972545 usec\nrounds: 15816"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestHeadersGet::test_zerodep",
            "value": 127224.69951996935,
            "unit": "iter/sec",
            "range": "stddev: 0.000007337840532588414",
            "extra": "mean: 7.860108955046412 usec\nrounds: 20614"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestHeadersGet::test_ua_generator",
            "value": 61765.47870985124,
            "unit": "iter/sec",
            "range": "stddev: 0.0000029084936993357565",
            "extra": "mean: 16.190273610564695 usec\nrounds: 9667"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetJSON::test_zerodep",
            "value": 2455.0916891604616,
            "unit": "iter/sec",
            "range": "stddev: 0.00025074735196396394",
            "extra": "mean: 407.31676312340016 usec\nrounds: 743"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetJSON::test_flask",
            "value": 1229.2572410125592,
            "unit": "iter/sec",
            "range": "stddev: 0.00020519399315368554",
            "extra": "mean: 813.499377214393 usec\nrounds: 395"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetJSON::test_microdot",
            "value": 1261.720029735158,
            "unit": "iter/sec",
            "range": "stddev: 0.0002792612585122513",
            "extra": "mean: 792.5688555565735 usec\nrounds: 720"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetJSON::test_bottle",
            "value": 1450.1636865963712,
            "unit": "iter/sec",
            "range": "stddev: 0.00016613963585627282",
            "extra": "mean: 689.577327885699 usec\nrounds: 918"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestPostJSON::test_zerodep",
            "value": 1920.0480418449156,
            "unit": "iter/sec",
            "range": "stddev: 0.00014274203586359186",
            "extra": "mean: 520.8203014749206 usec\nrounds: 1287"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestPostJSON::test_flask",
            "value": 1106.2578366804241,
            "unit": "iter/sec",
            "range": "stddev: 0.00008945861076113363",
            "extra": "mean: 903.9483986849986 usec\nrounds: 760"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestPostJSON::test_microdot",
            "value": 1054.261005351066,
            "unit": "iter/sec",
            "range": "stddev: 0.00015059396731669406",
            "extra": "mean: 948.5317155091047 usec\nrounds: 935"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestPostJSON::test_bottle",
            "value": 1276.454037434187,
            "unit": "iter/sec",
            "range": "stddev: 0.00019171913685660114",
            "extra": "mean: 783.4202961276303 usec\nrounds: 878"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetText::test_zerodep",
            "value": 2525.2641782944947,
            "unit": "iter/sec",
            "range": "stddev: 0.00008253658608577477",
            "extra": "mean: 395.9981726250031 usec\nrounds: 1622"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetText::test_flask",
            "value": 1249.6797734273275,
            "unit": "iter/sec",
            "range": "stddev: 0.00008330881109125815",
            "extra": "mean: 800.2049975230337 usec\nrounds: 807"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetText::test_microdot",
            "value": 1265.3739943066785,
            "unit": "iter/sec",
            "range": "stddev: 0.0001559711011851766",
            "extra": "mean: 790.280189492845 usec\nrounds: 971"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetText::test_bottle",
            "value": 1333.647251157916,
            "unit": "iter/sec",
            "range": "stddev: 0.00008509984685155308",
            "extra": "mean: 749.8234627873057 usec\nrounds: 1048"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestSyncVsAsyncHandler::test_async_handler",
            "value": 2321.7802746027564,
            "unit": "iter/sec",
            "range": "stddev: 0.00019007282668295506",
            "extra": "mean: 430.70397786504344 usec\nrounds: 1536"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestSyncVsAsyncHandler::test_sync_handler",
            "value": 1874.7378299104569,
            "unit": "iter/sec",
            "range": "stddev: 0.00015408254690964514",
            "extra": "mean: 533.4079165873359 usec\nrounds: 1043"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentGet::test_zerodep",
            "value": 111.08250439076893,
            "unit": "iter/sec",
            "range": "stddev: 0.0050744457131691525",
            "extra": "mean: 9.002317741074453 msec\nrounds: 112"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentGet::test_flask",
            "value": 93.2374165582834,
            "unit": "iter/sec",
            "range": "stddev: 0.0011732486168463906",
            "extra": "mean: 10.725307895836997 msec\nrounds: 96"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentGet::test_microdot",
            "value": 89.11143263561296,
            "unit": "iter/sec",
            "range": "stddev: 0.0019392617317504164",
            "extra": "mean: 11.221904647062702 msec\nrounds: 102"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentGet::test_bottle",
            "value": 0.9764477933211895,
            "unit": "iter/sec",
            "range": "stddev: 0.0006788320125526881",
            "extra": "mean: 1.0241202927999893 sec\nrounds: 5"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentPost::test_zerodep",
            "value": 102.36466158290092,
            "unit": "iter/sec",
            "range": "stddev: 0.003702518177439262",
            "extra": "mean: 9.768996297517589 msec\nrounds: 121"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentPost::test_flask",
            "value": 80.93813784809198,
            "unit": "iter/sec",
            "range": "stddev: 0.0015101390923180538",
            "extra": "mean: 12.355114987656883 msec\nrounds: 81"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentPost::test_microdot",
            "value": 88.1902177781319,
            "unit": "iter/sec",
            "range": "stddev: 0.001843678335964238",
            "extra": "mean: 11.339126098041739 msec\nrounds: 102"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentPost::test_bottle",
            "value": 0.9754904379140052,
            "unit": "iter/sec",
            "range": "stddev: 0.0030193080585076497",
            "extra": "mean: 1.025125373999981 sec\nrounds: 5"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestLargePayload::test_zerodep",
            "value": 1273.1406630209383,
            "unit": "iter/sec",
            "range": "stddev: 0.00018146756343778508",
            "extra": "mean: 785.4591633474155 usec\nrounds: 753"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestLargePayload::test_flask",
            "value": 767.2435035227089,
            "unit": "iter/sec",
            "range": "stddev: 0.0002437889681758437",
            "extra": "mean: 1.303367177967121 msec\nrounds: 590"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestLargePayload::test_microdot",
            "value": 923.9561874877826,
            "unit": "iter/sec",
            "range": "stddev: 0.00023958812696643479",
            "extra": "mean: 1.082302400851905 msec\nrounds: 706"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestLargePayload::test_bottle",
            "value": 934.3553989235078,
            "unit": "iter/sec",
            "range": "stddev: 0.00021120404519989186",
            "extra": "mean: 1.0702565652771128 msec\nrounds: 697"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestJsonRpcRoundtrip::test_zerodep",
            "value": 8544.746487679819,
            "unit": "iter/sec",
            "range": "stddev: 0.00001782021784387893",
            "extra": "mean: 117.03097352763395 usec\nrounds: 3891"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestJsonRpcRoundtrip::test_websockets",
            "value": 7001.204544778484,
            "unit": "iter/sec",
            "range": "stddev: 0.00005995109604352897",
            "extra": "mean: 142.83256454002654 usec\nrounds: 3649"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestLargePayload::test_zerodep",
            "value": 169.3804665588871,
            "unit": "iter/sec",
            "range": "stddev: 0.0012297053374054298",
            "extra": "mean: 5.903868493905337 msec\nrounds: 164"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestLargePayload::test_websockets",
            "value": 315.2141299793512,
            "unit": "iter/sec",
            "range": "stddev: 0.0007276490714257077",
            "extra": "mean: 3.172446616100323 msec\nrounds: 323"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestBurstMessages::test_zerodep",
            "value": 185.6451476207857,
            "unit": "iter/sec",
            "range": "stddev: 0.0006161945940509289",
            "extra": "mean: 5.386620726778615 msec\nrounds: 183"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestBurstMessages::test_websockets",
            "value": 121.83147676171073,
            "unit": "iter/sec",
            "range": "stddev: 0.0012450003659855726",
            "extra": "mean: 8.208059416007018 msec\nrounds: 125"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestConnectionSetup::test_zerodep",
            "value": 2066.7418601729178,
            "unit": "iter/sec",
            "range": "stddev: 0.00020563456963643948",
            "extra": "mean: 483.853363243116 usec\nrounds: 1382"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestConnectionSetup::test_websockets",
            "value": 653.1581520840928,
            "unit": "iter/sec",
            "range": "stddev: 0.0014186125902612054",
            "extra": "mean: 1.5310227650213144 msec\nrounds: 566"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestConcurrentMessages::test_zerodep",
            "value": 62.892003958663565,
            "unit": "iter/sec",
            "range": "stddev: 0.00429025004962873",
            "extra": "mean: 15.900272483879835 msec\nrounds: 62"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestConcurrentMessages::test_websockets",
            "value": 44.015863772135745,
            "unit": "iter/sec",
            "range": "stddev: 0.006205861810394844",
            "extra": "mean: 22.719081583332468 msec\nrounds: 48"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestFullRenderPipeline::test_get_rendered_text",
            "value": 863.1010578291489,
            "unit": "iter/sec",
            "range": "stddev: 0.00023876675534899162",
            "extra": "mean: 1.158612877285976 msec\nrounds: 766"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestFullRenderPipeline::test_get_rendered_text_fresh_client",
            "value": 594.3138653311087,
            "unit": "iter/sec",
            "range": "stddev: 0.00020946213278396446",
            "extra": "mean: 1.6826126030946162 msec\nrounds: 388"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestRenderHtml::test_get_rendered_html",
            "value": 867.6073886817194,
            "unit": "iter/sec",
            "range": "stddev: 0.00011321158987383483",
            "extra": "mean: 1.152595071279238 msec\nrounds: 940"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestMultiTarget::test_multi_target_pipeline",
            "value": 176.2153206790716,
            "unit": "iter/sec",
            "range": "stddev: 0.000515755866757392",
            "extra": "mean: 5.674875465687961 msec\nrounds: 204"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestJsEvalThroughput::test_evaluate_burst",
            "value": 627.9642568266576,
            "unit": "iter/sec",
            "range": "stddev: 0.000174964915608267",
            "extra": "mean: 1.5924473234406378 msec\nrounds: 640"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestCommandThroughput::test_send_command_burst",
            "value": 164.30820413118624,
            "unit": "iter/sec",
            "range": "stddev: 0.0007748527710615932",
            "extra": "mean: 6.086123363636695 msec\nrounds: 176"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseSmall::test_zerodep",
            "value": 44935.36903536235,
            "unit": "iter/sec",
            "range": "stddev: 0.0000037035080429753385",
            "extra": "mean: 22.25418465380889 usec\nrounds: 3141"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseSmall::test_python_multipart",
            "value": 22081.84091956955,
            "unit": "iter/sec",
            "range": "stddev: 0.000003512863753120207",
            "extra": "mean: 45.28607934648111 usec\nrounds: 4890"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseMedium::test_zerodep",
            "value": 16509.78537120581,
            "unit": "iter/sec",
            "range": "stddev: 0.0000047255230766999975",
            "extra": "mean: 60.570139315321946 usec\nrounds: 8025"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseMedium::test_python_multipart",
            "value": 10609.705165569037,
            "unit": "iter/sec",
            "range": "stddev: 0.0000073162660984050395",
            "extra": "mean: 94.25332602504665 usec\nrounds: 6521"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseLarge::test_zerodep",
            "value": 2860.735686111045,
            "unit": "iter/sec",
            "range": "stddev: 0.000016801872653620894",
            "extra": "mean: 349.56043120482224 usec\nrounds: 2115"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseLarge::test_python_multipart",
            "value": 3412.0699339176904,
            "unit": "iter/sec",
            "range": "stddev: 0.000010034574175404568",
            "extra": "mean: 293.0772285935576 usec\nrounds: 2686"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestEncodeSmall::test_zerodep",
            "value": 287934.7536344631,
            "unit": "iter/sec",
            "range": "stddev: 7.588538688227928e-7",
            "extra": "mean: 3.47300903200283 usec\nrounds: 35097"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestEncodeMedium::test_zerodep",
            "value": 131772.13820772793,
            "unit": "iter/sec",
            "range": "stddev: 0.000002764865836404326",
            "extra": "mean: 7.588857656871153 usec\nrounds: 33869"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestEncodeLarge::test_zerodep",
            "value": 25876.43208128844,
            "unit": "iter/sec",
            "range": "stddev: 0.000006570636801549813",
            "extra": "mean: 38.64520413241639 usec\nrounds: 7451"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestRoundTrip::test_small",
            "value": 36601.08015826437,
            "unit": "iter/sec",
            "range": "stddev: 0.000004205951391874548",
            "extra": "mean: 27.32159804235188 usec\nrounds: 11643"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestRoundTrip::test_medium",
            "value": 14014.271322558627,
            "unit": "iter/sec",
            "range": "stddev: 0.000006558634604438288",
            "extra": "mean: 71.35583270678586 usec\nrounds: 8506"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseFormWithFile::test_zerodep",
            "value": 17325.988788868613,
            "unit": "iter/sec",
            "range": "stddev: 0.000004449131039709898",
            "extra": "mean: 57.716763654058674 usec\nrounds: 10455"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseFormWithFile::test_python_multipart",
            "value": 10735.629296464309,
            "unit": "iter/sec",
            "range": "stddev: 0.000010584740142697802",
            "extra": "mean: 93.14777665891853 usec\nrounds: 5861"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseMixedCharsets::test_zerodep",
            "value": 24394.71380832873,
            "unit": "iter/sec",
            "range": "stddev: 0.000004829826134473406",
            "extra": "mean: 40.99248746499271 usec\nrounds: 9453"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseMixedCharsets::test_python_multipart",
            "value": 13972.76956532697,
            "unit": "iter/sec",
            "range": "stddev: 0.000007842946500649186",
            "extra": "mean: 71.56777296903769 usec\nrounds: 7880"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseLargeBinary::test_zerodep",
            "value": 13409.889554316323,
            "unit": "iter/sec",
            "range": "stddev: 0.00000538721702925071",
            "extra": "mean: 74.57182968953863 usec\nrounds: 7140"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseLargeBinary::test_python_multipart",
            "value": 9556.259351438295,
            "unit": "iter/sec",
            "range": "stddev: 0.000009907291496701214",
            "extra": "mean: 104.6434554802546 usec\nrounds: 5941"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[100B]",
            "value": 84759.55290399946,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017583973212056296",
            "extra": "mean: 11.798080166050687 usec\nrounds: 17614"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[500B]",
            "value": 84354.31175236318,
            "unit": "iter/sec",
            "range": "stddev: 0.00000241920154388366",
            "extra": "mean: 11.854758568070292 usec\nrounds: 26260"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[1KB]",
            "value": 47903.899007626125,
            "unit": "iter/sec",
            "range": "stddev: 0.0000025699065068809497",
            "extra": "mean: 20.87512750978378 usec\nrounds: 18030"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[5KB]",
            "value": 19806.314067427058,
            "unit": "iter/sec",
            "range": "stddev: 0.000004360239992280365",
            "extra": "mean: 50.48894996795863 usec\nrounds: 10493"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[10KB]",
            "value": 19057.715452299537,
            "unit": "iter/sec",
            "range": "stddev: 0.000005806751686968576",
            "extra": "mean: 52.47218652744331 usec\nrounds: 10347"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[50KB]",
            "value": 8304.745513564869,
            "unit": "iter/sec",
            "range": "stddev: 0.000006998854560824509",
            "extra": "mean: 120.41308169727927 usec\nrounds: 4480"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[100KB]",
            "value": 6567.1378864933895,
            "unit": "iter/sec",
            "range": "stddev: 0.000008138357224695707",
            "extra": "mean: 152.2733369215068 usec\nrounds: 4274"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[500KB]",
            "value": 1986.735625823241,
            "unit": "iter/sec",
            "range": "stddev: 0.000015361821997718814",
            "extra": "mean: 503.3382333321935 usec\nrounds: 420"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[100B]",
            "value": 31702.3674967005,
            "unit": "iter/sec",
            "range": "stddev: 0.000004186293296646027",
            "extra": "mean: 31.543385524884776 usec\nrounds: 11260"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[500B]",
            "value": 31712.78626671491,
            "unit": "iter/sec",
            "range": "stddev: 0.000004498500095011441",
            "extra": "mean: 31.53302240899531 usec\nrounds: 14235"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[1KB]",
            "value": 20595.836431645683,
            "unit": "iter/sec",
            "range": "stddev: 0.000004891101583948357",
            "extra": "mean: 48.55350271006674 usec\nrounds: 11818"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[5KB]",
            "value": 11242.287285508006,
            "unit": "iter/sec",
            "range": "stddev: 0.0000065633938114275376",
            "extra": "mean: 88.94987066280197 usec\nrounds: 6889"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[10KB]",
            "value": 10971.481511428376,
            "unit": "iter/sec",
            "range": "stddev: 0.000006627296934715462",
            "extra": "mean: 91.14539353307539 usec\nrounds: 8040"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[50KB]",
            "value": 5958.44854395545,
            "unit": "iter/sec",
            "range": "stddev: 0.000013886268644651533",
            "extra": "mean: 167.82892268398464 usec\nrounds: 4876"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[100KB]",
            "value": 5419.659042468972,
            "unit": "iter/sec",
            "range": "stddev: 0.000010469699211561869",
            "extra": "mean: 184.513452260355 usec\nrounds: 3498"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[500KB]",
            "value": 2282.7763826658534,
            "unit": "iter/sec",
            "range": "stddev: 0.000027154175993683617",
            "extra": "mean: 438.0630567205133 usec\nrounds: 1481"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[100B]",
            "value": 409167.28075011185,
            "unit": "iter/sec",
            "range": "stddev: 7.140053131360399e-7",
            "extra": "mean: 2.4439881853865133 usec\nrounds: 82015"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[500B]",
            "value": 385182.4949405562,
            "unit": "iter/sec",
            "range": "stddev: 0.000004773160083867618",
            "extra": "mean: 2.596171978569084 usec\nrounds: 87482"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[1KB]",
            "value": 288889.3908512445,
            "unit": "iter/sec",
            "range": "stddev: 7.72481317331563e-7",
            "extra": "mean: 3.4615324469112188 usec\nrounds: 84876"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[5KB]",
            "value": 173317.84442670186,
            "unit": "iter/sec",
            "range": "stddev: 9.835550301662841e-7",
            "extra": "mean: 5.769746348437374 usec\nrounds: 28957"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[10KB]",
            "value": 166414.9085132968,
            "unit": "iter/sec",
            "range": "stddev: 0.000001226254477695576",
            "extra": "mean: 6.009077004781086 usec\nrounds: 31829"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[50KB]",
            "value": 85937.30500204682,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015506523195437907",
            "extra": "mean: 11.63639004011334 usec\nrounds: 14860"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[100KB]",
            "value": 69025.35112821971,
            "unit": "iter/sec",
            "range": "stddev: 0.000002197676828693041",
            "extra": "mean: 14.48743083019492 usec\nrounds: 6773"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[500KB]",
            "value": 20077.530762202783,
            "unit": "iter/sec",
            "range": "stddev: 0.000004963950506477832",
            "extra": "mean: 49.80692157038369 usec\nrounds: 2142"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[100B]",
            "value": 67874.94716381664,
            "unit": "iter/sec",
            "range": "stddev: 0.00000309997806820495",
            "extra": "mean: 14.732976477852619 usec\nrounds: 16750"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[500B]",
            "value": 65088.748603400636,
            "unit": "iter/sec",
            "range": "stddev: 0.0000027897613922188637",
            "extra": "mean: 15.363638439159573 usec\nrounds: 23653"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[1KB]",
            "value": 37227.13023788555,
            "unit": "iter/sec",
            "range": "stddev: 0.000004024006248315565",
            "extra": "mean: 26.862129678271938 usec\nrounds: 16433"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[5KB]",
            "value": 16725.66097679543,
            "unit": "iter/sec",
            "range": "stddev: 0.000005725856056470587",
            "extra": "mean: 59.788369582963774 usec\nrounds: 9765"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[10KB]",
            "value": 16000.428638383817,
            "unit": "iter/sec",
            "range": "stddev: 0.000007582685711681825",
            "extra": "mean: 62.498325676168186 usec\nrounds: 10231"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[50KB]",
            "value": 7166.961348148901,
            "unit": "iter/sec",
            "range": "stddev: 0.000024931416422203563",
            "extra": "mean: 139.52914651315683 usec\nrounds: 4921"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[100KB]",
            "value": 5702.5636943887885,
            "unit": "iter/sec",
            "range": "stddev: 0.000009992436000176474",
            "extra": "mean: 175.3597247820275 usec\nrounds: 4491"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[500KB]",
            "value": 1751.921433224488,
            "unit": "iter/sec",
            "range": "stddev: 0.00002153721641507583",
            "extra": "mean: 570.8018527745598 usec\nrounds: 1080"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectSmall::test_zerodep",
            "value": 441.81214730173497,
            "unit": "iter/sec",
            "range": "stddev: 0.00020037524448180004",
            "extra": "mean: 2.263405400026386 msec\nrounds: 5"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectSmall::test_boto3",
            "value": 260.27788414477897,
            "unit": "iter/sec",
            "range": "stddev: 0.0004281698581926457",
            "extra": "mean: 3.842047522730561 msec\nrounds: 132"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectSmall::test_minio",
            "value": 433.4226855528194,
            "unit": "iter/sec",
            "range": "stddev: 0.00025276032369575974",
            "extra": "mean: 2.3072165655669954 msec\nrounds: 244"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectMedium::test_zerodep",
            "value": 302.28210195394416,
            "unit": "iter/sec",
            "range": "stddev: 0.0002946725619055582",
            "extra": "mean: 3.30816807722331 msec\nrounds: 259"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectMedium::test_boto3",
            "value": 208.40908401985794,
            "unit": "iter/sec",
            "range": "stddev: 0.0009019073398645409",
            "extra": "mean: 4.7982553385471265 msec\nrounds: 192"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectMedium::test_minio",
            "value": 330.71424509035256,
            "unit": "iter/sec",
            "range": "stddev: 0.00017373638058894606",
            "extra": "mean: 3.0237584707813108 msec\nrounds: 308"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectLarge::test_zerodep",
            "value": 86.9448778457401,
            "unit": "iter/sec",
            "range": "stddev: 0.0003638954741667612",
            "extra": "mean: 11.501540111129104 msec\nrounds: 81"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectLarge::test_boto3",
            "value": 13.10504711999693,
            "unit": "iter/sec",
            "range": "stddev: 0.5598511809545897",
            "extra": "mean: 76.3064787820644 msec\nrounds: 78"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectLarge::test_minio",
            "value": 89.68385626462532,
            "unit": "iter/sec",
            "range": "stddev: 0.00021369033046269174",
            "extra": "mean: 11.150278786511521 msec\nrounds: 89"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectSmall::test_zerodep",
            "value": 706.9747221704802,
            "unit": "iter/sec",
            "range": "stddev: 0.00007612585371278866",
            "extra": "mean: 1.4144777297410354 msec\nrounds: 407"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectSmall::test_boto3",
            "value": 437.752814771839,
            "unit": "iter/sec",
            "range": "stddev: 0.00011531447632889713",
            "extra": "mean: 2.284394220334619 msec\nrounds: 236"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectSmall::test_minio",
            "value": 762.0313289318898,
            "unit": "iter/sec",
            "range": "stddev: 0.0002465866353351279",
            "extra": "mean: 1.3122820047328787 msec\nrounds: 634"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectMedium::test_zerodep",
            "value": 594.1619256479422,
            "unit": "iter/sec",
            "range": "stddev: 0.00013468117456491124",
            "extra": "mean: 1.6830428824759942 msec\nrounds: 468"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectMedium::test_boto3",
            "value": 381.95407017345053,
            "unit": "iter/sec",
            "range": "stddev: 0.00026515976671227304",
            "extra": "mean: 2.6181158366656136 msec\nrounds: 300"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectMedium::test_minio",
            "value": 686.2561898860757,
            "unit": "iter/sec",
            "range": "stddev: 0.00017390146762633096",
            "extra": "mean: 1.4571817562272311 msec\nrounds: 562"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectLarge::test_zerodep",
            "value": 342.48625256694265,
            "unit": "iter/sec",
            "range": "stddev: 0.00032306897759379864",
            "extra": "mean: 2.9198252265747198 msec\nrounds: 331"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectLarge::test_boto3",
            "value": 298.0217620899652,
            "unit": "iter/sec",
            "range": "stddev: 0.0003735922956086516",
            "extra": "mean: 3.3554596583390626 msec\nrounds: 240"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectLarge::test_minio",
            "value": 429.41620928369593,
            "unit": "iter/sec",
            "range": "stddev: 0.0002796845385568022",
            "extra": "mean: 2.3287430198969155 msec\nrounds: 402"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestBucketExists::test_zerodep",
            "value": 903.3900080565656,
            "unit": "iter/sec",
            "range": "stddev: 0.00007756409723181736",
            "extra": "mean: 1.10694162109593 msec\nrounds: 673"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestBucketExists::test_boto3",
            "value": 630.3323248474849,
            "unit": "iter/sec",
            "range": "stddev: 0.0000688704906627864",
            "extra": "mean: 1.5864647275418724 msec\nrounds: 334"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestBucketExists::test_minio",
            "value": 1053.757880758595,
            "unit": "iter/sec",
            "range": "stddev: 0.00008651679906880164",
            "extra": "mean: 948.9845990808675 usec\nrounds: 873"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestMakeBucket::test_zerodep",
            "value": 374.3079568890383,
            "unit": "iter/sec",
            "range": "stddev: 0.00016222849639025805",
            "extra": "mean: 2.671596960725163 msec\nrounds: 331"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestMakeBucket::test_boto3",
            "value": 258.32874887354797,
            "unit": "iter/sec",
            "range": "stddev: 0.00017897129689810253",
            "extra": "mean: 3.8710364384937286 msec\nrounds: 187"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestMakeBucket::test_minio",
            "value": 387.0478752483441,
            "unit": "iter/sec",
            "range": "stddev: 0.00021296132183820716",
            "extra": "mean: 2.5836597071056477 msec\nrounds: 338"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestStatObject::test_zerodep",
            "value": 852.6536870162768,
            "unit": "iter/sec",
            "range": "stddev: 0.00007529634094340162",
            "extra": "mean: 1.1728090961517303 msec\nrounds: 520"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestStatObject::test_boto3",
            "value": 496.5676191783798,
            "unit": "iter/sec",
            "range": "stddev: 0.00016521662619960157",
            "extra": "mean: 2.0138244246666726 msec\nrounds: 219"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestStatObject::test_minio",
            "value": 936.5401618414695,
            "unit": "iter/sec",
            "range": "stddev: 0.0001449282512112719",
            "extra": "mean: 1.067759868443605 msec\nrounds: 38"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsSmall::test_zerodep",
            "value": 553.9746264541436,
            "unit": "iter/sec",
            "range": "stddev: 0.0002439920530152872",
            "extra": "mean: 1.8051368280181999 msec\nrounds: 471"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsSmall::test_boto3",
            "value": 258.5014276885632,
            "unit": "iter/sec",
            "range": "stddev: 0.0005677193275720125",
            "extra": "mean: 3.8684505882295475 msec\nrounds: 204"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsSmall::test_minio",
            "value": 413.5645984697047,
            "unit": "iter/sec",
            "range": "stddev: 0.000149408117193799",
            "extra": "mean: 2.418001936578365 msec\nrounds: 268"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsMedium::test_zerodep",
            "value": 266.29473035484824,
            "unit": "iter/sec",
            "range": "stddev: 0.0002485130743958571",
            "extra": "mean: 3.755237659669272 msec\nrounds: 238"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsMedium::test_boto3",
            "value": 75.28042148631755,
            "unit": "iter/sec",
            "range": "stddev: 0.000862716619777338",
            "extra": "mean: 13.283666327263496 msec\nrounds: 55"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsMedium::test_minio",
            "value": 103.81234033633301,
            "unit": "iter/sec",
            "range": "stddev: 0.0003473307624003194",
            "extra": "mean: 9.632766169803926 msec\nrounds: 106"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsLarge::test_zerodep",
            "value": 44.87885426242461,
            "unit": "iter/sec",
            "range": "stddev: 0.0015607291792795756",
            "extra": "mean: 22.282208769247987 msec\nrounds: 39"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsLarge::test_boto3",
            "value": 6.423185323541369,
            "unit": "iter/sec",
            "range": "stddev: 0.0030104368208901102",
            "extra": "mean: 155.68599528569393 msec\nrounds: 7"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsLarge::test_minio",
            "value": 8.966026068509917,
            "unit": "iter/sec",
            "range": "stddev: 0.003022595319341802",
            "extra": "mean: 111.53213166668745 msec\nrounds: 9"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestCopyObject::test_zerodep",
            "value": 264.25000726301255,
            "unit": "iter/sec",
            "range": "stddev: 0.0005927664707321713",
            "extra": "mean: 3.7842950710108507 msec\nrounds: 169"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestCopyObject::test_boto3",
            "value": 204.1322926007266,
            "unit": "iter/sec",
            "range": "stddev: 0.00048418514922705046",
            "extra": "mean: 4.89878395651958 msec\nrounds: 138"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestCopyObject::test_minio",
            "value": 207.9000314675345,
            "unit": "iter/sec",
            "range": "stddev: 0.00033216855417862983",
            "extra": "mean: 4.810004081967439 msec\nrounds: 183"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestRemoveObject::test_zerodep",
            "value": 277.89219530964596,
            "unit": "iter/sec",
            "range": "stddev: 0.00018551964489445214",
            "extra": "mean: 3.5985177593265387 msec\nrounds: 241"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestRemoveObject::test_boto3",
            "value": 172.10198388642792,
            "unit": "iter/sec",
            "range": "stddev: 0.0004777420688491195",
            "extra": "mean: 5.810508266191234 msec\nrounds: 139"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestRemoveObject::test_minio",
            "value": 319.37965633126373,
            "unit": "iter/sec",
            "range": "stddev: 0.0001548058244625939",
            "extra": "mean: 3.1310698104164474 msec\nrounds: 211"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_token_bucket_acquire",
            "value": 843347.4758650517,
            "unit": "iter/sec",
            "range": "stddev: 4.2591559800434746e-7",
            "extra": "mean: 1.1857508661827252 usec\nrounds: 57965"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_fixed_window_acquire",
            "value": 845539.4326670725,
            "unit": "iter/sec",
            "range": "stddev: 4.532966122083168e-7",
            "extra": "mean: 1.1826769531560635 usec\nrounds: 104406"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_sliding_window_acquire",
            "value": 641859.0451435373,
            "unit": "iter/sec",
            "range": "stddev: 4.150446558734119e-7",
            "extra": "mean: 1.5579744611628437 usec\nrounds: 44520"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_gcra_acquire",
            "value": 830150.6969773844,
            "unit": "iter/sec",
            "range": "stddev: 3.7491558796944186e-7",
            "extra": "mean: 1.2046005666694548 usec\nrounds: 30731"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_token_bucket_peek",
            "value": 693094.1642834377,
            "unit": "iter/sec",
            "range": "stddev: 4.1439639268732276e-7",
            "extra": "mean: 1.442805395763013 usec\nrounds: 58303"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_fixed_window_peek",
            "value": 817241.962016767,
            "unit": "iter/sec",
            "range": "stddev: 5.940124460721178e-7",
            "extra": "mean: 1.2236278195165453 usec\nrounds: 111782"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_composite_two_buckets_acquire",
            "value": 128877.06980387341,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012626227432961778",
            "extra": "mean: 7.759332218848639 usec\nrounds: 27205"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_composite_mixed_acquire",
            "value": 133872.82057430636,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012914716524891703",
            "extra": "mean: 7.46977613312441 usec\nrounds: 41940"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestLimitsBenchmarks::test_fixed_window_hit",
            "value": 177056.59568309627,
            "unit": "iter/sec",
            "range": "stddev: 0.0001685861254371626",
            "extra": "mean: 5.647911596526143 usec\nrounds: 19773"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestLimitsBenchmarks::test_moving_window_hit",
            "value": 251996.1170085676,
            "unit": "iter/sec",
            "range": "stddev: 0.00003357308734900778",
            "extra": "mean: 3.9683151148158404 usec\nrounds: 33172"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestLimitsBenchmarks::test_sliding_window_hit",
            "value": 185139.4274099253,
            "unit": "iter/sec",
            "range": "stddev: 0.0000042821004944714",
            "extra": "mean: 5.401334626502091 usec\nrounds: 24998"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestLimitsBenchmarks::test_fixed_window_test",
            "value": 479255.37492555176,
            "unit": "iter/sec",
            "range": "stddev: 7.662990833139984e-7",
            "extra": "mean: 2.086570234408621 usec\nrounds: 72749"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestProfilerOverhead::test_zerodep",
            "value": 4692.318769371552,
            "unit": "iter/sec",
            "range": "stddev: 0.000014085962995254356",
            "extra": "mean: 213.11425100258722 usec\nrounds: 2498"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestProfilerOverhead::test_raw_cprofile",
            "value": 5343.67363597688,
            "unit": "iter/sec",
            "range": "stddev: 0.000008028262972680153",
            "extra": "mean: 187.13717717852157 usec\nrounds: 4312"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestProfilerOverhead::test_pyinstrument",
            "value": 2956.8182497749367,
            "unit": "iter/sec",
            "range": "stddev: 0.00004855177658641726",
            "extra": "mean: 338.2013757782091 usec\nrounds: 1288"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestOutputGeneration::test_zerodep_text",
            "value": 33658.532128408035,
            "unit": "iter/sec",
            "range": "stddev: 0.000003272879139851305",
            "extra": "mean: 29.710148861660937 usec\nrounds: 7873"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestOutputGeneration::test_zerodep_html",
            "value": 41629.60274778914,
            "unit": "iter/sec",
            "range": "stddev: 0.0000029240904593326365",
            "extra": "mean: 24.021367824681146 usec\nrounds: 10853"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestOutputGeneration::test_pyinstrument_text",
            "value": 3898.7860089279275,
            "unit": "iter/sec",
            "range": "stddev: 0.00010523414734410231",
            "extra": "mean: 256.4900965864951 usec\nrounds: 673"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestOutputGeneration::test_pyinstrument_html",
            "value": 6772.5535040806935,
            "unit": "iter/sec",
            "range": "stddev: 0.00001248511981579012",
            "extra": "mean: 147.6547951075567 usec\nrounds: 2616"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingProfilerOverhead::test_zerodep_tracing",
            "value": 5038.589865996095,
            "unit": "iter/sec",
            "range": "stddev: 0.000009081392155545375",
            "extra": "mean: 198.46822753895785 usec\nrounds: 3072"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingProfilerOverhead::test_yappi",
            "value": 4516.039660078675,
            "unit": "iter/sec",
            "range": "stddev: 0.000020338575986591712",
            "extra": "mean: 221.43295348796352 usec\nrounds: 2709"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingOutputGeneration::test_zerodep_tracing_text",
            "value": 92485.04335982696,
            "unit": "iter/sec",
            "range": "stddev: 0.000002923929551486694",
            "extra": "mean: 10.81255913033797 usec\nrounds: 16531"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingOutputGeneration::test_zerodep_tracing_html_table",
            "value": 68073.28726841982,
            "unit": "iter/sec",
            "range": "stddev: 0.000002455785788807723",
            "extra": "mean: 14.69005009346617 usec\nrounds: 17647"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingOutputGeneration::test_zerodep_tracing_html_flamegraph",
            "value": 57161.542873719765,
            "unit": "iter/sec",
            "range": "stddev: 0.000011683945914064924",
            "extra": "mean: 17.49427936557244 usec\nrounds: 12267"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestMultiThreadOverhead::test_zerodep_tracing_multithread",
            "value": 886.6050953041689,
            "unit": "iter/sec",
            "range": "stddev: 0.0005271178898371545",
            "extra": "mean: 1.127897871663966 msec\nrounds: 600"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestMultiThreadOverhead::test_yappi_multithread",
            "value": 806.7227741404323,
            "unit": "iter/sec",
            "range": "stddev: 0.001783375299562063",
            "extra": "mean: 1.239583202625593 msec\nrounds: 686"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestFlatSearchPerformance::test_our_flat",
            "value": 418.35603249162165,
            "unit": "iter/sec",
            "range": "stddev: 0.00007019975006346419",
            "extra": "mean: 2.390308546632531 msec\nrounds: 386"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestFlatSearchPerformance::test_faiss_flat",
            "value": 116975.04693930892,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015604614711891198",
            "extra": "mean: 8.548831790756518 usec\nrounds: 13709"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestIVFSearchPerformance::test_our_ivf",
            "value": 216.58368285872402,
            "unit": "iter/sec",
            "range": "stddev: 0.0001666407385693564",
            "extra": "mean: 4.617152995095631 msec\nrounds: 204"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestBuildPerformance::test_ivf_build_500",
            "value": 2.8579652766625867,
            "unit": "iter/sec",
            "range": "stddev: 0.003274037859809636",
            "extra": "mean: 349.8992826000176 msec\nrounds: 5"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestHNSWSearchPerformance::test_our_ivf",
            "value": 219.03093249649277,
            "unit": "iter/sec",
            "range": "stddev: 0.00012185712977256464",
            "extra": "mean: 4.565565185711897 msec\nrounds: 210"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestHNSWSearchPerformance::test_hnswlib_hnsw",
            "value": 29739.453084268283,
            "unit": "iter/sec",
            "range": "stddev: 0.00000394880904248605",
            "extra": "mean: 33.625366181632465 usec\nrounds: 13578"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestHNSWBuildPerformance::test_our_ivf_build",
            "value": 0.08744079363270849,
            "unit": "iter/sec",
            "range": "stddev: 0.023077841065513752",
            "extra": "mean: 11.436309741199967 sec\nrounds: 5"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestHNSWBuildPerformance::test_hnswlib_build",
            "value": 13.649050641648845,
            "unit": "iter/sec",
            "range": "stddev: 0.003968058654670734",
            "extra": "mean: 73.26516885713578 msec\nrounds: 14"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestSpawnTeardown::test_ptyx",
            "value": 75.35450664425359,
            "unit": "iter/sec",
            "range": "stddev: 0.0003526597357473983",
            "extra": "mean: 13.270606424655803 msec\nrounds: 73"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestSpawnTeardown::test_ptyprocess",
            "value": 4.235487271014042,
            "unit": "iter/sec",
            "range": "stddev: 0.0022225824667482293",
            "extra": "mean: 236.10034360003738 msec\nrounds: 5"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestEchoRoundTrip::test_ptyx",
            "value": 78.86977196659174,
            "unit": "iter/sec",
            "range": "stddev: 0.0004223127681457625",
            "extra": "mean: 12.67912883561509 msec\nrounds: 73"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestEchoRoundTrip::test_ptyprocess",
            "value": 4.299312709634389,
            "unit": "iter/sec",
            "range": "stddev: 0.0005950125648849816",
            "extra": "mean: 232.59531640001114 msec\nrounds: 5"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestBulkOutput::test_ptyx",
            "value": 78.78674772725763,
            "unit": "iter/sec",
            "range": "stddev: 0.00039618590449144",
            "extra": "mean: 12.692489902766132 msec\nrounds: 72"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestBulkOutput::test_ptyprocess",
            "value": 4.284200604197967,
            "unit": "iter/sec",
            "range": "stddev: 0.002331660161299527",
            "extra": "mean: 233.41577399996822 msec\nrounds: 5"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestRsaVerify::test_pyjwt",
            "value": 11674.47180275218,
            "unit": "iter/sec",
            "range": "stddev: 0.000008707224662105019",
            "extra": "mean: 85.65698019539151 usec\nrounds: 2171"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestRsaVerify::test_zerodep",
            "value": 11790.882074925825,
            "unit": "iter/sec",
            "range": "stddev: 0.000009396137560223616",
            "extra": "mean: 84.81129686866883 usec\nrounds: 704"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestRsaPssVerify::test_pyjwt",
            "value": 10407.922765267362,
            "unit": "iter/sec",
            "range": "stddev: 0.000008859231237588034",
            "extra": "mean: 96.08065149533338 usec\nrounds: 3449"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestRsaPssVerify::test_zerodep",
            "value": 9132.183462316438,
            "unit": "iter/sec",
            "range": "stddev: 0.000008916190650026276",
            "extra": "mean: 109.50283731447765 usec\nrounds: 3811"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestEcdsaVerify::test_pyjwt",
            "value": 7680.788771611841,
            "unit": "iter/sec",
            "range": "stddev: 0.00000812583016647642",
            "extra": "mean: 130.19496170705736 usec\nrounds: 3029"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestEcdsaVerify::test_zerodep",
            "value": 7092.292470891817,
            "unit": "iter/sec",
            "range": "stddev: 0.000010333154657327825",
            "extra": "mean: 140.9981334109104 usec\nrounds: 2586"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestHmacVerify::test_pyjwt",
            "value": 15711.540053522616,
            "unit": "iter/sec",
            "range": "stddev: 0.000007660134705211896",
            "extra": "mean: 63.64748437094137 usec\nrounds: 3902"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestHmacVerify::test_zerodep",
            "value": 36363.15406809048,
            "unit": "iter/sec",
            "range": "stddev: 0.000003295269937719972",
            "extra": "mean: 27.50036474084418 usec\nrounds: 1486"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestHmacSign::test_pyjwt",
            "value": 31491.359533215324,
            "unit": "iter/sec",
            "range": "stddev: 0.000004216213487000631",
            "extra": "mean: 31.754742088707093 usec\nrounds: 8185"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestHmacSign::test_zerodep",
            "value": 62754.28046289762,
            "unit": "iter/sec",
            "range": "stddev: 0.000002755667380256428",
            "extra": "mean: 15.93516796979662 usec\nrounds: 16110"
          }
        ]
      }
    ]
  }
};
