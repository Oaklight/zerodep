window.BENCHMARK_DATA = {
  "lastUpdate": 1798045516571,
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
          "id": "1253ec23194ab6c42025dfa86e947505fd06920d",
          "message": "release: v2026.12.23",
          "timestamp": "2026-12-23T16:43:42Z",
          "url": "https://github.com/Oaklight/zerodep/commit/1253ec23194ab6c42025dfa86e947505fd06920d"
        },
        "date": 1798045514445,
        "tool": "pytest",
        "benches": [
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptSmall::test_pure_python",
            "value": 13049.913030256119,
            "unit": "iter/sec",
            "range": "stddev: 0.0000036412930347226425",
            "extra": "mean: 76.62886317184706 usec\nrounds: 8222"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptSmall::test_openssl",
            "value": 155217.7830501165,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016309110752620917",
            "extra": "mean: 6.442560770740562 usec\nrounds: 2024"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptSmall::test_pycryptodome",
            "value": 107027.36739559317,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013507671231160748",
            "extra": "mean: 9.343404629432891 usec\nrounds: 17065"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptMedium::test_pure_python",
            "value": 263.47582964450527,
            "unit": "iter/sec",
            "range": "stddev: 0.00031176726648307997",
            "extra": "mean: 3.795414559845015 msec\nrounds: 259"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptMedium::test_openssl",
            "value": 142385.78100063672,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012587157131999805",
            "extra": "mean: 7.023173191679359 usec\nrounds: 11392"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptMedium::test_pycryptodome",
            "value": 102408.45337441952,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014278714042409658",
            "extra": "mean: 9.764818889939303 usec\nrounds: 16305"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptLarge::test_pure_python",
            "value": 4.269503584434029,
            "unit": "iter/sec",
            "range": "stddev: 0.005866268501147675",
            "extra": "mean: 234.21926699999744 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptLarge::test_openssl",
            "value": 51536.83034917087,
            "unit": "iter/sec",
            "range": "stddev: 0.0000024335701490425434",
            "extra": "mean: 19.40359919740559 usec\nrounds: 7475"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptLarge::test_pycryptodome",
            "value": 46647.97014216995,
            "unit": "iter/sec",
            "range": "stddev: 0.0000025632206430164497",
            "extra": "mean: 21.437160008297898 usec\nrounds: 14593"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptSmall::test_pure_python",
            "value": 10037.334309951699,
            "unit": "iter/sec",
            "range": "stddev: 0.00000530953245312347",
            "extra": "mean: 99.6280455666931 usec\nrounds: 6891"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptSmall::test_openssl",
            "value": 155176.51488498825,
            "unit": "iter/sec",
            "range": "stddev: 0.000001161343603931873",
            "extra": "mean: 6.444274127055677 usec\nrounds: 10911"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptSmall::test_pycryptodome",
            "value": 102527.22905611321,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015498666998239894",
            "extra": "mean: 9.753506548515999 usec\nrounds: 9926"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptMedium::test_pure_python",
            "value": 194.48576389381108,
            "unit": "iter/sec",
            "range": "stddev: 0.000053008386814084735",
            "extra": "mean: 5.141764517766958 msec\nrounds: 197"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptMedium::test_openssl",
            "value": 139781.24718867103,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012703795454737254",
            "extra": "mean: 7.15403546693385 usec\nrounds: 10827"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptMedium::test_pycryptodome",
            "value": 96171.50938076737,
            "unit": "iter/sec",
            "range": "stddev: 0.0000019025800398648002",
            "extra": "mean: 10.398089896257597 usec\nrounds: 16875"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptLarge::test_pure_python",
            "value": 3.0827733251059533,
            "unit": "iter/sec",
            "range": "stddev: 0.007412770046407182",
            "extra": "mean: 324.38324020000096 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptLarge::test_openssl",
            "value": 55539.18970017427,
            "unit": "iter/sec",
            "range": "stddev: 0.0000022716174724493686",
            "extra": "mean: 18.005304099653838 usec\nrounds: 9464"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptLarge::test_pycryptodome",
            "value": 45962.41056831225,
            "unit": "iter/sec",
            "range": "stddev: 0.000002976350483887846",
            "extra": "mean: 21.756909344729355 usec\nrounds: 15046"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptSmall::test_pure_python",
            "value": 12764.14535652704,
            "unit": "iter/sec",
            "range": "stddev: 0.000004695997879399625",
            "extra": "mean: 78.34445409920396 usec\nrounds: 6111"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptSmall::test_openssl",
            "value": 153363.5524150947,
            "unit": "iter/sec",
            "range": "stddev: 0.000001091021123764338",
            "extra": "mean: 6.520454073034211 usec\nrounds: 17898"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptSmall::test_pycryptodome",
            "value": 92929.53387583775,
            "unit": "iter/sec",
            "range": "stddev: 0.000001829450662508767",
            "extra": "mean: 10.76084166456802 usec\nrounds: 15764"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptMedium::test_pure_python",
            "value": 258.0153735475314,
            "unit": "iter/sec",
            "range": "stddev: 0.000278017989231404",
            "extra": "mean: 3.875738047119819 msec\nrounds: 191"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptMedium::test_openssl",
            "value": 126192.29284389882,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011809541246009384",
            "extra": "mean: 7.924414221057149 usec\nrounds: 9268"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptMedium::test_pycryptodome",
            "value": 76276.68805397746,
            "unit": "iter/sec",
            "range": "stddev: 0.000002417495194653329",
            "extra": "mean: 13.110165445205835 usec\nrounds: 16374"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptLarge::test_pure_python",
            "value": 3.9677592075749137,
            "unit": "iter/sec",
            "range": "stddev: 0.00040488239439388893",
            "extra": "mean: 252.03142319999756 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptLarge::test_openssl",
            "value": 14499.81672763523,
            "unit": "iter/sec",
            "range": "stddev: 0.000006184507496620311",
            "extra": "mean: 68.96638894022006 usec\nrounds: 6492"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptLarge::test_pycryptodome",
            "value": 7495.062960585209,
            "unit": "iter/sec",
            "range": "stddev: 0.000005778169969638294",
            "extra": "mean: 133.4211607372436 usec\nrounds: 5425"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptSmall::test_pure_python",
            "value": 9865.462230281879,
            "unit": "iter/sec",
            "range": "stddev: 0.000009579192453000269",
            "extra": "mean: 101.36372494848908 usec\nrounds: 7275"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptSmall::test_openssl",
            "value": 149184.61256725178,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011132847104816782",
            "extra": "mean: 6.703104179388503 usec\nrounds: 11461"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptSmall::test_pycryptodome",
            "value": 87767.48267174003,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016111998420031194",
            "extra": "mean: 11.393741389850604 usec\nrounds: 8159"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptMedium::test_pure_python",
            "value": 188.7923510141322,
            "unit": "iter/sec",
            "range": "stddev: 0.00034072880520310574",
            "extra": "mean: 5.296824763441525 msec\nrounds: 186"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptMedium::test_openssl",
            "value": 136266.56505842102,
            "unit": "iter/sec",
            "range": "stddev: 0.000001123146400973032",
            "extra": "mean: 7.338557331149236 usec\nrounds: 11076"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptMedium::test_pycryptodome",
            "value": 73542.69226455655,
            "unit": "iter/sec",
            "range": "stddev: 0.0000020947853196853005",
            "extra": "mean: 13.597544082322697 usec\nrounds: 15834"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptLarge::test_pure_python",
            "value": 3.0259919490893914,
            "unit": "iter/sec",
            "range": "stddev: 0.0012448371123482667",
            "extra": "mean: 330.47014560000036 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptLarge::test_openssl",
            "value": 54818.58701496388,
            "unit": "iter/sec",
            "range": "stddev: 0.0000022851348007021297",
            "extra": "mean: 18.241987881355445 usec\nrounds: 9077"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptLarge::test_pycryptodome",
            "value": 7445.049260717335,
            "unit": "iter/sec",
            "range": "stddev: 0.000007986543577134282",
            "extra": "mean: 134.31744572549 usec\nrounds: 5030"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptSmall::test_pure_python",
            "value": 12721.088207869678,
            "unit": "iter/sec",
            "range": "stddev: 0.000004227721991450389",
            "extra": "mean: 78.60962707430703 usec\nrounds: 8436"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptSmall::test_openssl",
            "value": 139138.61209158463,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011415529781981434",
            "extra": "mean: 7.187077583767862 usec\nrounds: 10015"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptSmall::test_pycryptodome",
            "value": 79832.66019347611,
            "unit": "iter/sec",
            "range": "stddev: 0.000001920267289437104",
            "extra": "mean: 12.526201652011586 usec\nrounds: 14406"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptMedium::test_pure_python",
            "value": 258.8378739873158,
            "unit": "iter/sec",
            "range": "stddev: 0.00021532520892612755",
            "extra": "mean: 3.8634222441844215 msec\nrounds: 258"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptMedium::test_openssl",
            "value": 127968.99616913057,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014740976639865743",
            "extra": "mean: 7.8143927821262835 usec\nrounds: 18122"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptMedium::test_pycryptodome",
            "value": 71357.11303042827,
            "unit": "iter/sec",
            "range": "stddev: 0.0000022457036636920634",
            "extra": "mean: 14.014019871762155 usec\nrounds: 12480"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptLarge::test_pure_python",
            "value": 4.100649756073331,
            "unit": "iter/sec",
            "range": "stddev: 0.0028750422726014674",
            "extra": "mean: 243.86379219998844 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptLarge::test_openssl",
            "value": 50733.52221502435,
            "unit": "iter/sec",
            "range": "stddev: 0.000002742236194653177",
            "extra": "mean: 19.71083331769655 usec\nrounds: 10571"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptLarge::test_pycryptodome",
            "value": 10999.66374190358,
            "unit": "iter/sec",
            "range": "stddev: 0.00000769297106581773",
            "extra": "mean: 90.9118699865767 usec\nrounds: 6907"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptSmall::test_pure_python",
            "value": 3831.952276143883,
            "unit": "iter/sec",
            "range": "stddev: 0.00003738347252545522",
            "extra": "mean: 260.9635840784286 usec\nrounds: 3354"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptSmall::test_openssl",
            "value": 110597.72054299073,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011934245678379406",
            "extra": "mean: 9.04177767037511 usec\nrounds: 6216"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptSmall::test_pycryptodome",
            "value": 17537.65971053709,
            "unit": "iter/sec",
            "range": "stddev: 0.000007271093728100235",
            "extra": "mean: 57.02015072165949 usec\nrounds: 6721"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptMedium::test_pure_python",
            "value": 176.8237540099966,
            "unit": "iter/sec",
            "range": "stddev: 0.00008871115318712862",
            "extra": "mean: 5.655348771429576 msec\nrounds: 175"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptMedium::test_openssl",
            "value": 103185.43235071069,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015471283775905386",
            "extra": "mean: 9.691290497297727 usec\nrounds: 9229"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptMedium::test_pycryptodome",
            "value": 16992.45854723491,
            "unit": "iter/sec",
            "range": "stddev: 0.000005739911101110956",
            "extra": "mean: 58.849635985295635 usec\nrounds: 6725"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptLarge::test_pure_python",
            "value": 2.899308376944972,
            "unit": "iter/sec",
            "range": "stddev: 0.0016383520731644648",
            "extra": "mean: 344.9098440000057 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptLarge::test_openssl",
            "value": 34153.17987867113,
            "unit": "iter/sec",
            "range": "stddev: 0.0000039031992211006264",
            "extra": "mean: 29.27985047226909 usec\nrounds: 5932"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptLarge::test_pycryptodome",
            "value": 6623.904442259359,
            "unit": "iter/sec",
            "range": "stddev: 0.00000805673986090556",
            "extra": "mean: 150.96836144256156 usec\nrounds: 4103"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptSmall::test_pure_python",
            "value": 3939.4572356487374,
            "unit": "iter/sec",
            "range": "stddev: 0.000013292642986440737",
            "extra": "mean: 253.84207523586002 usec\nrounds: 3283"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptSmall::test_openssl",
            "value": 112005.80849124532,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012733305324026227",
            "extra": "mean: 8.928108403218772 usec\nrounds: 15839"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptSmall::test_pycryptodome",
            "value": 13302.089419899097,
            "unit": "iter/sec",
            "range": "stddev: 0.0000068730055353728295",
            "extra": "mean: 75.17615980720008 usec\nrounds: 2284"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptMedium::test_pure_python",
            "value": 174.35371032602913,
            "unit": "iter/sec",
            "range": "stddev: 0.00007537266920565836",
            "extra": "mean: 5.735467275861641 msec\nrounds: 174"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptMedium::test_openssl",
            "value": 101151.16429632464,
            "unit": "iter/sec",
            "range": "stddev: 0.000002392952831244195",
            "extra": "mean: 9.886193668225875 usec\nrounds: 16425"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptMedium::test_pycryptodome",
            "value": 13345.770336205322,
            "unit": "iter/sec",
            "range": "stddev: 0.000006729595714476875",
            "extra": "mean: 74.93010705325352 usec\nrounds: 5586"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptLarge::test_pure_python",
            "value": 2.8479164248714373,
            "unit": "iter/sec",
            "range": "stddev: 0.003585610791950783",
            "extra": "mean: 351.13389960000063 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptLarge::test_openssl",
            "value": 33968.24007240914,
            "unit": "iter/sec",
            "range": "stddev: 0.000003166010374501376",
            "extra": "mean: 29.4392643795595 usec\nrounds: 7841"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptLarge::test_pycryptodome",
            "value": 6027.865959762406,
            "unit": "iter/sec",
            "range": "stddev: 0.000010019383763531966",
            "extra": "mean: 165.8961905714665 usec\nrounds: 3479"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestSingleInsertSelect::test_zerodep",
            "value": 592.901396459337,
            "unit": "iter/sec",
            "range": "stddev: 0.000582289401479666",
            "extra": "mean: 1.6866210907441894 msec\nrounds: 551"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestSingleInsertSelect::test_aiosqlite",
            "value": 565.9024750070392,
            "unit": "iter/sec",
            "range": "stddev: 0.0004919977087502603",
            "extra": "mean: 1.7670889316883813 msec\nrounds: 527"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestBulkInsert::test_zerodep",
            "value": 417.96573963487896,
            "unit": "iter/sec",
            "range": "stddev: 0.0008921292108663094",
            "extra": "mean: 2.392540596445936 msec\nrounds: 394"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestBulkInsert::test_aiosqlite",
            "value": 406.354552889623,
            "unit": "iter/sec",
            "range": "stddev: 0.0006516573243860643",
            "extra": "mean: 2.4609051206364296 msec\nrounds: 315"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestBulkSelect::test_zerodep",
            "value": 958.4740468457858,
            "unit": "iter/sec",
            "range": "stddev: 0.00023763785698969027",
            "extra": "mean: 1.043325067893983 msec\nrounds: 869"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestBulkSelect::test_aiosqlite",
            "value": 895.801026050926,
            "unit": "iter/sec",
            "range": "stddev: 0.0001902646921361063",
            "extra": "mean: 1.11631932864425 msec\nrounds: 782"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestCursorIteration::test_zerodep",
            "value": 21.000070271962084,
            "unit": "iter/sec",
            "range": "stddev: 0.004534134131070268",
            "extra": "mean: 47.61888827272804 msec\nrounds: 22"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestCursorIteration::test_aiosqlite",
            "value": 433.0712768384195,
            "unit": "iter/sec",
            "range": "stddev: 0.0003345863761011719",
            "extra": "mean: 2.3090887192989795 msec\nrounds: 399"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestExecuteInsert::test_zerodep",
            "value": 140.47222960359204,
            "unit": "iter/sec",
            "range": "stddev: 0.0013791074109923873",
            "extra": "mean: 7.11884479104494 msec\nrounds: 134"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestExecuteInsert::test_aiosqlite",
            "value": 138.11398502988024,
            "unit": "iter/sec",
            "range": "stddev: 0.0005623712806823124",
            "extra": "mean: 7.240396400000009 msec\nrounds: 125"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeRowInsert::test_zerodep",
            "value": 78.19480984190378,
            "unit": "iter/sec",
            "range": "stddev: 0.0018651134905335097",
            "extra": "mean: 12.788572566668108 msec\nrounds: 150"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeRowInsert::test_aiosqlite",
            "value": 78.39774465036106,
            "unit": "iter/sec",
            "range": "stddev: 0.0011638813102158058",
            "extra": "mean: 12.755468980132127 msec\nrounds: 151"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeRowSelect::test_zerodep",
            "value": 547.8568408247559,
            "unit": "iter/sec",
            "range": "stddev: 0.00040002792053483056",
            "extra": "mean: 1.825294356997674 msec\nrounds: 493"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeRowSelect::test_aiosqlite",
            "value": 539.9057000224844,
            "unit": "iter/sec",
            "range": "stddev: 0.00036314516226061417",
            "extra": "mean: 1.8521752964607612 msec\nrounds: 452"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeResultFetchall::test_zerodep",
            "value": 177.83777286924072,
            "unit": "iter/sec",
            "range": "stddev: 0.0005648309850189669",
            "extra": "mean: 5.623102358210889 msec\nrounds: 134"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeResultFetchall::test_aiosqlite",
            "value": 172.89082025418682,
            "unit": "iter/sec",
            "range": "stddev: 0.0003387466158565023",
            "extra": "mean: 5.783997082839819 msec\nrounds: 169"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeResultIteration::test_zerodep",
            "value": 2.1348993771005738,
            "unit": "iter/sec",
            "range": "stddev: 0.02554274628981404",
            "extra": "mean: 468.4061510000106 msec\nrounds: 5"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeResultIteration::test_aiosqlite",
            "value": 63.0875654433275,
            "unit": "iter/sec",
            "range": "stddev: 0.0009150615599498419",
            "extra": "mean: 15.850984151517384 msec\nrounds: 66"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestConcurrentTasks::test_zerodep",
            "value": 7.283520364000238,
            "unit": "iter/sec",
            "range": "stddev: 0.000746086682757506",
            "extra": "mean: 137.29624549999642 msec\nrounds: 8"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestConcurrentTasks::test_aiosqlite",
            "value": 7.269243725574639,
            "unit": "iter/sec",
            "range": "stddev: 0.0011983213068774735",
            "extra": "mean: 137.56589237499384 msec\nrounds: 8"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestMixedReadWrite::test_zerodep",
            "value": 32.61918706413079,
            "unit": "iter/sec",
            "range": "stddev: 0.0026256496774274413",
            "extra": "mean: 30.656803249999914 msec\nrounds: 36"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestMixedReadWrite::test_aiosqlite",
            "value": 30.09297483763849,
            "unit": "iter/sec",
            "range": "stddev: 0.0026308245566861667",
            "extra": "mean: 33.23034712903358 msec\nrounds: 31"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeShort::test_zerodep",
            "value": 428.50015849234427,
            "unit": "iter/sec",
            "range": "stddev: 0.0000374860423770648",
            "extra": "mean: 2.3337214238576913 msec\nrounds: 394"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeShort::test_qrcode",
            "value": 580.0364898988577,
            "unit": "iter/sec",
            "range": "stddev: 0.000117132212052725",
            "extra": "mean: 1.7240294661019901 msec\nrounds: 472"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeURL::test_zerodep",
            "value": 191.1884156162481,
            "unit": "iter/sec",
            "range": "stddev: 0.00007381786893538398",
            "extra": "mean: 5.230442423913341 msec\nrounds: 184"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeURL::test_qrcode",
            "value": 202.62746265802352,
            "unit": "iter/sec",
            "range": "stddev: 0.0005820610679393346",
            "extra": "mean: 4.93516518877656 msec\nrounds: 196"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeLong::test_zerodep",
            "value": 91.19640472158184,
            "unit": "iter/sec",
            "range": "stddev: 0.00013497702216922456",
            "extra": "mean: 10.965344555555134 msec\nrounds: 90"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeLong::test_qrcode",
            "value": 87.75132458120414,
            "unit": "iter/sec",
            "range": "stddev: 0.0008086740274426645",
            "extra": "mean: 11.395839376471299 msec\nrounds: 85"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeNumeric::test_zerodep",
            "value": 232.35384606731157,
            "unit": "iter/sec",
            "range": "stddev: 0.0002764167608116145",
            "extra": "mean: 4.3037807074228756 msec\nrounds: 229"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeNumeric::test_qrcode",
            "value": 225.6748245992324,
            "unit": "iter/sec",
            "range": "stddev: 0.0005632230105037836",
            "extra": "mean: 4.431154435484166 msec\nrounds: 248"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeBinary::test_zerodep",
            "value": 28.875573696651156,
            "unit": "iter/sec",
            "range": "stddev: 0.001031729281833004",
            "extra": "mean: 34.631346566664924 msec\nrounds: 30"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeBinary::test_qrcode",
            "value": 23.443667054425617,
            "unit": "iter/sec",
            "range": "stddev: 0.0009399678509514929",
            "extra": "mean: 42.65544283999816 msec\nrounds: 25"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeHighEcc::test_zerodep",
            "value": 155.92711437973452,
            "unit": "iter/sec",
            "range": "stddev: 0.0003109691377811315",
            "extra": "mean: 6.413252781454458 msec\nrounds: 151"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeHighEcc::test_qrcode",
            "value": 170.2717285254538,
            "unit": "iter/sec",
            "range": "stddev: 0.00004516592739223917",
            "extra": "mean: 5.872965574848855 msec\nrounds: 167"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeLargeData::test_zerodep",
            "value": 28.47029465169504,
            "unit": "iter/sec",
            "range": "stddev: 0.0002817479981608814",
            "extra": "mean: 35.12432913793054 msec\nrounds: 29"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeLargeData::test_qrcode",
            "value": 21.202033683951427,
            "unit": "iter/sec",
            "range": "stddev: 0.0002438754364804509",
            "extra": "mean: 47.16528682609044 msec\nrounds: 23"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncGet::test_zerodep",
            "value": 1494.9400233175872,
            "unit": "iter/sec",
            "range": "stddev: 0.0002497483141386184",
            "extra": "mean: 668.9231570513371 usec\nrounds: 624"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncGet::test_httpx",
            "value": 152.72748579723802,
            "unit": "iter/sec",
            "range": "stddev: 0.0014250255127133576",
            "extra": "mean: 6.547609913042152 msec\nrounds: 23"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncPostJSON::test_zerodep",
            "value": 1254.8879646187236,
            "unit": "iter/sec",
            "range": "stddev: 0.00021692932705016254",
            "extra": "mean: 796.8838878009584 usec\nrounds: 1123"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncPostJSON::test_httpx",
            "value": 147.97478005764026,
            "unit": "iter/sec",
            "range": "stddev: 0.00218945831830642",
            "extra": "mean: 6.757908338234883 msec\nrounds: 68"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncClientGet::test_zerodep",
            "value": 1475.5228445792568,
            "unit": "iter/sec",
            "range": "stddev: 0.0001615154873596711",
            "extra": "mean: 677.7258675958681 usec\nrounds: 1148"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncClientGet::test_httpx",
            "value": 961.6864955022796,
            "unit": "iter/sec",
            "range": "stddev: 0.0002486605008593574",
            "extra": "mean: 1.0398399111112706 msec\nrounds: 720"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncGet::test_zerodep",
            "value": 861.1232619245183,
            "unit": "iter/sec",
            "range": "stddev: 0.00006877827402384615",
            "extra": "mean: 1.161273936283067 msec\nrounds: 565"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncGet::test_httpx",
            "value": 56.4255387031556,
            "unit": "iter/sec",
            "range": "stddev: 0.0014927832192062527",
            "extra": "mean: 17.722471472728266 msec\nrounds: 55"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncPostJSON::test_zerodep",
            "value": 763.2911878573933,
            "unit": "iter/sec",
            "range": "stddev: 0.00027365185369831487",
            "extra": "mean: 1.3101160027892675 msec\nrounds: 717"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncPostJSON::test_httpx",
            "value": 53.649626684010435,
            "unit": "iter/sec",
            "range": "stddev: 0.0025071825519776157",
            "extra": "mean: 18.63945868421181 msec\nrounds: 57"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncStreaming::test_zerodep",
            "value": 1439.0022662847236,
            "unit": "iter/sec",
            "range": "stddev: 0.00016678397042570734",
            "extra": "mean: 694.9259382209605 usec\nrounds: 1214"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncStreaming::test_httpx",
            "value": 152.57862393872801,
            "unit": "iter/sec",
            "range": "stddev: 0.002135663484837624",
            "extra": "mean: 6.553998025316944 msec\nrounds: 158"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncStreaming::test_zerodep",
            "value": 812.7729419280389,
            "unit": "iter/sec",
            "range": "stddev: 0.0002840879853151121",
            "extra": "mean: 1.2303559191178608 msec\nrounds: 680"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncStreaming::test_httpx",
            "value": 56.63077234378317,
            "unit": "iter/sec",
            "range": "stddev: 0.0018981385551239064",
            "extra": "mean: 17.658244071428037 msec\nrounds: 56"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncFileUpload::test_zerodep",
            "value": 963.5011978708652,
            "unit": "iter/sec",
            "range": "stddev: 0.00021595954616309657",
            "extra": "mean: 1.0378814289071872 msec\nrounds: 851"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncFileUpload::test_httpx",
            "value": 138.4628897481847,
            "unit": "iter/sec",
            "range": "stddev: 0.0020350421348082565",
            "extra": "mean: 7.222151739131318 msec\nrounds: 138"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncFileUpload::test_zerodep",
            "value": 631.9339739059313,
            "unit": "iter/sec",
            "range": "stddev: 0.0002484556654797586",
            "extra": "mean: 1.5824438015558542 msec\nrounds: 514"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncFileUpload::test_httpx",
            "value": 53.39070811432868,
            "unit": "iter/sec",
            "range": "stddev: 0.0019156709636803072",
            "extra": "mean: 18.729850854546466 msec\nrounds: 55"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncGzipDecompression::test_zerodep",
            "value": 1385.752870921573,
            "unit": "iter/sec",
            "range": "stddev: 0.00004923321199370939",
            "extra": "mean: 721.629390769341 usec\nrounds: 975"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncGzipDecompression::test_httpx",
            "value": 147.4333341526975,
            "unit": "iter/sec",
            "range": "stddev: 0.0021151969600098964",
            "extra": "mean: 6.782726618420598 msec\nrounds: 152"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncClientGet::test_zerodep",
            "value": 816.425009703579,
            "unit": "iter/sec",
            "range": "stddev: 0.0003089271720178335",
            "extra": "mean: 1.224852237639158 msec\nrounds: 627"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncClientGet::test_httpx",
            "value": 56.51975646985595,
            "unit": "iter/sec",
            "range": "stddev: 0.001755570742387197",
            "extra": "mean: 17.69292832203438 msec\nrounds: 59"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5Get::test_zerodep",
            "value": 762.0495980264834,
            "unit": "iter/sec",
            "range": "stddev: 0.0003384853999434386",
            "extra": "mean: 1.3122505445705215 msec\nrounds: 617"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5Get::test_httpx",
            "value": 77.97331587943795,
            "unit": "iter/sec",
            "range": "stddev: 0.0019844441640213786",
            "extra": "mean: 12.824900271603124 msec\nrounds: 81"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5PostJSON::test_zerodep",
            "value": 23.77217562268688,
            "unit": "iter/sec",
            "range": "stddev: 0.0002745155546008365",
            "extra": "mean: 42.06598570833601 msec\nrounds: 24"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5PostJSON::test_httpx",
            "value": 78.69212020185964,
            "unit": "iter/sec",
            "range": "stddev: 0.0021511697506588806",
            "extra": "mean: 12.707752662335409 msec\nrounds: 77"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncSocks5Get::test_zerodep",
            "value": 508.35670760926223,
            "unit": "iter/sec",
            "range": "stddev: 0.00041809249371434903",
            "extra": "mean: 1.9671226621615252 msec\nrounds: 444"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncSocks5Get::test_httpx",
            "value": 41.93122443294558,
            "unit": "iter/sec",
            "range": "stddev: 0.0020361794551020333",
            "extra": "mean: 23.84857617499705 msec\nrounds: 40"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5Streaming::test_zerodep",
            "value": 770.6233364701108,
            "unit": "iter/sec",
            "range": "stddev: 0.0003190936644367354",
            "extra": "mean: 1.2976508141844805 msec\nrounds: 705"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5Streaming::test_httpx",
            "value": 81.0810345604765,
            "unit": "iter/sec",
            "range": "stddev: 0.0019927894673534364",
            "extra": "mean: 12.333340409638247 msec\nrounds: 83"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncGet::test_zerodep[N=10]",
            "value": 100.63372743879145,
            "unit": "iter/sec",
            "range": "stddev: 0.0013544045834899395",
            "extra": "mean: 9.937026337499333 msec\nrounds: 80"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncGet::test_zerodep[N=50]",
            "value": 7.817862179788231,
            "unit": "iter/sec",
            "range": "stddev: 0.2876154504353087",
            "extra": "mean: 127.91220630434391 msec\nrounds: 23"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncGet::test_httpx[N=10]",
            "value": 11.184772247385949,
            "unit": "iter/sec",
            "range": "stddev: 0.00524563768964384",
            "extra": "mean: 89.40727427272516 msec\nrounds: 11"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncGet::test_httpx[N=50]",
            "value": 2.7410973631116757,
            "unit": "iter/sec",
            "range": "stddev: 0.0024901356080230495",
            "extra": "mean: 364.8173952000036 msec\nrounds: 5"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConnectionPoolReuse::test_zerodep",
            "value": 14.869458171774152,
            "unit": "iter/sec",
            "range": "stddev: 0.0030970826367459187",
            "extra": "mean: 67.25194613333277 msec\nrounds: 15"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConnectionPoolReuse::test_httpx",
            "value": 9.538330805805757,
            "unit": "iter/sec",
            "range": "stddev: 0.0035487237699987568",
            "extra": "mean: 104.84014660000298 msec\nrounds: 10"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncPost::test_zerodep",
            "value": 98.94467304780207,
            "unit": "iter/sec",
            "range": "stddev: 0.0009917739740863715",
            "extra": "mean: 10.106658288889195 msec\nrounds: 90"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncPost::test_httpx",
            "value": 10.68148717444748,
            "unit": "iter/sec",
            "range": "stddev: 0.007392702726550494",
            "extra": "mean: 93.619922363641 msec\nrounds: 11"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseSmall::test_zerodep",
            "value": 35623.10460012829,
            "unit": "iter/sec",
            "range": "stddev: 0.0000036847425319504335",
            "extra": "mean: 28.07166896948108 usec\nrounds: 15633"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseSmall::test_python_dotenv",
            "value": 777.6229844877387,
            "unit": "iter/sec",
            "range": "stddev: 0.00003588131778198173",
            "extra": "mean: 1.2859702194357756 msec\nrounds: 638"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseMedium::test_zerodep",
            "value": 5230.5977227640815,
            "unit": "iter/sec",
            "range": "stddev: 0.00001002773547193327",
            "extra": "mean: 191.18273914430478 usec\nrounds: 3132"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseMedium::test_python_dotenv",
            "value": 147.9965580788769,
            "unit": "iter/sec",
            "range": "stddev: 0.00025307193280888266",
            "extra": "mean: 6.756913897058577 msec\nrounds: 136"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseLarge::test_zerodep",
            "value": 735.7673178357898,
            "unit": "iter/sec",
            "range": "stddev: 0.000036571360929089444",
            "extra": "mean: 1.359125331825601 msec\nrounds: 663"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseLarge::test_python_dotenv",
            "value": 14.654399350432609,
            "unit": "iter/sec",
            "range": "stddev: 0.0004198975762322782",
            "extra": "mean: 68.23889373333334 msec\nrounds: 15"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadSmall::test_zerodep",
            "value": 26149.429162234672,
            "unit": "iter/sec",
            "range": "stddev: 0.000003330100879489546",
            "extra": "mean: 38.241752575012704 usec\nrounds: 12719"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadSmall::test_pyyaml",
            "value": 3396.0489599623056,
            "unit": "iter/sec",
            "range": "stddev: 0.000022814071992716566",
            "extra": "mean: 294.45983017014555 usec\nrounds: 2055"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadMedium::test_zerodep",
            "value": 3797.21164682455,
            "unit": "iter/sec",
            "range": "stddev: 0.000010561608198376732",
            "extra": "mean: 263.351135783084 usec\nrounds: 2504"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadMedium::test_pyyaml",
            "value": 528.8840094228765,
            "unit": "iter/sec",
            "range": "stddev: 0.000045337346840087267",
            "extra": "mean: 1.8907737465748113 msec\nrounds: 438"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadLarge::test_zerodep",
            "value": 177.72252677480358,
            "unit": "iter/sec",
            "range": "stddev: 0.00012116471500652889",
            "extra": "mean: 5.626748719745155 msec\nrounds: 157"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadLarge::test_pyyaml",
            "value": 20.16372322567194,
            "unit": "iter/sec",
            "range": "stddev: 0.03323318362385943",
            "extra": "mean: 49.594015391305575 msec\nrounds: 23"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpSmall::test_zerodep",
            "value": 52259.83782516172,
            "unit": "iter/sec",
            "range": "stddev: 0.000001888375622471529",
            "extra": "mean: 19.13515314275481 usec\nrounds: 15528"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpSmall::test_pyyaml",
            "value": 5737.745650493757,
            "unit": "iter/sec",
            "range": "stddev: 0.000009630554970252436",
            "extra": "mean: 174.28447702521387 usec\nrounds: 2568"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpMedium::test_zerodep",
            "value": 7994.196116565587,
            "unit": "iter/sec",
            "range": "stddev: 0.00001465269898924981",
            "extra": "mean: 125.09075151756639 usec\nrounds: 4942"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpMedium::test_pyyaml",
            "value": 1002.9997128709044,
            "unit": "iter/sec",
            "range": "stddev: 0.00007171932840520578",
            "extra": "mean: 997.009258494882 usec\nrounds: 824"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpLarge::test_zerodep",
            "value": 378.46907609749485,
            "unit": "iter/sec",
            "range": "stddev: 0.00021797010953560913",
            "extra": "mean: 2.6422237988669823 msec\nrounds: 353"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpLarge::test_pyyaml",
            "value": 48.07023551083459,
            "unit": "iter/sec",
            "range": "stddev: 0.00040953686482024656",
            "extra": "mean: 20.802893711111714 msec\nrounds: 45"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadGithubActions::test_zerodep",
            "value": 1093.6477298789475,
            "unit": "iter/sec",
            "range": "stddev: 0.000038765415310006125",
            "extra": "mean: 914.3712117526974 usec\nrounds: 987"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadGithubActions::test_pyyaml",
            "value": 151.96974239748621,
            "unit": "iter/sec",
            "range": "stddev: 0.0001773714301512348",
            "extra": "mean: 6.58025725531888 msec\nrounds: 141"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadDockerCompose::test_zerodep",
            "value": 906.2148874235398,
            "unit": "iter/sec",
            "range": "stddev: 0.00009462752583731382",
            "extra": "mean: 1.103491030524891 msec\nrounds: 819"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadDockerCompose::test_pyyaml",
            "value": 128.92503521221124,
            "unit": "iter/sec",
            "range": "stddev: 0.0007747381316481476",
            "extra": "mean: 7.756445428570139 msec\nrounds: 126"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadK8sDeployment::test_zerodep",
            "value": 449.6937554102534,
            "unit": "iter/sec",
            "range": "stddev: 0.00005118817697972038",
            "extra": "mean: 2.223735571083714 msec\nrounds: 415"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadK8sDeployment::test_pyyaml",
            "value": 61.59834239271425,
            "unit": "iter/sec",
            "range": "stddev: 0.0007404317040045726",
            "extra": "mean: 16.234203083332943 msec\nrounds: 60"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpGithubActions::test_zerodep",
            "value": 1956.6333939565184,
            "unit": "iter/sec",
            "range": "stddev: 0.00002754324329576528",
            "extra": "mean: 511.08194467533593 usec\nrounds: 1681"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpGithubActions::test_pyyaml",
            "value": 287.4009529229219,
            "unit": "iter/sec",
            "range": "stddev: 0.00007670097547496317",
            "extra": "mean: 3.4794595836576443 msec\nrounds: 257"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpDockerCompose::test_zerodep",
            "value": 1815.597204002877,
            "unit": "iter/sec",
            "range": "stddev: 0.000017331480480481862",
            "extra": "mean: 550.7829587946509 usec\nrounds: 1626"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpDockerCompose::test_pyyaml",
            "value": 261.1997287136343,
            "unit": "iter/sec",
            "range": "stddev: 0.0000758184155449396",
            "extra": "mean: 3.8284878966943636 msec\nrounds: 242"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpK8sDeployment::test_zerodep",
            "value": 1136.2117440927398,
            "unit": "iter/sec",
            "range": "stddev: 0.00002090591976907209",
            "extra": "mean: 880.1176410991033 usec\nrounds: 1056"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpK8sDeployment::test_pyyaml",
            "value": 166.25055693657723,
            "unit": "iter/sec",
            "range": "stddev: 0.00007778121029653109",
            "extra": "mean: 6.015017443709912 msec\nrounds: 151"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[100B]",
            "value": 27746.40965011033,
            "unit": "iter/sec",
            "range": "stddev: 0.000002896081589213837",
            "extra": "mean: 36.04069905296823 usec\nrounds: 15737"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[500B]",
            "value": 5904.280724384011,
            "unit": "iter/sec",
            "range": "stddev: 0.000009959416859150205",
            "extra": "mean: 169.3686405983566 usec\nrounds: 5281"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[1KB]",
            "value": 2968.356780011725,
            "unit": "iter/sec",
            "range": "stddev: 0.00003361490260456367",
            "extra": "mean: 336.8867269372013 usec\nrounds: 2710"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[5KB]",
            "value": 586.098447489946,
            "unit": "iter/sec",
            "range": "stddev: 0.0001225991786891263",
            "extra": "mean: 1.7061980018589864 msec\nrounds: 538"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[10KB]",
            "value": 289.28510016724846,
            "unit": "iter/sec",
            "range": "stddev: 0.0002570112186102438",
            "extra": "mean: 3.45679746181831 msec\nrounds: 275"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[50KB]",
            "value": 56.74461401429534,
            "unit": "iter/sec",
            "range": "stddev: 0.00036152150130543814",
            "extra": "mean: 17.62281790740661 msec\nrounds: 54"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[100KB]",
            "value": 24.009953655568285,
            "unit": "iter/sec",
            "range": "stddev: 0.028500084361487557",
            "extra": "mean: 41.64939317856969 msec\nrounds: 28"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[500KB]",
            "value": 4.74511569898563,
            "unit": "iter/sec",
            "range": "stddev: 0.0610756766532449",
            "extra": "mean: 210.7430173333332 msec\nrounds: 6"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[100B]",
            "value": 4039.4795133673647,
            "unit": "iter/sec",
            "range": "stddev: 0.000009938979212641716",
            "extra": "mean: 247.5566460210579 usec\nrounds: 2212"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[500B]",
            "value": 923.7585520655098,
            "unit": "iter/sec",
            "range": "stddev: 0.000029515762616527343",
            "extra": "mean: 1.0825339562638046 msec\nrounds: 846"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[1KB]",
            "value": 468.16845585223757,
            "unit": "iter/sec",
            "range": "stddev: 0.00004888801023058204",
            "extra": "mean: 2.135983292978667 msec\nrounds: 413"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[5KB]",
            "value": 92.45921959763685,
            "unit": "iter/sec",
            "range": "stddev: 0.0002808621260777161",
            "extra": "mean: 10.815579066660852 msec\nrounds: 90"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[10KB]",
            "value": 38.99676911768582,
            "unit": "iter/sec",
            "range": "stddev: 0.022502760202438035",
            "extra": "mean: 25.64314999999525 msec\nrounds: 46"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[50KB]",
            "value": 7.68121882876557,
            "unit": "iter/sec",
            "range": "stddev: 0.05196668741073235",
            "extra": "mean: 130.1876723333382 msec\nrounds: 9"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[100KB]",
            "value": 3.9162261485977417,
            "unit": "iter/sec",
            "range": "stddev: 0.0713333589413896",
            "extra": "mean: 255.34786859999485 msec\nrounds: 5"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[500KB]",
            "value": 0.7424232853933858,
            "unit": "iter/sec",
            "range": "stddev: 0.08948460277670338",
            "extra": "mean: 1.346940511799994 sec\nrounds: 5"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[100B]",
            "value": 44502.97043297377,
            "unit": "iter/sec",
            "range": "stddev: 0.0000030123538536245885",
            "extra": "mean: 22.47041018320579 usec\nrounds: 21761"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[500B]",
            "value": 9238.994120210404,
            "unit": "iter/sec",
            "range": "stddev: 0.000018489267157546077",
            "extra": "mean: 108.23689104991297 usec\nrounds: 8123"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[1KB]",
            "value": 4649.213581862702,
            "unit": "iter/sec",
            "range": "stddev: 0.000029875509291207078",
            "extra": "mean: 215.09013995423956 usec\nrounds: 4330"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[5KB]",
            "value": 954.2848866561603,
            "unit": "iter/sec",
            "range": "stddev: 0.00007568496256639407",
            "extra": "mean: 1.047905100440212 msec\nrounds: 906"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[10KB]",
            "value": 540.7864774294601,
            "unit": "iter/sec",
            "range": "stddev: 0.00003796276182809325",
            "extra": "mean: 1.8491586637915507 msec\nrounds: 464"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[50KB]",
            "value": 95.29518988972963,
            "unit": "iter/sec",
            "range": "stddev: 0.00041424466149030744",
            "extra": "mean: 10.493709086021502 msec\nrounds: 93"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[100KB]",
            "value": 46.959099047367005,
            "unit": "iter/sec",
            "range": "stddev: 0.0011028959975718819",
            "extra": "mean: 21.295127468082672 msec\nrounds: 47"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[500KB]",
            "value": 9.389572114165595,
            "unit": "iter/sec",
            "range": "stddev: 0.0007262891679129089",
            "extra": "mean: 106.50112570000374 msec\nrounds: 10"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[100B]",
            "value": 6398.0078232200585,
            "unit": "iter/sec",
            "range": "stddev: 0.000008109041242711684",
            "extra": "mean: 156.29865227278032 usec\nrounds: 3497"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[500B]",
            "value": 1607.6212610351972,
            "unit": "iter/sec",
            "range": "stddev: 0.000021536179458887016",
            "extra": "mean: 622.0370582534277 usec\nrounds: 1442"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[1KB]",
            "value": 838.6276805677517,
            "unit": "iter/sec",
            "range": "stddev: 0.00007157825289066212",
            "extra": "mean: 1.1924242702351526 msec\nrounds: 766"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[5KB]",
            "value": 173.87325827263905,
            "unit": "iter/sec",
            "range": "stddev: 0.00020428629579174868",
            "extra": "mean: 5.751315699346744 msec\nrounds: 153"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[10KB]",
            "value": 83.98128825091494,
            "unit": "iter/sec",
            "range": "stddev: 0.0012918609697569396",
            "extra": "mean: 11.907414387503223 msec\nrounds: 80"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[50KB]",
            "value": 14.23731348344165,
            "unit": "iter/sec",
            "range": "stddev: 0.03834867467977158",
            "extra": "mean: 70.23797018749534 msec\nrounds: 16"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[100KB]",
            "value": 8.367488173651079,
            "unit": "iter/sec",
            "range": "stddev: 0.0030760340637166674",
            "extra": "mean: 119.51017787500007 msec\nrounds: 8"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[500KB]",
            "value": 1.4429014613817952,
            "unit": "iter/sec",
            "range": "stddev: 0.07969083071676766",
            "extra": "mean: 693.048019399987 msec\nrounds: 5"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadSmall::test_zerodep",
            "value": 47767.11664945096,
            "unit": "iter/sec",
            "range": "stddev: 0.0000023736453291420784",
            "extra": "mean: 20.93490397041778 usec\nrounds: 13902"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadSmall::test_commentjson",
            "value": 801.2039802766966,
            "unit": "iter/sec",
            "range": "stddev: 0.00011392968376576787",
            "extra": "mean: 1.2481216077516852 msec\nrounds: 645"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadMedium::test_zerodep",
            "value": 10104.2398540024,
            "unit": "iter/sec",
            "range": "stddev: 0.000008104793521963315",
            "extra": "mean: 98.96835530917143 usec\nrounds: 6856"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadMedium::test_commentjson",
            "value": 109.25604788822756,
            "unit": "iter/sec",
            "range": "stddev: 0.00013735688356492743",
            "extra": "mean: 9.152811394230845 msec\nrounds: 104"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadLarge::test_zerodep",
            "value": 539.0838005229109,
            "unit": "iter/sec",
            "range": "stddev: 0.00004817628243676768",
            "extra": "mean: 1.854999165306026 msec\nrounds: 490"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadLarge::test_commentjson",
            "value": 4.466990656605517,
            "unit": "iter/sec",
            "range": "stddev: 0.06586057708642865",
            "extra": "mean: 223.8643590000038 msec\nrounds: 6"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadPlainJson::test_zerodep",
            "value": 16894.994700900632,
            "unit": "iter/sec",
            "range": "stddev: 0.000003897325167769938",
            "extra": "mean: 59.18912776851551 usec\nrounds: 12507"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadPlainJson::test_stdlib",
            "value": 17215.41302949547,
            "unit": "iter/sec",
            "range": "stddev: 0.000004176202308472655",
            "extra": "mean: 58.08748232102724 usec\nrounds: 13632"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadVscodeSettings::test_zerodep",
            "value": 1769.8252077913137,
            "unit": "iter/sec",
            "range": "stddev: 0.000021027294892136044",
            "extra": "mean: 565.0275493860598 usec\nrounds: 1549"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadVscodeSettings::test_commentjson",
            "value": 27.353653141031636,
            "unit": "iter/sec",
            "range": "stddev: 0.02914790535452422",
            "extra": "mean: 36.55818821874135 msec\nrounds: 32"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadTsconfig::test_zerodep",
            "value": 3871.003773411243,
            "unit": "iter/sec",
            "range": "stddev: 0.000012665056073596722",
            "extra": "mean: 258.33092875514575 usec\nrounds: 3102"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadTsconfig::test_commentjson",
            "value": 58.78963118148075,
            "unit": "iter/sec",
            "range": "stddev: 0.0005237658234354223",
            "extra": "mean: 17.00980223728651 msec\nrounds: 59"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadEslintConfig::test_zerodep",
            "value": 1259.2619074514587,
            "unit": "iter/sec",
            "range": "stddev: 0.000022356396780601397",
            "extra": "mean: 794.1159770518568 usec\nrounds: 1133"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadEslintConfig::test_commentjson",
            "value": 15.86756126590058,
            "unit": "iter/sec",
            "range": "stddev: 0.039728061346381675",
            "extra": "mean: 63.0216567777811 msec\nrounds: 18"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlSmall::test_zerodep",
            "value": 111801.42467809381,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011066269687207995",
            "extra": "mean: 8.944429848539652 usec\nrounds: 38139"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlSmall::test_jsonlines",
            "value": 33141.212234103186,
            "unit": "iter/sec",
            "range": "stddev: 0.0000029633249057266315",
            "extra": "mean: 30.173911350501946 usec\nrounds: 3982"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlSmall::test_ndjson",
            "value": 95922.3702641126,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014923604837848993",
            "extra": "mean: 10.425096849114555 usec\nrounds: 23294"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlMedium::test_zerodep",
            "value": 10468.267140160635,
            "unit": "iter/sec",
            "range": "stddev: 0.000005678530836985016",
            "extra": "mean: 95.52679413038508 usec\nrounds: 6985"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlMedium::test_jsonlines",
            "value": 3595.8907894748436,
            "unit": "iter/sec",
            "range": "stddev: 0.000011317811469098805",
            "extra": "mean: 278.0952088219686 usec\nrounds: 2902"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlMedium::test_ndjson",
            "value": 10371.67905933178,
            "unit": "iter/sec",
            "range": "stddev: 0.000005602495855625874",
            "extra": "mean: 96.41640415977425 usec\nrounds: 7836"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlLarge::test_zerodep",
            "value": 526.9239959737422,
            "unit": "iter/sec",
            "range": "stddev: 0.008037545704566522",
            "extra": "mean: 1.897806908854142 msec\nrounds: 384"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlLarge::test_jsonlines",
            "value": 241.45429761630288,
            "unit": "iter/sec",
            "range": "stddev: 0.00986290650067261",
            "extra": "mean: 4.141570516127688 msec\nrounds: 248"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlLarge::test_ndjson",
            "value": 511.31594790897304,
            "unit": "iter/sec",
            "range": "stddev: 0.008607078429087662",
            "extra": "mean: 1.9557379426350785 msec\nrounds: 645"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestRepair::test_fast_path",
            "value": 1812.812616787624,
            "unit": "iter/sec",
            "range": "stddev: 0.00006153441875975582",
            "extra": "mean: 551.6289939398368 usec\nrounds: 1650"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestRepair::test_repair_damaged",
            "value": 227.2657282887,
            "unit": "iter/sec",
            "range": "stddev: 0.00004330103210502082",
            "extra": "mean: 4.400135504503702 msec\nrounds: 222"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestSimpleLog::test_zerodep",
            "value": 97483.86528976822,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016114910278616486",
            "extra": "mean: 10.258107811251907 usec\nrounds: 11752"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestSimpleLog::test_structlog",
            "value": 75646.42425564631,
            "unit": "iter/sec",
            "range": "stddev: 0.0000029756025607424976",
            "extra": "mean: 13.219395494762717 usec\nrounds: 15272"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestBoundLog::test_zerodep",
            "value": 84385.2350491092,
            "unit": "iter/sec",
            "range": "stddev: 0.000002123160660524731",
            "extra": "mean: 11.850414345803927 usec\nrounds: 19281"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestBoundLog::test_structlog",
            "value": 51074.71487962406,
            "unit": "iter/sec",
            "range": "stddev: 0.0000043108441259278206",
            "extra": "mean: 19.579159714486117 usec\nrounds: 16254"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestJSONRendering::test_zerodep",
            "value": 105335.52943221462,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016377129245527992",
            "extra": "mean: 9.49347295627843 usec\nrounds: 17213"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestJSONRendering::test_structlog",
            "value": 59420.34746193854,
            "unit": "iter/sec",
            "range": "stddev: 0.000008803768237138447",
            "extra": "mean: 16.82925197703608 usec\nrounds: 26681"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestBindAndLog::test_zerodep",
            "value": 87362.42874132055,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017945369596338767",
            "extra": "mean: 11.446568214821408 usec\nrounds: 17071"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestBindAndLog::test_structlog",
            "value": 44334.28852046131,
            "unit": "iter/sec",
            "range": "stddev: 0.000012693530044780098",
            "extra": "mean: 22.555904997516233 usec\nrounds: 14947"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestDecoratorOverhead::test_zerodep",
            "value": 3796323.116236884,
            "unit": "iter/sec",
            "range": "stddev: 4.431271342552537e-8",
            "extra": "mean: 263.4127731970436 nsec\nrounds: 190477"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestDecoratorOverhead::test_tenacity",
            "value": 51893.25908226571,
            "unit": "iter/sec",
            "range": "stddev: 0.000017524590527323866",
            "extra": "mean: 19.2703256200331 usec\nrounds: 8989"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestRetryWithFailures::test_zerodep",
            "value": 8001.316080596126,
            "unit": "iter/sec",
            "range": "stddev: 0.00001446678924728076",
            "extra": "mean: 124.97943962307468 usec\nrounds: 5830"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestRetryWithFailures::test_tenacity",
            "value": 5179.163508026942,
            "unit": "iter/sec",
            "range": "stddev: 0.000022444037307943577",
            "extra": "mean: 193.08137278349042 usec\nrounds: 3608"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestBackoffCalculation::test_zerodep",
            "value": 265632.33008000604,
            "unit": "iter/sec",
            "range": "stddev: 9.220267802199259e-7",
            "extra": "mean: 3.764601995919733 usec\nrounds: 90082"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestBackoffCalculation::test_tenacity",
            "value": 67487.08627053036,
            "unit": "iter/sec",
            "range": "stddev: 0.000003182849349458341",
            "extra": "mean: 14.817649646206029 usec\nrounds: 36192"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_small_ours",
            "value": 113732.33191902912,
            "unit": "iter/sec",
            "range": "stddev: 0.000002037487932794698",
            "extra": "mean: 8.792574487191052 usec\nrounds: 22930"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_small_ref",
            "value": 120727.31499392724,
            "unit": "iter/sec",
            "range": "stddev: 0.0000020016768904615466",
            "extra": "mean: 8.283129630194304 usec\nrounds: 32261"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_medium_ours",
            "value": 5332.01036154689,
            "unit": "iter/sec",
            "range": "stddev: 0.000031716071862028365",
            "extra": "mean: 187.54652226705093 usec\nrounds: 4199"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_medium_ref",
            "value": 5374.601555740388,
            "unit": "iter/sec",
            "range": "stddev: 0.000030741178062279456",
            "extra": "mean: 186.0603041228129 usec\nrounds: 4439"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_large_ours",
            "value": 888.1977795486832,
            "unit": "iter/sec",
            "range": "stddev: 0.00017291080659478464",
            "extra": "mean: 1.1258753658539054 msec\nrounds: 410"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_large_ref",
            "value": 877.7152061959309,
            "unit": "iter/sec",
            "range": "stddev: 0.0001876084364136453",
            "extra": "mean: 1.1393217218305451 msec\nrounds: 852"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_small_ours",
            "value": 80285.56965641673,
            "unit": "iter/sec",
            "range": "stddev: 0.0000025347125924027388",
            "extra": "mean: 12.455538452047044 usec\nrounds: 16748"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_small_ref",
            "value": 81688.66670963186,
            "unit": "iter/sec",
            "range": "stddev: 0.0000025466891640196107",
            "extra": "mean: 12.241600215542391 usec\nrounds: 13910"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_medium_ours",
            "value": 7301.655486070165,
            "unit": "iter/sec",
            "range": "stddev: 0.000021509981226090794",
            "extra": "mean: 136.95524280867042 usec\nrounds: 5284"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_medium_ref",
            "value": 7508.9023387781335,
            "unit": "iter/sec",
            "range": "stddev: 0.000022435222267597002",
            "extra": "mean: 133.17525716584595 usec\nrounds: 4919"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_large_ours",
            "value": 999.2960711231287,
            "unit": "iter/sec",
            "range": "stddev: 0.00014045584857260815",
            "extra": "mean: 1.0007044247417887 msec\nrounds: 485"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_large_ref",
            "value": 1032.835054831917,
            "unit": "iter/sec",
            "range": "stddev: 0.000184583951692608",
            "extra": "mean: 968.2088106147204 usec\nrounds: 961"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestSmallTable::test_zerodep",
            "value": 18693.800816463216,
            "unit": "iter/sec",
            "range": "stddev: 0.000008737874564164193",
            "extra": "mean: 53.49366936226914 usec\nrounds: 7543"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestSmallTable::test_reference",
            "value": 5712.2929974110875,
            "unit": "iter/sec",
            "range": "stddev: 0.000027438328479999183",
            "extra": "mean: 175.06104824336177 usec\nrounds: 1451"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestMediumTable::test_zerodep",
            "value": 2507.860167904182,
            "unit": "iter/sec",
            "range": "stddev: 0.00006292436222850486",
            "extra": "mean: 398.74631480578114 usec\nrounds: 1925"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestMediumTable::test_reference",
            "value": 562.2301455747219,
            "unit": "iter/sec",
            "range": "stddev: 0.00008793144387071668",
            "extra": "mean: 1.7786310603779205 msec\nrounds: 530"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestLargeTable::test_zerodep",
            "value": 164.43810791330642,
            "unit": "iter/sec",
            "range": "stddev: 0.0005490529852090699",
            "extra": "mean: 6.081315412162313 msec\nrounds: 148"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestLargeTable::test_reference",
            "value": 36.80860449558117,
            "unit": "iter/sec",
            "range": "stddev: 0.00023443778298982152",
            "extra": "mean: 27.16756078378491 msec\nrounds: 37"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSmall::test_zerodep",
            "value": 3654.420564514454,
            "unit": "iter/sec",
            "range": "stddev: 0.00003325988350229862",
            "extra": "mean: 273.64119217976906 usec\nrounds: 1816"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSmall::test_beautifulsoup4",
            "value": 1339.959367506355,
            "unit": "iter/sec",
            "range": "stddev: 0.00008703068895368484",
            "extra": "mean: 746.291286325335 usec\nrounds: 702"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestMedium::test_zerodep",
            "value": 461.5976293508943,
            "unit": "iter/sec",
            "range": "stddev: 0.00034908265137538203",
            "extra": "mean: 2.166388942261717 msec\nrounds: 433"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestMedium::test_beautifulsoup4",
            "value": 169.2745087158041,
            "unit": "iter/sec",
            "range": "stddev: 0.0005696822419629299",
            "extra": "mean: 5.907564036584537 msec\nrounds: 164"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestLarge::test_zerodep",
            "value": 32.1014525396254,
            "unit": "iter/sec",
            "range": "stddev: 0.043888473098102565",
            "extra": "mean: 31.151238367348636 msec\nrounds: 49"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestLarge::test_beautifulsoup4",
            "value": 12.808429490449614,
            "unit": "iter/sec",
            "range": "stddev: 0.06587260701683124",
            "extra": "mean: 78.07358433331994 msec\nrounds: 18"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeSmall::test_zerodep",
            "value": 3637.8196352400087,
            "unit": "iter/sec",
            "range": "stddev: 0.000032871890872073754",
            "extra": "mean: 274.88993415530456 usec\nrounds: 2597"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeSmall::test_beautifulsoup4",
            "value": 1038.291582737656,
            "unit": "iter/sec",
            "range": "stddev: 0.00008089682607373629",
            "extra": "mean: 963.1205883065209 usec\nrounds: 838"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeMedium::test_zerodep",
            "value": 447.9945889669422,
            "unit": "iter/sec",
            "range": "stddev: 0.0003601741061499623",
            "extra": "mean: 2.232169817733648 msec\nrounds: 406"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeMedium::test_beautifulsoup4",
            "value": 108.30737025152709,
            "unit": "iter/sec",
            "range": "stddev: 0.016517661787215452",
            "extra": "mean: 9.232982000002908 msec\nrounds: 127"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeLarge::test_zerodep",
            "value": 35.402459115878315,
            "unit": "iter/sec",
            "range": "stddev: 0.03708708086939844",
            "extra": "mean: 28.24662537500089 msec\nrounds: 48"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeLarge::test_beautifulsoup4",
            "value": 9.92010437922538,
            "unit": "iter/sec",
            "range": "stddev: 0.06720887136684321",
            "extra": "mean: 100.8053909285666 msec\nrounds: 14"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsSmall::test_zerodep",
            "value": 3320.7475125556434,
            "unit": "iter/sec",
            "range": "stddev: 0.00004115190450784021",
            "extra": "mean: 301.1370169574865 usec\nrounds: 2005"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsSmall::test_beautifulsoup4",
            "value": 1139.763337223645,
            "unit": "iter/sec",
            "range": "stddev: 0.00008484833883929576",
            "extra": "mean: 877.3751245902546 usec\nrounds: 915"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsMedium::test_zerodep",
            "value": 439.917761504739,
            "unit": "iter/sec",
            "range": "stddev: 0.0002912362763355457",
            "extra": "mean: 2.2731521377529726 msec\nrounds: 392"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsMedium::test_beautifulsoup4",
            "value": 154.80969984764022,
            "unit": "iter/sec",
            "range": "stddev: 0.0006813816538675756",
            "extra": "mean: 6.459543562090584 msec\nrounds: 153"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsLarge::test_zerodep",
            "value": 33.12439191030942,
            "unit": "iter/sec",
            "range": "stddev: 0.04063503050591927",
            "extra": "mean: 30.189233441860306 msec\nrounds: 43"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsLarge::test_beautifulsoup4",
            "value": 11.985919919892675,
            "unit": "iter/sec",
            "range": "stddev: 0.06485329475409626",
            "extra": "mean: 83.43122652941555 msec\nrounds: 17"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectSmall::test_zerodep",
            "value": 2392.9953982057,
            "unit": "iter/sec",
            "range": "stddev: 0.00005081758102543025",
            "extra": "mean: 417.88630297818935 usec\nrounds: 1746"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectSmall::test_beautifulsoup4",
            "value": 826.37866819789,
            "unit": "iter/sec",
            "range": "stddev: 0.00008853066989778703",
            "extra": "mean: 1.2100989999908052 msec\nrounds: 7"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectMedium::test_zerodep",
            "value": 273.5329155784103,
            "unit": "iter/sec",
            "range": "stddev: 0.011216410752407226",
            "extra": "mean: 3.655867148147084 msec\nrounds: 297"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectMedium::test_beautifulsoup4",
            "value": 117.00390898355953,
            "unit": "iter/sec",
            "range": "stddev: 0.0006469776665758628",
            "extra": "mean: 8.546723000002608 msec\nrounds: 111"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectLarge::test_zerodep",
            "value": 26.079032720275205,
            "unit": "iter/sec",
            "range": "stddev: 0.04333892750198726",
            "extra": "mean: 38.34498045713742 msec\nrounds: 35"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectLarge::test_beautifulsoup4",
            "value": 10.729265856322803,
            "unit": "iter/sec",
            "range": "stddev: 0.052611086160702335",
            "extra": "mean: 93.2030218461495 msec\nrounds: 13"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectSmall::test_zerodep",
            "value": 2032.9273661851917,
            "unit": "iter/sec",
            "range": "stddev: 0.00003346365041849503",
            "extra": "mean: 491.9014897598186 usec\nrounds: 1660"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectSmall::test_beautifulsoup4",
            "value": 644.1403722913084,
            "unit": "iter/sec",
            "range": "stddev: 0.00009008622536734129",
            "extra": "mean: 1.5524566430184201 msec\nrounds: 437"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectMedium::test_zerodep",
            "value": 205.09270853323937,
            "unit": "iter/sec",
            "range": "stddev: 0.012371110234358142",
            "extra": "mean: 4.8758437447713066 msec\nrounds: 239"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectMedium::test_beautifulsoup4",
            "value": 89.98795801394321,
            "unit": "iter/sec",
            "range": "stddev: 0.0006860040999739446",
            "extra": "mean: 11.11259797499855 msec\nrounds: 80"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectLarge::test_zerodep",
            "value": 10.230827492755571,
            "unit": "iter/sec",
            "range": "stddev: 0.0035394367124541273",
            "extra": "mean: 97.74380427273339 msec\nrounds: 11"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectLarge::test_beautifulsoup4",
            "value": 6.941413013690919,
            "unit": "iter/sec",
            "range": "stddev: 0.08061868777213596",
            "extra": "mean: 144.06288720000475 msec\nrounds: 10"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseBlogPost::test_zerodep",
            "value": 314.8992617579027,
            "unit": "iter/sec",
            "range": "stddev: 0.0005292043001676278",
            "extra": "mean: 3.175618750001417 msec\nrounds: 280"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseBlogPost::test_beautifulsoup4",
            "value": 112.84343882409567,
            "unit": "iter/sec",
            "range": "stddev: 0.0006891778711640957",
            "extra": "mean: 8.861835569889317 msec\nrounds: 93"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseDocsPage::test_zerodep",
            "value": 224.49599960197625,
            "unit": "iter/sec",
            "range": "stddev: 0.0005493510595191774",
            "extra": "mean: 4.4544223584071245 msec\nrounds: 226"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseDocsPage::test_beautifulsoup4",
            "value": 63.70292277416141,
            "unit": "iter/sec",
            "range": "stddev: 0.022854320776809205",
            "extra": "mean: 15.697866855264778 msec\nrounds: 76"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseEcommerce::test_zerodep",
            "value": 154.41326146161288,
            "unit": "iter/sec",
            "range": "stddev: 0.000604942687446562",
            "extra": "mean: 6.476127701302391 msec\nrounds: 154"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseEcommerce::test_beautifulsoup4",
            "value": 46.19091654702349,
            "unit": "iter/sec",
            "range": "stddev: 0.027062608647032943",
            "extra": "mean: 21.64927814285684 msec\nrounds: 56"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSerializeBlogPost::test_zerodep",
            "value": 305.89967263868095,
            "unit": "iter/sec",
            "range": "stddev: 0.0004950737386896067",
            "extra": "mean: 3.2690456690392353 msec\nrounds: 281"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSerializeBlogPost::test_beautifulsoup4",
            "value": 69.702943333663,
            "unit": "iter/sec",
            "range": "stddev: 0.02202954309659762",
            "extra": "mean: 14.346596458819128 msec\nrounds: 85"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSerializeEcommerce::test_zerodep",
            "value": 146.09133413622249,
            "unit": "iter/sec",
            "range": "stddev: 0.0007306305241486465",
            "extra": "mean: 6.845032978256962 msec\nrounds: 138"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSerializeEcommerce::test_beautifulsoup4",
            "value": 33.93410096002402,
            "unit": "iter/sec",
            "range": "stddev: 0.03218402307846352",
            "extra": "mean: 29.46888150000047 msec\nrounds: 42"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSelectEcommerce::test_zerodep",
            "value": 110.27510855880068,
            "unit": "iter/sec",
            "range": "stddev: 0.0006209736064614491",
            "extra": "mean: 9.068229567570835 msec\nrounds: 111"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSelectEcommerce::test_beautifulsoup4",
            "value": 31.889225947740222,
            "unit": "iter/sec",
            "range": "stddev: 0.03504835044900689",
            "extra": "mean: 31.358553564103158 msec\nrounds: 39"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSelectDocsPage::test_zerodep",
            "value": 153.6999719767739,
            "unit": "iter/sec",
            "range": "stddev: 0.0006340139670771819",
            "extra": "mean: 6.506182058062531 msec\nrounds: 155"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSelectDocsPage::test_beautifulsoup4",
            "value": 43.30909727093417,
            "unit": "iter/sec",
            "range": "stddev: 0.02881256794413636",
            "extra": "mean: 23.089837078435835 msec\nrounds: 51"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[5nodes]",
            "value": 3670.8558499196356,
            "unit": "iter/sec",
            "range": "stddev: 0.00003443379526777984",
            "extra": "mean: 272.4160361736603 usec\nrounds: 2875"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[25nodes]",
            "value": 912.644063426913,
            "unit": "iter/sec",
            "range": "stddev: 0.00012072101649542576",
            "extra": "mean: 1.095717421581719 msec\nrounds: 797"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[50nodes]",
            "value": 444.59750198634003,
            "unit": "iter/sec",
            "range": "stddev: 0.0005188384525580744",
            "extra": "mean: 2.249225412946032 msec\nrounds: 448"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[250nodes]",
            "value": 70.53591504653859,
            "unit": "iter/sec",
            "range": "stddev: 0.02889499625934162",
            "extra": "mean: 14.177174838381472 msec\nrounds: 99"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[500nodes]",
            "value": 35.73538615749461,
            "unit": "iter/sec",
            "range": "stddev: 0.03870041466388488",
            "extra": "mean: 27.983467020413737 msec\nrounds: 49"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[2500nodes]",
            "value": 6.226034498965418,
            "unit": "iter/sec",
            "range": "stddev: 0.09705009990687899",
            "extra": "mean: 160.61587839999447 msec\nrounds: 10"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[5000nodes]",
            "value": 3.085176310862839,
            "unit": "iter/sec",
            "range": "stddev: 0.11494140950285536",
            "extra": "mean: 324.1305842000088 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[25000nodes]",
            "value": 0.689926530700673,
            "unit": "iter/sec",
            "range": "stddev: 0.1396408476885926",
            "extra": "mean: 1.4494296936000182 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[5nodes]",
            "value": 1352.0518018285352,
            "unit": "iter/sec",
            "range": "stddev: 0.00008022808913835793",
            "extra": "mean: 739.6166320310989 usec\nrounds: 1049"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[25nodes]",
            "value": 326.0074246870033,
            "unit": "iter/sec",
            "range": "stddev: 0.00046339334690495326",
            "extra": "mean: 3.067414801856401 msec\nrounds: 323"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[50nodes]",
            "value": 165.87958701251725,
            "unit": "iter/sec",
            "range": "stddev: 0.0006946540639424217",
            "extra": "mean: 6.028469313252753 msec\nrounds: 166"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[250nodes]",
            "value": 26.663837317512158,
            "unit": "iter/sec",
            "range": "stddev: 0.053405431914144645",
            "extra": "mean: 37.50397919444342 msec\nrounds: 36"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[500nodes]",
            "value": 11.517379841961375,
            "unit": "iter/sec",
            "range": "stddev: 0.07332572949413349",
            "extra": "mean: 86.82530347368511 msec\nrounds: 19"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[2500nodes]",
            "value": 2.4835121873458577,
            "unit": "iter/sec",
            "range": "stddev: 0.11076263249350908",
            "extra": "mean: 402.6555638000332 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[5000nodes]",
            "value": 1.3105646500772548,
            "unit": "iter/sec",
            "range": "stddev: 0.007674683613330697",
            "extra": "mean: 763.029889400002 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[25000nodes]",
            "value": 0.2694135604583235,
            "unit": "iter/sec",
            "range": "stddev: 0.16669392593082497",
            "extra": "mean: 3.7117656524000155 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[5nodes]",
            "value": 3588.16036043722,
            "unit": "iter/sec",
            "range": "stddev: 0.00003194952640964596",
            "extra": "mean: 278.6943446078729 usec\nrounds: 2513"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[25nodes]",
            "value": 863.1526307785161,
            "unit": "iter/sec",
            "range": "stddev: 0.0001219831707289498",
            "extra": "mean: 1.1585436507307578 msec\nrounds: 753"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[50nodes]",
            "value": 442.99687671420025,
            "unit": "iter/sec",
            "range": "stddev: 0.00036137235848607204",
            "extra": "mean: 2.257352258140526 msec\nrounds: 430"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[250nodes]",
            "value": 93.54305289534632,
            "unit": "iter/sec",
            "range": "stddev: 0.0007145716183499921",
            "extra": "mean: 10.69026473958227 msec\nrounds: 96"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[500nodes]",
            "value": 29.130009429231926,
            "unit": "iter/sec",
            "range": "stddev: 0.06940966485794821",
            "extra": "mean: 34.32885946808178 msec\nrounds: 47"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[2500nodes]",
            "value": 5.967513936240324,
            "unit": "iter/sec",
            "range": "stddev: 0.09528525024481857",
            "extra": "mean: 167.57396977777717 msec\nrounds: 9"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[5000nodes]",
            "value": 3.5050745042106572,
            "unit": "iter/sec",
            "range": "stddev: 0.10828564152578322",
            "extra": "mean: 285.30064020000054 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[25000nodes]",
            "value": 0.6459715628770784,
            "unit": "iter/sec",
            "range": "stddev: 0.07907341195390792",
            "extra": "mean: 1.54805576199999 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[5nodes]",
            "value": 1033.257977507839,
            "unit": "iter/sec",
            "range": "stddev: 0.00008191567117646123",
            "extra": "mean: 967.8125132040543 usec\nrounds: 871"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[25nodes]",
            "value": 252.64036823887722,
            "unit": "iter/sec",
            "range": "stddev: 0.0004345182622755192",
            "extra": "mean: 3.958195623964882 msec\nrounds: 242"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[50nodes]",
            "value": 129.16596163152258,
            "unit": "iter/sec",
            "range": "stddev: 0.0006354326384434034",
            "extra": "mean: 7.74197774219143 msec\nrounds: 128"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[250nodes]",
            "value": 20.89288849644958,
            "unit": "iter/sec",
            "range": "stddev: 0.06019821455282472",
            "extra": "mean: 47.863176035708726 msec\nrounds: 28"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[500nodes]",
            "value": 9.81401995462131,
            "unit": "iter/sec",
            "range": "stddev: 0.07260041322689174",
            "extra": "mean: 101.89504449999731 msec\nrounds: 14"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[2500nodes]",
            "value": 2.0143131784732105,
            "unit": "iter/sec",
            "range": "stddev: 0.12150018961495114",
            "extra": "mean: 496.44713180001645 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[5000nodes]",
            "value": 1.0303490397713397,
            "unit": "iter/sec",
            "range": "stddev: 0.08181942482979282",
            "extra": "mean: 970.5448943999841 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[25000nodes]",
            "value": 0.21987914758400548,
            "unit": "iter/sec",
            "range": "stddev: 0.08685985465179755",
            "extra": "mean: 4.547952868599998 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[5nodes]",
            "value": 2446.4022140198913,
            "unit": "iter/sec",
            "range": "stddev: 0.00003201056393458217",
            "extra": "mean: 408.7635280368779 usec\nrounds: 1712"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[25nodes]",
            "value": 638.9709239753876,
            "unit": "iter/sec",
            "range": "stddev: 0.00016935602390176496",
            "extra": "mean: 1.565016438899055 msec\nrounds: 581"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[50nodes]",
            "value": 328.40760034648775,
            "unit": "iter/sec",
            "range": "stddev: 0.0003624339479839259",
            "extra": "mean: 3.044996519401335 msec\nrounds: 335"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[250nodes]",
            "value": 50.03468727823268,
            "unit": "iter/sec",
            "range": "stddev: 0.04680397599082419",
            "extra": "mean: 19.98613470769197 msec\nrounds: 65"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[500nodes]",
            "value": 26.13475862907957,
            "unit": "iter/sec",
            "range": "stddev: 0.04335251560241053",
            "extra": "mean: 38.26321927026799 msec\nrounds: 37"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[2500nodes]",
            "value": 4.664410279961147,
            "unit": "iter/sec",
            "range": "stddev: 0.09959732952760984",
            "extra": "mean: 214.38937399999247 msec\nrounds: 8"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[5000nodes]",
            "value": 2.462738414387455,
            "unit": "iter/sec",
            "range": "stddev: 0.10605612333952885",
            "extra": "mean: 406.0520573999838 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[25000nodes]",
            "value": 0.5180975552975128,
            "unit": "iter/sec",
            "range": "stddev: 0.1383191040980448",
            "extra": "mean: 1.9301384261999828 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[5nodes]",
            "value": 858.1304780383696,
            "unit": "iter/sec",
            "range": "stddev: 0.00008483731965113885",
            "extra": "mean: 1.16532395200079 msec\nrounds: 500"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[25nodes]",
            "value": 219.5676343876445,
            "unit": "iter/sec",
            "range": "stddev: 0.0004954020237398129",
            "extra": "mean: 4.5544053101856985 msec\nrounds: 216"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[50nodes]",
            "value": 117.53203466169911,
            "unit": "iter/sec",
            "range": "stddev: 0.0006384592932887044",
            "extra": "mean: 8.508318628860394 msec\nrounds: 97"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[250nodes]",
            "value": 18.724068583357504,
            "unit": "iter/sec",
            "range": "stddev: 0.06800028394925084",
            "extra": "mean: 53.40719596000781 msec\nrounds: 25"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[500nodes]",
            "value": 10.447864097695742,
            "unit": "iter/sec",
            "range": "stddev: 0.05795899303359035",
            "extra": "mean: 95.71334299998678 msec\nrounds: 13"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[2500nodes]",
            "value": 1.8667748646392095,
            "unit": "iter/sec",
            "range": "stddev: 0.11680947970615986",
            "extra": "mean: 535.6832357999792 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[5000nodes]",
            "value": 0.9714627895788467,
            "unit": "iter/sec",
            "range": "stddev: 0.001854352801408147",
            "extra": "mean: 1.0293755053999802 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[25000nodes]",
            "value": 0.2031641812478565,
            "unit": "iter/sec",
            "range": "stddev: 0.07008576485844976",
            "extra": "mean: 4.92212748259999 sec\nrounds: 5"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkSimple::test_ours",
            "value": 162200.47296234872,
            "unit": "iter/sec",
            "range": "stddev: 9.526898944105096e-7",
            "extra": "mean: 6.165210136175916 usec\nrounds: 11859"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkSimple::test_pydantic",
            "value": 686650.379706186,
            "unit": "iter/sec",
            "range": "stddev: 4.2844150762228827e-7",
            "extra": "mean: 1.4563452224811912 usec\nrounds: 62661"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkNested::test_ours",
            "value": 88320.3693711241,
            "unit": "iter/sec",
            "range": "stddev: 0.000006028596859215024",
            "extra": "mean: 11.32241641560599 usec\nrounds: 10307"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkNested::test_pydantic",
            "value": 464726.5360666796,
            "unit": "iter/sec",
            "range": "stddev: 5.190262592370517e-7",
            "extra": "mean: 2.151803097933101 usec\nrounds: 36348"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConstrained::test_ours",
            "value": 96319.49836651757,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011572939119145747",
            "extra": "mean: 10.382113870597342 usec\nrounds: 8334"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConstrained::test_pydantic",
            "value": 629584.9947861212,
            "unit": "iter/sec",
            "range": "stddev: 4.947635765034367e-7",
            "extra": "mean: 1.5883478931064963 usec\nrounds: 55701"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkListOfDicts::test_ours",
            "value": 3998.3143575267363,
            "unit": "iter/sec",
            "range": "stddev: 0.000011916497659410513",
            "extra": "mean: 250.10539707002343 usec\nrounds: 2594"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkListOfDicts::test_pydantic",
            "value": 32223.756796098984,
            "unit": "iter/sec",
            "range": "stddev: 0.000002452725303651911",
            "extra": "mean: 31.03300482087366 usec\nrounds: 19499"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkJsonSchema::test_ours",
            "value": 102388.18543927293,
            "unit": "iter/sec",
            "range": "stddev: 0.000001315890051168052",
            "extra": "mean: 9.76675185432509 usec\nrounds: 17115"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkJsonSchema::test_pydantic",
            "value": 5572.314359710082,
            "unit": "iter/sec",
            "range": "stddev: 0.000054156609045608",
            "extra": "mean: 179.45864778024267 usec\nrounds: 1465"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkDiscUnionFlat50::test_ours",
            "value": 2506.4955851903046,
            "unit": "iter/sec",
            "range": "stddev: 0.000012176707759509249",
            "extra": "mean: 398.96339969977464 usec\nrounds: 1336"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkDiscUnionFlat500::test_ours",
            "value": 253.0098379655484,
            "unit": "iter/sec",
            "range": "stddev: 0.0002844938643572088",
            "extra": "mean: 3.9524154793386614 msec\nrounds: 242"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkDiscUnionFlat2000::test_ours",
            "value": 64.37648117108921,
            "unit": "iter/sec",
            "range": "stddev: 0.0002549124047615269",
            "extra": "mean: 15.53362317742041 msec\nrounds: 62"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConversationSmall::test_ours",
            "value": 1636.4983467281547,
            "unit": "iter/sec",
            "range": "stddev: 0.000016793995043321848",
            "extra": "mean: 611.0608067519875 usec\nrounds: 1392"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConversationMedium::test_ours",
            "value": 112.38522448226557,
            "unit": "iter/sec",
            "range": "stddev: 0.00013407023216265276",
            "extra": "mean: 8.89796683333404 msec\nrounds: 108"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConversationLarge::test_ours",
            "value": 15.972862536359417,
            "unit": "iter/sec",
            "range": "stddev: 0.08360069385364349",
            "extra": "mean: 62.60618581820733 msec\nrounds: 22"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkTools10::test_ours",
            "value": 2306.4088589969947,
            "unit": "iter/sec",
            "range": "stddev: 0.000016171560717796187",
            "extra": "mean: 433.57447058839233 usec\nrounds: 1751"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkTools50::test_ours",
            "value": 305.35999812500097,
            "unit": "iter/sec",
            "range": "stddev: 0.000180090835776297",
            "extra": "mean: 3.274823179657749 msec\nrounds: 295"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkTools200::test_ours",
            "value": 62.757868803587165,
            "unit": "iter/sec",
            "range": "stddev: 0.00018609756460011637",
            "extra": "mean: 15.934256836058161 msec\nrounds: 61"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestSmallStream::test_zerodep",
            "value": 33551.64095101802,
            "unit": "iter/sec",
            "range": "stddev: 0.0000028650308531536637",
            "extra": "mean: 29.80480154338497 usec\nrounds: 12179"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestSmallStream::test_httpx_sse",
            "value": 46058.05712783038,
            "unit": "iter/sec",
            "range": "stddev: 0.000001931688650277127",
            "extra": "mean: 21.71172781397577 usec\nrounds: 22345"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestMediumStream::test_zerodep",
            "value": 2554.54558138067,
            "unit": "iter/sec",
            "range": "stddev: 0.000016012905709419944",
            "extra": "mean: 391.4590552968424 usec\nrounds: 2351"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestMediumStream::test_httpx_sse",
            "value": 3206.604273824759,
            "unit": "iter/sec",
            "range": "stddev: 0.0000120583797765148",
            "extra": "mean: 311.85637971074755 usec\nrounds: 2839"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestLargeStream::test_zerodep",
            "value": 344.18771340952344,
            "unit": "iter/sec",
            "range": "stddev: 0.00006708743258745192",
            "extra": "mean: 2.9053913345540434 msec\nrounds: 272"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestLargeStream::test_httpx_sse",
            "value": 461.4682636375163,
            "unit": "iter/sec",
            "range": "stddev: 0.000051892139756323055",
            "extra": "mean: 2.1669962569419527 msec\nrounds: 432"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderSmall::test_zerodep",
            "value": 18691.555628935814,
            "unit": "iter/sec",
            "range": "stddev: 0.0000035188498904063852",
            "extra": "mean: 53.50009490124681 usec\nrounds: 3667"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderSmall::test_mistune",
            "value": 8804.845542358711,
            "unit": "iter/sec",
            "range": "stddev: 0.000009876512521358854",
            "extra": "mean: 113.5738265014598 usec\nrounds: 317"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderMedium::test_zerodep",
            "value": 2647.332964279248,
            "unit": "iter/sec",
            "range": "stddev: 0.0000182452420033655",
            "extra": "mean: 377.73865754444523 usec\nrounds: 1425"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderMedium::test_mistune",
            "value": 1086.5853455591207,
            "unit": "iter/sec",
            "range": "stddev: 0.00003206721009863462",
            "extra": "mean: 920.314270836621 usec\nrounds: 144"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderLarge::test_zerodep",
            "value": 160.8288455332304,
            "unit": "iter/sec",
            "range": "stddev: 0.00009324674638432057",
            "extra": "mean: 6.217790077920943 msec\nrounds: 154"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderLarge::test_mistune",
            "value": 74.84213442469037,
            "unit": "iter/sec",
            "range": "stddev: 0.00015399564739390463",
            "extra": "mean: 13.361457522383283 msec\nrounds: 67"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderGFMMedium::test_zerodep",
            "value": 2880.4874676867394,
            "unit": "iter/sec",
            "range": "stddev: 0.000013447108220077773",
            "extra": "mean: 347.16346146892965 usec\nrounds: 2245"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderGFMMedium::test_mistune",
            "value": 1286.8501205209482,
            "unit": "iter/sec",
            "range": "stddev: 0.000020130026330517328",
            "extra": "mean: 777.091274308756 usec\nrounds: 288"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderGFMLarge::test_zerodep",
            "value": 143.39457045560374,
            "unit": "iter/sec",
            "range": "stddev: 0.0003238821289533703",
            "extra": "mean: 6.97376474452782 msec\nrounds: 137"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderGFMLarge::test_mistune",
            "value": 74.13555871100331,
            "unit": "iter/sec",
            "range": "stddev: 0.0008037386242736949",
            "extra": "mean: 13.488803718310395 msec\nrounds: 71"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseSmall::test_zerodep",
            "value": 93380.02822076122,
            "unit": "iter/sec",
            "range": "stddev: 0.000002216914697030001",
            "extra": "mean: 10.708928012271361 usec\nrounds: 24268"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseSmall::test_unidiff",
            "value": 46952.571473392134,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018606740727031883",
            "extra": "mean: 21.29808801987974 usec\nrounds: 12963"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseMedium::test_zerodep",
            "value": 33270.48080569981,
            "unit": "iter/sec",
            "range": "stddev: 0.0000026669302942209",
            "extra": "mean: 30.0566741382554 usec\nrounds: 18738"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseMedium::test_unidiff",
            "value": 16318.786194137354,
            "unit": "iter/sec",
            "range": "stddev: 0.000003784124730630562",
            "extra": "mean: 61.27906745657698 usec\nrounds: 9873"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseLarge::test_zerodep",
            "value": 10619.916832373508,
            "unit": "iter/sec",
            "range": "stddev: 0.000005877898637683538",
            "extra": "mean: 94.16269597814771 usec\nrounds: 7312"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseLarge::test_unidiff",
            "value": 5293.225953964575,
            "unit": "iter/sec",
            "range": "stddev: 0.00001141542020710759",
            "extra": "mean: 188.92070897729383 usec\nrounds: 4144"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestApplySmall::test_zerodep",
            "value": 398465.2321057424,
            "unit": "iter/sec",
            "range": "stddev: 5.903014351083698e-7",
            "extra": "mean: 2.509629245983062 usec\nrounds: 56520"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestApplyMedium::test_zerodep",
            "value": 134397.1781325467,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011746403871146707",
            "extra": "mean: 7.440632414274122 usec\nrounds: 63898"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestApplyLarge::test_zerodep",
            "value": 17207.53383256596,
            "unit": "iter/sec",
            "range": "stddev: 0.000004108503226709579",
            "extra": "mean: 58.11408013084706 usec\nrounds: 7650"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestCronParsing::test_zerodep",
            "value": 23746.942945048962,
            "unit": "iter/sec",
            "range": "stddev: 0.000003632223656136047",
            "extra": "mean: 42.11068356520778 usec\nrounds: 12881"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestCronParsing::test_croniter",
            "value": 2813.741678199865,
            "unit": "iter/sec",
            "range": "stddev: 0.00001552006121226498",
            "extra": "mean: 355.3986521746963 usec\nrounds: 1242"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestCronParsing::test_apscheduler",
            "value": 5744.959096428427,
            "unit": "iter/sec",
            "range": "stddev: 0.000006263506022726201",
            "extra": "mean: 174.0656431516959 usec\nrounds: 241"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestNextFireTime::test_zerodep",
            "value": 18969.693315934313,
            "unit": "iter/sec",
            "range": "stddev: 0.000004127772741192996",
            "extra": "mean: 52.715665105666844 usec\nrounds: 10033"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestNextFireTime::test_croniter",
            "value": 1476.3900080786557,
            "unit": "iter/sec",
            "range": "stddev: 0.0000249196207701082",
            "extra": "mean: 677.3278026321649 usec\nrounds: 1064"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestNextFireTime::test_apscheduler",
            "value": 7746.190473535612,
            "unit": "iter/sec",
            "range": "stddev: 0.000007992622415144768",
            "extra": "mean: 129.09571529598185 usec\nrounds: 4524"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestBatchNextFireTime::test_zerodep",
            "value": 1480.7749408557402,
            "unit": "iter/sec",
            "range": "stddev: 0.00002174286183504265",
            "extra": "mean: 675.322071173152 usec\nrounds: 1391"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestBatchNextFireTime::test_croniter",
            "value": 237.02321266010756,
            "unit": "iter/sec",
            "range": "stddev: 0.0002004965135086326",
            "extra": "mean: 4.218996058559061 msec\nrounds: 222"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestBatchNextFireTime::test_apscheduler",
            "value": 1060.7262360689726,
            "unit": "iter/sec",
            "range": "stddev: 0.000027874747729065535",
            "extra": "mean: 942.7503214269285 usec\nrounds: 980"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestJobAddOverhead::test_zerodep",
            "value": 1876.8713108892407,
            "unit": "iter/sec",
            "range": "stddev: 0.000016129679123632704",
            "extra": "mean: 532.8015800541014 usec\nrounds: 1474"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestJobAddOverhead::test_schedule",
            "value": 1729.915532669845,
            "unit": "iter/sec",
            "range": "stddev: 0.004485764289755056",
            "extra": "mean: 578.0629060290948 usec\nrounds: 1394"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestIndexingPerformance::test_index_1k_ours",
            "value": 5.2186799479961365,
            "unit": "iter/sec",
            "range": "stddev: 0.10036927475322266",
            "extra": "mean: 191.61933859998044 msec\nrounds: 5"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestIndexingPerformance::test_index_1k_rank_bm25",
            "value": 79.49751870143209,
            "unit": "iter/sec",
            "range": "stddev: 0.00019620444041030624",
            "extra": "mean: 12.579008959458074 msec\nrounds: 74"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestIndexingPerformance::test_index_1k_bm25s",
            "value": 20.215526113329815,
            "unit": "iter/sec",
            "range": "stddev: 0.000323514313495131",
            "extra": "mean: 49.46692925001912 msec\nrounds: 20"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestSearchPerformance::test_search_ours",
            "value": 334259.3616067964,
            "unit": "iter/sec",
            "range": "stddev: 5.572324677293286e-7",
            "extra": "mean: 2.9916888346611 usec\nrounds: 52313"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestSearchPerformance::test_search_rank_bm25",
            "value": 8782.133350794582,
            "unit": "iter/sec",
            "range": "stddev: 0.00001206413285577327",
            "extra": "mean: 113.8675490402936 usec\nrounds: 4007"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestSearchPerformance::test_search_bm25s",
            "value": 23860.002736544833,
            "unit": "iter/sec",
            "range": "stddev: 0.00001527186953078069",
            "extra": "mean: 41.91114355860338 usec\nrounds: 4890"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestLargeSearchPerformance::test_search_1k_ours",
            "value": 325826.4982074524,
            "unit": "iter/sec",
            "range": "stddev: 7.230919482162362e-7",
            "extra": "mean: 3.069118090460844 usec\nrounds: 57202"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestLargeSearchPerformance::test_search_1k_rank_bm25",
            "value": 2413.625265583737,
            "unit": "iter/sec",
            "range": "stddev: 0.00001232817388666326",
            "extra": "mean: 414.31452274682306 usec\nrounds: 1297"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestLargeSearchPerformance::test_search_1k_bm25s",
            "value": 27752.498160717394,
            "unit": "iter/sec",
            "range": "stddev: 0.000005471939881771",
            "extra": "mean: 36.03279222680796 usec\nrounds: 7436"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestCalibrationPerformance::test_calibrate_corpus",
            "value": 862.2228504163647,
            "unit": "iter/sec",
            "range": "stddev: 0.000041223499134945345",
            "extra": "mean: 1.1597929694360376 msec\nrounds: 1276"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestCalibrationPerformance::test_search_raw",
            "value": 25238.189080927066,
            "unit": "iter/sec",
            "range": "stddev: 0.000003801392929351542",
            "extra": "mean: 39.62249418107883 usec\nrounds: 15209"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestCalibrationPerformance::test_search_calibrated",
            "value": 13562.801966125335,
            "unit": "iter/sec",
            "range": "stddev: 0.000005285025228946462",
            "extra": "mean: 73.731077287541 usec\nrounds: 9730"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestRRFPerformance::test_rrf_2_lists_1000_results",
            "value": 1169.2358864824978,
            "unit": "iter/sec",
            "range": "stddev: 0.000017740196251338175",
            "extra": "mean: 855.2594147690564 usec\nrounds: 921"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestRRFPerformance::test_rrf_10_lists_100_results",
            "value": 2408.668543387598,
            "unit": "iter/sec",
            "range": "stddev: 0.00003294484089233179",
            "extra": "mean: 415.167127392954 usec\nrounds: 2088"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestRRFPerformance::test_rrf_overlapping_docs",
            "value": 1260.2508377151944,
            "unit": "iter/sec",
            "range": "stddev: 0.000023670043364317605",
            "extra": "mean: 793.4928270414619 usec\nrounds: 1139"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestMMRPerformance::test_mmr_100_candidates",
            "value": 258.11411278367234,
            "unit": "iter/sec",
            "range": "stddev: 0.00006693854173105001",
            "extra": "mean: 3.874255418331614 msec\nrounds: 251"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestMMRPerformance::test_mmr_500_candidates",
            "value": 41.11498446797368,
            "unit": "iter/sec",
            "range": "stddev: 0.0002168567439927118",
            "extra": "mean: 24.322032780504767 msec\nrounds: 41"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_broad_query_ours",
            "value": 218.76793850973843,
            "unit": "iter/sec",
            "range": "stddev: 0.00010680894287603677",
            "extra": "mean: 4.571053723923468 msec\nrounds: 163"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_broad_query_rank_bm25",
            "value": 2890.3870016948654,
            "unit": "iter/sec",
            "range": "stddev: 0.000011604909462219716",
            "extra": "mean: 345.9744315946688 usec\nrounds: 1323"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_broad_query_bm25s",
            "value": 16740.610360291386,
            "unit": "iter/sec",
            "range": "stddev: 0.000008485621551469972",
            "extra": "mean: 59.73497850305346 usec\nrounds: 6652"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_selective_query_ours",
            "value": 53565.548594465414,
            "unit": "iter/sec",
            "range": "stddev: 0.000004159368218553268",
            "extra": "mean: 18.668715736878003 usec\nrounds: 16045"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_selective_query_rank_bm25",
            "value": 3058.77970949298,
            "unit": "iter/sec",
            "range": "stddev: 0.00003666456549457619",
            "extra": "mean: 326.92776040604735 usec\nrounds: 1682"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_selective_query_bm25s",
            "value": 14482.022247268762,
            "unit": "iter/sec",
            "range": "stddev: 0.000010554670705780268",
            "extra": "mean: 69.0511299406818 usec\nrounds: 6503"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_broad_query_ours",
            "value": 15.67454813446989,
            "unit": "iter/sec",
            "range": "stddev: 0.001999554350617385",
            "extra": "mean: 63.79769237499744 msec\nrounds: 16"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_broad_query_rank_bm25",
            "value": 284.7355525391567,
            "unit": "iter/sec",
            "range": "stddev: 0.00033333713889216335",
            "extra": "mean: 3.5120306933307193 msec\nrounds: 150"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_broad_query_bm25s",
            "value": 8665.669359662563,
            "unit": "iter/sec",
            "range": "stddev: 0.000015408200523269012",
            "extra": "mean: 115.39789466868598 usec\nrounds: 3864"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_selective_query_ours",
            "value": 6131.611453204987,
            "unit": "iter/sec",
            "range": "stddev: 0.00000894269966355651",
            "extra": "mean: 163.08926415702695 usec\nrounds: 3214"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_selective_query_rank_bm25",
            "value": 355.24609729193503,
            "unit": "iter/sec",
            "range": "stddev: 0.0000823680446940436",
            "extra": "mean: 2.8149499955750885 msec\nrounds: 226"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_selective_query_bm25s",
            "value": 2971.214144526358,
            "unit": "iter/sec",
            "range": "stddev: 0.000014107543742358065",
            "extra": "mean: 336.56274888238 usec\nrounds: 2238"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseSmall::test_zerodep",
            "value": 66047.69166330215,
            "unit": "iter/sec",
            "range": "stddev: 0.0000019335311591748634",
            "extra": "mean: 15.140574557817992 usec\nrounds: 15156"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseSmall::test_python_frontmatter",
            "value": 51254.23741476592,
            "unit": "iter/sec",
            "range": "stddev: 0.0000028723554230593795",
            "extra": "mean: 19.510581962378552 usec\nrounds: 4014"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseMedium::test_zerodep",
            "value": 10236.708279426739,
            "unit": "iter/sec",
            "range": "stddev: 0.000010525240276650857",
            "extra": "mean: 97.68765238819529 usec\nrounds: 6303"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseMedium::test_python_frontmatter",
            "value": 12443.268876092683,
            "unit": "iter/sec",
            "range": "stddev: 0.000006027466425407778",
            "extra": "mean: 80.36473453702389 usec\nrounds: 4543"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseLarge::test_zerodep",
            "value": 2157.375362200459,
            "unit": "iter/sec",
            "range": "stddev: 0.000013442371862679273",
            "extra": "mean: 463.5261983246298 usec\nrounds: 1911"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseLarge::test_python_frontmatter",
            "value": 2885.652586524647,
            "unit": "iter/sec",
            "range": "stddev: 0.000014592461249122129",
            "extra": "mean: 346.54206284906803 usec\nrounds: 1798"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeSmall::test_zerodep",
            "value": 38399.54233002999,
            "unit": "iter/sec",
            "range": "stddev: 0.0000030101837369605763",
            "extra": "mean: 26.041977047678504 usec\nrounds: 12940"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeSmall::test_python_frontmatter",
            "value": 19604.409102991438,
            "unit": "iter/sec",
            "range": "stddev: 0.00000565430939259874",
            "extra": "mean: 51.00893348769231 usec\nrounds: 5608"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeMedium::test_zerodep",
            "value": 6892.709431609231,
            "unit": "iter/sec",
            "range": "stddev: 0.000008773896124542168",
            "extra": "mean: 145.08082923300182 usec\nrounds: 4187"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeMedium::test_python_frontmatter",
            "value": 5485.2795194858945,
            "unit": "iter/sec",
            "range": "stddev: 0.000011969711481348461",
            "extra": "mean: 182.30611520299053 usec\nrounds: 2743"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeLarge::test_zerodep",
            "value": 1422.8959913105655,
            "unit": "iter/sec",
            "range": "stddev: 0.00003015763805069263",
            "extra": "mean: 702.792056557096 usec\nrounds: 1220"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeLarge::test_python_frontmatter",
            "value": 1404.7895302426857,
            "unit": "iter/sec",
            "range": "stddev: 0.00003431400802420596",
            "extra": "mean: 711.850407816781 usec\nrounds: 998"
          },
          {
            "name": "config/test_config_benchmark.py::TestEnvLookup::test_zerodep",
            "value": 1184175.2905634937,
            "unit": "iter/sec",
            "range": "stddev: 3.4155335035209197e-7",
            "extra": "mean: 844.4695713285377 nsec\nrounds: 118540"
          },
          {
            "name": "config/test_config_benchmark.py::TestEnvLookup::test_decouple",
            "value": 631239.7318476856,
            "unit": "iter/sec",
            "range": "stddev: 5.694825987441509e-7",
            "extra": "mean: 1.5841841847833718 usec\nrounds: 4338"
          },
          {
            "name": "config/test_config_benchmark.py::TestDotenvLookup::test_zerodep",
            "value": 1399569.6249415793,
            "unit": "iter/sec",
            "range": "stddev: 7.3364243908299e-8",
            "extra": "mean: 714.5053609188909 nsec\nrounds: 67395"
          },
          {
            "name": "config/test_config_benchmark.py::TestDotenvLookup::test_decouple",
            "value": 634822.1817607605,
            "unit": "iter/sec",
            "range": "stddev: 3.7093394748118817e-7",
            "extra": "mean: 1.5752442632460826 usec\nrounds: 116878"
          },
          {
            "name": "config/test_config_benchmark.py::TestCastInt::test_zerodep",
            "value": 847611.2354518644,
            "unit": "iter/sec",
            "range": "stddev: 4.409602051053953e-7",
            "extra": "mean: 1.1797861545179926 usec\nrounds: 132909"
          },
          {
            "name": "config/test_config_benchmark.py::TestCastInt::test_decouple",
            "value": 467044.55431096687,
            "unit": "iter/sec",
            "range": "stddev: 5.355191888502641e-7",
            "extra": "mean: 2.1411233484464987 usec\nrounds: 96815"
          },
          {
            "name": "config/test_config_benchmark.py::TestCastBool::test_zerodep",
            "value": 792560.3884073059,
            "unit": "iter/sec",
            "range": "stddev: 3.549396258372852e-7",
            "extra": "mean: 1.261733509051033 usec\nrounds: 92082"
          },
          {
            "name": "config/test_config_benchmark.py::TestCastBool::test_decouple",
            "value": 417391.9003249151,
            "unit": "iter/sec",
            "range": "stddev: 7.81058021506987e-7",
            "extra": "mean: 2.39582991241938 usec\nrounds: 70787"
          },
          {
            "name": "config/test_config_benchmark.py::TestCsvCast::test_zerodep",
            "value": 383633.49746921146,
            "unit": "iter/sec",
            "range": "stddev: 6.911878266893764e-7",
            "extra": "mean: 2.60665454554123 usec\nrounds: 73341"
          },
          {
            "name": "config/test_config_benchmark.py::TestCsvCast::test_decouple",
            "value": 84353.91411570074,
            "unit": "iter/sec",
            "range": "stddev: 0.0000019130710933413255",
            "extra": "mean: 11.854814450321642 usec\nrounds: 17688"
          },
          {
            "name": "config/test_config_benchmark.py::TestNestedJsonLookup::test_zerodep",
            "value": 489091.0937166923,
            "unit": "iter/sec",
            "range": "stddev: 4.959358478856814e-7",
            "extra": "mean: 2.044608893612881 usec\nrounds: 52533"
          },
          {
            "name": "config/test_config_benchmark.py::TestConfigInit::test_zerodep_env_only",
            "value": 1750780.208075705,
            "unit": "iter/sec",
            "range": "stddev: 1.1383258319682642e-7",
            "extra": "mean: 571.1739231385915 nsec\nrounds: 78654"
          },
          {
            "name": "config/test_config_benchmark.py::TestConfigInit::test_zerodep_with_dotenv",
            "value": 556.0084986122697,
            "unit": "iter/sec",
            "range": "stddev: 0.0003980360142068088",
            "extra": "mean: 1.7985336599995858 msec\nrounds: 350"
          },
          {
            "name": "config/test_config_benchmark.py::TestConfigInit::test_zerodep_with_json",
            "value": 19524.12986939509,
            "unit": "iter/sec",
            "range": "stddev: 0.000005733121338541733",
            "extra": "mean: 51.218671801991185 usec\nrounds: 9802"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestLRUGetSet::test_zerodep",
            "value": 1099.1471831233466,
            "unit": "iter/sec",
            "range": "stddev: 0.00006100419687721556",
            "extra": "mean: 909.7962632796737 usec\nrounds: 1318"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestLRUGetSet::test_cachetools",
            "value": 1008.6946689103119,
            "unit": "iter/sec",
            "range": "stddev: 0.000022821612638598496",
            "extra": "mean: 991.3802767296226 usec\nrounds: 1272"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestEvictionPressure::test_zerodep_lru",
            "value": 626.5931778036303,
            "unit": "iter/sec",
            "range": "stddev: 0.00003051308813232382",
            "extra": "mean: 1.5959318349191995 msec\nrounds: 630"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestEvictionPressure::test_cachetools_lru",
            "value": 584.4544512286387,
            "unit": "iter/sec",
            "range": "stddev: 0.00003850683829728526",
            "extra": "mean: 1.7109973204888806 msec\nrounds: 571"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestEvictionPressure::test_zerodep_lfu",
            "value": 557.7779010651414,
            "unit": "iter/sec",
            "range": "stddev: 0.00004567516226017994",
            "extra": "mean: 1.7928282889845304 msec\nrounds: 699"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestEvictionPressure::test_cachetools_lfu",
            "value": 522.3641398074398,
            "unit": "iter/sec",
            "range": "stddev: 0.0000474045516620192",
            "extra": "mean: 1.9143733725072172 msec\nrounds: 451"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestTTLExpiry::test_zerodep",
            "value": 298.5629543467173,
            "unit": "iter/sec",
            "range": "stddev: 0.00013678962864378374",
            "extra": "mean: 3.3493773605908017 msec\nrounds: 269"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestTTLExpiry::test_cachetools",
            "value": 298.5662812845505,
            "unit": "iter/sec",
            "range": "stddev: 0.00009377483836593216",
            "extra": "mean: 3.3493400383245002 msec\nrounds: 287"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestDecoratorOverhead::test_zerodep_lru",
            "value": 4541.940684580465,
            "unit": "iter/sec",
            "range": "stddev: 0.000009740478381007963",
            "extra": "mean: 220.17020244119922 usec\nrounds: 2623"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestDecoratorOverhead::test_cachetools_lru",
            "value": 3915.320057001768,
            "unit": "iter/sec",
            "range": "stddev: 0.000006741054777320409",
            "extra": "mean: 255.4069617403818 usec\nrounds: 2483"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestDecoratorOverhead::test_zerodep_ttl",
            "value": 3376.171843535811,
            "unit": "iter/sec",
            "range": "stddev: 0.0000152461291752645",
            "extra": "mean: 296.19345410828254 usec\nrounds: 1874"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestDecoratorOverhead::test_cachetools_ttl",
            "value": 3424.266683117794,
            "unit": "iter/sec",
            "range": "stddev: 0.000009464774437290681",
            "extra": "mean: 292.0333293344724 usec\nrounds: 1834"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestKeyFunction::test_zerodep_hashkey",
            "value": 1575.1130468706642,
            "unit": "iter/sec",
            "range": "stddev: 0.000028025837179065153",
            "extra": "mean: 634.8750662606326 usec\nrounds: 1479"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestKeyFunction::test_cachetools_hashkey",
            "value": 1545.7009924454376,
            "unit": "iter/sec",
            "range": "stddev: 0.000014600611321068803",
            "extra": "mean: 646.9556562928192 usec\nrounds: 1478"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestKeyFunction::test_zerodep_typedkey",
            "value": 779.5920289493082,
            "unit": "iter/sec",
            "range": "stddev: 0.0001287287038590109",
            "extra": "mean: 1.282722196823569 msec\nrounds: 630"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestKeyFunction::test_cachetools_typedkey",
            "value": 620.9973301528086,
            "unit": "iter/sec",
            "range": "stddev: 0.00015917181724161916",
            "extra": "mean: 1.6103128813032586 msec\nrounds: 615"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestMixedWorkload::test_zerodep",
            "value": 1294.8415643953124,
            "unit": "iter/sec",
            "range": "stddev: 0.0000710587579869768",
            "extra": "mean: 772.2952579661724 usec\nrounds: 1318"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestMixedWorkload::test_cachetools",
            "value": 1210.0846798002854,
            "unit": "iter/sec",
            "range": "stddev: 0.00007131746274811223",
            "extra": "mean: 826.3884475961153 usec\nrounds: 1269"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestThreadedContention::test_zerodep",
            "value": 86.01288848168336,
            "unit": "iter/sec",
            "range": "stddev: 0.003689259346435875",
            "extra": "mean: 11.626164609190543 msec\nrounds: 87"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestThreadedContention::test_cachetools",
            "value": 79.46030136937854,
            "unit": "iter/sec",
            "range": "stddev: 0.003525222347655666",
            "extra": "mean: 12.584900670731258 msec\nrounds: 82"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestSimpleCommand::test_zerodep",
            "value": 407.2105885844767,
            "unit": "iter/sec",
            "range": "stddev: 0.00008022348708508199",
            "extra": "mean: 2.455731820422808 msec\nrounds: 284"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestSimpleCommand::test_sh",
            "value": 8.278784460847962,
            "unit": "iter/sec",
            "range": "stddev: 0.010005725425200692",
            "extra": "mean: 120.79067944445241 msec\nrounds: 9"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestSimpleCommand::test_subprocess",
            "value": 417.1011231595034,
            "unit": "iter/sec",
            "range": "stddev: 0.00015705849132055573",
            "extra": "mean: 2.3975001371971625 msec\nrounds: 328"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestOutputCapture::test_zerodep",
            "value": 85.23960503495258,
            "unit": "iter/sec",
            "range": "stddev: 0.00020205628236269612",
            "extra": "mean: 11.731635776467394 msec\nrounds: 85"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestOutputCapture::test_sh",
            "value": 8.084136124579736,
            "unit": "iter/sec",
            "range": "stddev: 0.0007825057192502628",
            "extra": "mean: 123.69905511109715 msec\nrounds: 9"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestOutputCapture::test_subprocess",
            "value": 85.37784760472977,
            "unit": "iter/sec",
            "range": "stddev: 0.0002943342511761859",
            "extra": "mean: 11.712640082350845 msec\nrounds: 85"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStdinInput::test_zerodep",
            "value": 84.36545574086966,
            "unit": "iter/sec",
            "range": "stddev: 0.0002658922886151513",
            "extra": "mean: 11.853192651166632 msec\nrounds: 86"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStdinInput::test_sh",
            "value": 8.102569096979263,
            "unit": "iter/sec",
            "range": "stddev: 0.0010053234246994373",
            "extra": "mean: 123.41764544443221 msec\nrounds: 9"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStdinInput::test_subprocess",
            "value": 81.69007584966646,
            "unit": "iter/sec",
            "range": "stddev: 0.0006050584519174804",
            "extra": "mean: 12.241389050002738 msec\nrounds: 80"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStreamingLines::test_zerodep",
            "value": 81.54887626474813,
            "unit": "iter/sec",
            "range": "stddev: 0.00029625442883711455",
            "extra": "mean: 12.262584670737873 msec\nrounds: 82"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStreamingLines::test_sh",
            "value": 8.115082509763306,
            "unit": "iter/sec",
            "range": "stddev: 0.0009301346250278042",
            "extra": "mean: 123.22733611111086 msec\nrounds: 9"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStreamingLines::test_subprocess",
            "value": 84.78977751993312,
            "unit": "iter/sec",
            "range": "stddev: 0.00031521686396035394",
            "extra": "mean: 11.793874559523536 msec\nrounds: 84"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestEnvPassing::test_zerodep",
            "value": 81.52464091009341,
            "unit": "iter/sec",
            "range": "stddev: 0.00044183763922102403",
            "extra": "mean: 12.26623004819874 msec\nrounds: 83"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestEnvPassing::test_sh",
            "value": 8.026441353248266,
            "unit": "iter/sec",
            "range": "stddev: 0.0011330257059785278",
            "extra": "mean: 124.58821487498994 msec\nrounds: 8"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestEnvPassing::test_subprocess",
            "value": 83.4135521633792,
            "unit": "iter/sec",
            "range": "stddev: 0.0003753487170901681",
            "extra": "mean: 11.988459597564376 msec\nrounds: 82"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseSmall::test_zerodep",
            "value": 67188.47038765976,
            "unit": "iter/sec",
            "range": "stddev: 0.000002505163529130073",
            "extra": "mean: 14.883505968066597 usec\nrounds: 8797"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseSmall::test_xmltodict",
            "value": 59014.23920757526,
            "unit": "iter/sec",
            "range": "stddev: 0.0000021128281599324987",
            "extra": "mean: 16.945062978489382 usec\nrounds: 13179"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseMedium::test_zerodep",
            "value": 2670.4882212770813,
            "unit": "iter/sec",
            "range": "stddev: 0.000016198808356584564",
            "extra": "mean: 374.46336292836367 usec\nrounds: 2309"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseMedium::test_xmltodict",
            "value": 2312.190486383904,
            "unit": "iter/sec",
            "range": "stddev: 0.000012894621121626981",
            "extra": "mean: 432.4903185480737 usec\nrounds: 1240"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseLarge::test_zerodep",
            "value": 195.0612759222565,
            "unit": "iter/sec",
            "range": "stddev: 0.00041413784675530137",
            "extra": "mean: 5.126594170329119 msec\nrounds: 182"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseLarge::test_xmltodict",
            "value": 173.36676189249874,
            "unit": "iter/sec",
            "range": "stddev: 0.0005264777659292657",
            "extra": "mean: 5.768118346814829 msec\nrounds: 173"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseSmall::test_zerodep",
            "value": 70494.55360024773,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018081413396515168",
            "extra": "mean: 14.185493047742144 usec\nrounds: 7624"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseSmall::test_xmltodict",
            "value": 51732.95429053241,
            "unit": "iter/sec",
            "range": "stddev: 0.000002007121936829471",
            "extra": "mean: 19.330038535669107 usec\nrounds: 8304"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseMedium::test_zerodep",
            "value": 3740.6454056492253,
            "unit": "iter/sec",
            "range": "stddev: 0.000010898558810722135",
            "extra": "mean: 267.33354583403514 usec\nrounds: 2640"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseMedium::test_xmltodict",
            "value": 2240.9333289767987,
            "unit": "iter/sec",
            "range": "stddev: 0.000014769088145751318",
            "extra": "mean: 446.2426378640171 usec\nrounds: 2002"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseLarge::test_zerodep",
            "value": 255.3423674004526,
            "unit": "iter/sec",
            "range": "stddev: 0.00028362987618536214",
            "extra": "mean: 3.9163105213624942 msec\nrounds: 234"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseLarge::test_xmltodict",
            "value": 157.542579319413,
            "unit": "iter/sec",
            "range": "stddev: 0.00011184204821790506",
            "extra": "mean: 6.3474903376599485 msec\nrounds: 154"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestExtractTags::test_extract_all",
            "value": 1355.9804869648835,
            "unit": "iter/sec",
            "range": "stddev: 0.000021548935522597098",
            "extra": "mean: 737.4737391968808 usec\nrounds: 671"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestExtractTags::test_extract_filtered",
            "value": 2257.9456974770123,
            "unit": "iter/sec",
            "range": "stddev: 0.00001575209313565741",
            "extra": "mean: 442.88044708842284 usec\nrounds: 1975"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestExtractTags::test_extract_first_only",
            "value": 105118.50566410553,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012561179437763302",
            "extra": "mean: 9.513072828445532 usec\nrounds: 39641"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchSuccess::test_zerodep",
            "value": 136548.08689363924,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011228978931450743",
            "extra": "mean: 7.323427392863624 usec\nrounds: 11397"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchSuccess::test_jsonrpcserver",
            "value": 7044.330137176545,
            "unit": "iter/sec",
            "range": "stddev: 0.000014677372776515263",
            "extra": "mean: 141.95813945778704 usec\nrounds: 1219"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchError::test_zerodep",
            "value": 108330.79137752469,
            "unit": "iter/sec",
            "range": "stddev: 0.000001419109653145985",
            "extra": "mean: 9.230985828535811 usec\nrounds: 16935"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchError::test_jsonrpcserver",
            "value": 7600.784872307067,
            "unit": "iter/sec",
            "range": "stddev: 0.000008785918688673017",
            "extra": "mean: 131.56536026212643 usec\nrounds: 3503"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchNotFound::test_zerodep",
            "value": 129345.25996659516,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012613722577794219",
            "extra": "mean: 7.731245816493477 usec\nrounds: 32032"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchNotFound::test_jsonrpcserver",
            "value": 9758.846838473955,
            "unit": "iter/sec",
            "range": "stddev: 0.00001000204116985782",
            "extra": "mean: 102.47112354069648 usec\nrounds: 4112"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchBatch::test_zerodep",
            "value": 7105.593174977201,
            "unit": "iter/sec",
            "range": "stddev: 0.000007212966176768935",
            "extra": "mean: 140.7342040804649 usec\nrounds: 4655"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchBatch::test_jsonrpcserver",
            "value": 364.33772865343593,
            "unit": "iter/sec",
            "range": "stddev: 0.00013323643937834738",
            "extra": "mean: 2.744706137615565 msec\nrounds: 327"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestSerializeToDict::test_request_to_dict",
            "value": 2759923.282499224,
            "unit": "iter/sec",
            "range": "stddev: 5.517725743649784e-8",
            "extra": "mean: 362.3289119451389 nsec\nrounds: 126024"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestSerializeToDict::test_response_to_dict",
            "value": 3374056.3306719973,
            "unit": "iter/sec",
            "range": "stddev: 1.2246798169924406e-7",
            "extra": "mean: 296.3791656083093 nsec\nrounds: 163079"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDeserializeFromDict::test_request_from_dict",
            "value": 1290527.0989200915,
            "unit": "iter/sec",
            "range": "stddev: 1.2682468374011189e-7",
            "extra": "mean: 774.8771806781866 nsec\nrounds: 179824"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDeserializeFromDict::test_response_from_dict",
            "value": 1093954.5052896363,
            "unit": "iter/sec",
            "range": "stddev: 3.171206903586183e-7",
            "extra": "mean: 914.1147965154539 nsec\nrounds: 150083"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestJsonRoundTrip::test_json_round_trip",
            "value": 155940.91283119534,
            "unit": "iter/sec",
            "range": "stddev: 0.000001320035256212869",
            "extra": "mean: 6.4126853039682485 usec\nrounds: 26184"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestIdGeneration::test_next_id",
            "value": 9446383.010854274,
            "unit": "iter/sec",
            "range": "stddev: 1.3831838001711462e-8",
            "extra": "mean: 105.86062399237461 nsec\nrounds: 58855"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeSmall::test_zerodep",
            "value": 255075.18254656377,
            "unit": "iter/sec",
            "range": "stddev: 6.889409180034782e-7",
            "extra": "mean: 3.9204127583735073 usec\nrounds: 22025"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeSmall::test_a2a_protocol",
            "value": 195146.15963273478,
            "unit": "iter/sec",
            "range": "stddev: 0.00003712217813429834",
            "extra": "mean: 5.124364229775265 usec\nrounds: 17629"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeMedium::test_zerodep",
            "value": 12086.84206068295,
            "unit": "iter/sec",
            "range": "stddev: 0.000005142871489266125",
            "extra": "mean: 82.73459642968947 usec\nrounds: 5434"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeMedium::test_a2a_protocol",
            "value": 9541.9323061919,
            "unit": "iter/sec",
            "range": "stddev: 0.000012419198327704583",
            "extra": "mean: 104.80057580696578 usec\nrounds: 6200"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeLarge::test_zerodep",
            "value": 646.8090577586844,
            "unit": "iter/sec",
            "range": "stddev: 0.00020158161724148765",
            "extra": "mean: 1.5460513238098257 msec\nrounds: 525"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeLarge::test_a2a_protocol",
            "value": 516.9678287286359,
            "unit": "iter/sec",
            "range": "stddev: 0.00003534603901025061",
            "extra": "mean: 1.9343563456535995 msec\nrounds: 460"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeSmall::test_zerodep",
            "value": 533914.1764472133,
            "unit": "iter/sec",
            "range": "stddev: 4.449324323144226e-7",
            "extra": "mean: 1.872960194940371 usec\nrounds: 46275"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeSmall::test_a2a_protocol",
            "value": 887332.8299146666,
            "unit": "iter/sec",
            "range": "stddev: 3.9435069597503504e-7",
            "extra": "mean: 1.126972840727834 usec\nrounds: 71246"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeMedium::test_zerodep",
            "value": 26313.342175680555,
            "unit": "iter/sec",
            "range": "stddev: 0.0000030437268199623715",
            "extra": "mean: 38.003534226990936 usec\nrounds: 10211"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeMedium::test_a2a_protocol",
            "value": 27514.946811499256,
            "unit": "iter/sec",
            "range": "stddev: 0.000006915178995121289",
            "extra": "mean: 36.343882721302315 usec\nrounds: 12935"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeLarge::test_zerodep",
            "value": 1493.8441173643225,
            "unit": "iter/sec",
            "range": "stddev: 0.00003809970624408984",
            "extra": "mean: 669.4138888897987 usec\nrounds: 612"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeLarge::test_a2a_protocol",
            "value": 1677.3072245571477,
            "unit": "iter/sec",
            "range": "stddev: 0.00005445798249179139",
            "extra": "mean: 596.1936998536602 usec\nrounds: 1376"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripSmall::test_zerodep",
            "value": 89634.09757294705,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017397112623557748",
            "extra": "mean: 11.156468655091535 usec\nrounds: 17770"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripSmall::test_a2a_protocol",
            "value": 80721.22818328116,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018119275951898815",
            "extra": "mean: 12.38831497619753 usec\nrounds: 14255"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripMedium::test_zerodep",
            "value": 5877.665075053968,
            "unit": "iter/sec",
            "range": "stddev: 0.000009842274975397854",
            "extra": "mean: 170.13558738557728 usec\nrounds: 3393"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripMedium::test_a2a_protocol",
            "value": 5801.196191312162,
            "unit": "iter/sec",
            "range": "stddev: 0.000010958277906200384",
            "extra": "mean: 172.37824183529497 usec\nrounds: 3858"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripLarge::test_zerodep",
            "value": 337.275056207973,
            "unit": "iter/sec",
            "range": "stddev: 0.00008775340726119398",
            "extra": "mean: 2.964939095239147 msec\nrounds: 273"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripLarge::test_a2a_protocol",
            "value": 327.9393569768295,
            "unit": "iter/sec",
            "range": "stddev: 0.0000692569909153532",
            "extra": "mean: 3.049344272729835 msec\nrounds: 308"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeSmall::test_zerodep",
            "value": 246176.1802607563,
            "unit": "iter/sec",
            "range": "stddev: 7.014827035095146e-7",
            "extra": "mean: 4.062131433434273 usec\nrounds: 35866"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeSmall::test_acp_ref",
            "value": 783446.1691077382,
            "unit": "iter/sec",
            "range": "stddev: 3.725623913846871e-7",
            "extra": "mean: 1.2764118830766555 usec\nrounds: 18294"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeMedium::test_zerodep",
            "value": 15585.106801147576,
            "unit": "iter/sec",
            "range": "stddev: 0.000004424228282555353",
            "extra": "mean: 64.16382080399777 usec\nrounds: 6691"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeMedium::test_acp_ref",
            "value": 66200.83720017153,
            "unit": "iter/sec",
            "range": "stddev: 0.000001942172176211326",
            "extra": "mean: 15.105549148514529 usec\nrounds: 6989"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeLarge::test_zerodep",
            "value": 1869.76008185015,
            "unit": "iter/sec",
            "range": "stddev: 0.00002154641205692349",
            "extra": "mean: 534.8279759029233 usec\nrounds: 1411"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeLarge::test_acp_ref",
            "value": 13192.911812280805,
            "unit": "iter/sec",
            "range": "stddev: 0.000005055255983677803",
            "extra": "mean: 75.79827821399792 usec\nrounds: 5485"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeSmall::test_zerodep",
            "value": 573509.8159970498,
            "unit": "iter/sec",
            "range": "stddev: 3.921685640578892e-7",
            "extra": "mean: 1.74364931882028 usec\nrounds: 21789"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeSmall::test_acp_ref",
            "value": 595911.5799826552,
            "unit": "iter/sec",
            "range": "stddev: 4.270563447575263e-7",
            "extra": "mean: 1.678101304943774 usec\nrounds: 24836"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeMedium::test_zerodep",
            "value": 162119.08774105433,
            "unit": "iter/sec",
            "range": "stddev: 9.718017053095114e-7",
            "extra": "mean: 6.168305126397305 usec\nrounds: 41763"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeMedium::test_acp_ref",
            "value": 24640.770034756057,
            "unit": "iter/sec",
            "range": "stddev: 0.000007251342823867815",
            "extra": "mean: 40.58314730381761 usec\nrounds: 4338"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeLarge::test_zerodep",
            "value": 6366.258268053701,
            "unit": "iter/sec",
            "range": "stddev: 0.000007460201048858979",
            "extra": "mean: 157.07813882105054 usec\nrounds: 4956"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeLarge::test_acp_ref",
            "value": 5618.025504072786,
            "unit": "iter/sec",
            "range": "stddev: 0.000009141629574372738",
            "extra": "mean: 177.99847994193874 usec\nrounds: 2767"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripSmall::test_zerodep",
            "value": 96298.70328442923,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016314971853533934",
            "extra": "mean: 10.38435582093339 usec\nrounds: 20263"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripSmall::test_acp_ref",
            "value": 141691.64291370366,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011960550268107096",
            "extra": "mean: 7.057579257578679 usec\nrounds: 21424"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripMedium::test_zerodep",
            "value": 10996.551948073595,
            "unit": "iter/sec",
            "range": "stddev: 0.000007211688121880588",
            "extra": "mean: 90.93759614123249 usec\nrounds: 6116"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripMedium::test_acp_ref",
            "value": 14843.589280251847,
            "unit": "iter/sec",
            "range": "stddev: 0.000005737833417897641",
            "extra": "mean: 67.3691504877743 usec\nrounds: 4718"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripLarge::test_zerodep",
            "value": 1043.0922197694345,
            "unit": "iter/sec",
            "range": "stddev: 0.00007875741912227843",
            "extra": "mean: 958.6880057652432 usec\nrounds: 867"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripLarge::test_acp_ref",
            "value": 2002.2305348760676,
            "unit": "iter/sec",
            "range": "stddev: 0.000026854193004891248",
            "extra": "mean: 499.4429874988881 usec\nrounds: 640"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_parse_zerodep",
            "value": 389656.11972601677,
            "unit": "iter/sec",
            "range": "stddev: 5.044080331984357e-7",
            "extra": "mean: 2.566365442183075 usec\nrounds: 27635"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_parse_reference",
            "value": 186949.1456722603,
            "unit": "iter/sec",
            "range": "stddev: 8.683451719001565e-7",
            "extra": "mean: 5.349048247340459 usec\nrounds: 14094"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_list_parse_zerodep",
            "value": 7875.852824044218,
            "unit": "iter/sec",
            "range": "stddev: 0.000023680759291825652",
            "extra": "mean: 126.97037671236016 usec\nrounds: 1460"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_list_parse_reference",
            "value": 4223.165039116639,
            "unit": "iter/sec",
            "range": "stddev: 0.00001096124075369951",
            "extra": "mean: 236.78923052677348 usec\nrounds: 2221"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_call_result_parse_zerodep",
            "value": 95127.42360394853,
            "unit": "iter/sec",
            "range": "stddev: 0.000001121084872984618",
            "extra": "mean: 10.512215742995192 usec\nrounds: 21178"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_call_result_parse_reference",
            "value": 71472.31614365675,
            "unit": "iter/sec",
            "range": "stddev: 0.000001557851150290329",
            "extra": "mean: 13.991431283548113 usec\nrounds: 11642"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_initialize_parse_zerodep",
            "value": 144756.95910946364,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010151489299525713",
            "extra": "mean: 6.908130746541938 usec\nrounds: 19381"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_initialize_parse_reference",
            "value": 168053.4020493552,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018862926639251946",
            "extra": "mean: 5.950489474210777 usec\nrounds: 17386"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_round_trip_zerodep",
            "value": 300504.7012177896,
            "unit": "iter/sec",
            "range": "stddev: 7.051881230561024e-7",
            "extra": "mean: 3.327734960376722 usec\nrounds: 48057"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_round_trip_reference",
            "value": 88330.42820586862,
            "unit": "iter/sec",
            "range": "stddev: 0.00000142363333370865",
            "extra": "mean: 11.321127048873068 usec\nrounds: 12507"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_json_serialize_zerodep",
            "value": 147406.55360254957,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010461381142798184",
            "extra": "mean: 6.783958891653402 usec\nrounds: 31940"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_round_trip_zerodep",
            "value": 4146.1658315221375,
            "unit": "iter/sec",
            "range": "stddev: 0.00003074859535030676",
            "extra": "mean: 241.186686841438 usec\nrounds: 2280"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_transport_ping_zerodep",
            "value": 5207.5972079255625,
            "unit": "iter/sec",
            "range": "stddev: 0.00002729021249557873",
            "extra": "mean: 192.02714036294455 usec\nrounds: 57"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_throughput_zerodep",
            "value": 1500.3800238109616,
            "unit": "iter/sec",
            "range": "stddev: 0.00009143169099698306",
            "extra": "mean: 666.4978099748373 usec\nrounds: 1263"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_round_trip_sdk",
            "value": 2322.4000865445555,
            "unit": "iter/sec",
            "range": "stddev: 0.000033488841536753356",
            "extra": "mean: 430.58902976871497 usec\nrounds: 1075"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_start_initialize_shutdown_zerodep",
            "value": 44.7752776277282,
            "unit": "iter/sec",
            "range": "stddev: 0.00021559416016380198",
            "extra": "mean: 22.33375320001869 msec\nrounds: 5"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_start_initialize_shutdown_sdk",
            "value": 32.001595676347115,
            "unit": "iter/sec",
            "range": "stddev: 0.0004252996536069634",
            "extra": "mean: 31.248441800016735 msec\nrounds: 5"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_tools_list_encode_parse_zerodep",
            "value": 2053.521391286811,
            "unit": "iter/sec",
            "range": "stddev: 0.000025577777692502196",
            "extra": "mean: 486.9683872021239 usec\nrounds: 1516"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_tools_list_encode_parse_sdk",
            "value": 1064.969514971885,
            "unit": "iter/sec",
            "range": "stddev: 0.00004503809924604963",
            "extra": "mean: 938.9940143276306 usec\nrounds: 698"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteSmall::test_zerodep_json",
            "value": 2394.4758530653185,
            "unit": "iter/sec",
            "range": "stddev: 0.000033570296562948175",
            "extra": "mean: 417.62793252637624 usec\nrounds: 1571"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteSmall::test_zerodep_sqlite",
            "value": 200.8897852210584,
            "unit": "iter/sec",
            "range": "stddev: 0.0012961278324333668",
            "extra": "mean: 4.9778538958544045 msec\nrounds: 48"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteSmall::test_zerodep_sqlite_batched",
            "value": 322.3633830975708,
            "unit": "iter/sec",
            "range": "stddev: 0.0014872339840712046",
            "extra": "mean: 3.1020892955988324 msec\nrounds: 318"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteSmall::test_shelve",
            "value": 1411.8205807859028,
            "unit": "iter/sec",
            "range": "stddev: 0.0009313071889268041",
            "extra": "mean: 708.3052999860229 usec\nrounds: 10"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteLarge::test_zerodep_json",
            "value": 72.25052205515055,
            "unit": "iter/sec",
            "range": "stddev: 0.0008925177264243106",
            "extra": "mean: 13.84073044118181 msec\nrounds: 68"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteLarge::test_zerodep_sqlite",
            "value": 13.021386546628856,
            "unit": "iter/sec",
            "range": "stddev: 0.0014797359679077106",
            "extra": "mean: 76.79673715383964 msec\nrounds: 13"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteLarge::test_zerodep_sqlite_batched",
            "value": 43.5695055859797,
            "unit": "iter/sec",
            "range": "stddev: 0.00389525124554517",
            "extra": "mean: 22.95183263043021 msec\nrounds: 46"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteLarge::test_shelve",
            "value": 15.707060779399171,
            "unit": "iter/sec",
            "range": "stddev: 0.47930325011016867",
            "extra": "mean: 63.665635095241036 msec\nrounds: 84"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestReadSmall::test_zerodep_json",
            "value": 1942.4355136695362,
            "unit": "iter/sec",
            "range": "stddev: 0.00025571765206910816",
            "extra": "mean: 514.8176055074581 usec\nrounds: 2360"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestReadSmall::test_zerodep_sqlite",
            "value": 1128.327384391355,
            "unit": "iter/sec",
            "range": "stddev: 0.0008757696478515096",
            "extra": "mean: 886.2675973599829 usec\nrounds: 909"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestReadSmall::test_shelve",
            "value": 5125.683759568625,
            "unit": "iter/sec",
            "range": "stddev: 0.00041223497437503317",
            "extra": "mean: 195.0959222041743 usec\nrounds: 3702"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestIterateSmall::test_zerodep_json",
            "value": 1926.9548543279373,
            "unit": "iter/sec",
            "range": "stddev: 0.00022256290141114613",
            "extra": "mean: 518.9535176467688 usec\nrounds: 2040"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestIterateSmall::test_zerodep_sqlite",
            "value": 1133.209845868796,
            "unit": "iter/sec",
            "range": "stddev: 0.000030300163442470178",
            "extra": "mean: 882.4490924126518 usec\nrounds: 1028"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestIterateSmall::test_shelve",
            "value": 3584.1055700406932,
            "unit": "iter/sec",
            "range": "stddev: 0.0005738848451547228",
            "extra": "mean: 279.009638655439 usec\nrounds: 119"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_encode_small",
            "value": 490311.32519807335,
            "unit": "iter/sec",
            "range": "stddev: 4.4317236904034167e-7",
            "extra": "mean: 2.03952050178736 usec\nrounds: 36217"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_encode_medium",
            "value": 48117.67355862555,
            "unit": "iter/sec",
            "range": "stddev: 0.0000019488298906743717",
            "extra": "mean: 20.78238464254971 usec\nrounds: 19860"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_encode_large",
            "value": 7801.773635251855,
            "unit": "iter/sec",
            "range": "stddev: 0.000006301516057211642",
            "extra": "mean: 128.175982379386 usec\nrounds: 5789"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_decode_small",
            "value": 200662.38301591133,
            "unit": "iter/sec",
            "range": "stddev: 7.310424841374501e-7",
            "extra": "mean: 4.983495087470908 usec\nrounds: 21273"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_decode_medium",
            "value": 22204.13954193513,
            "unit": "iter/sec",
            "range": "stddev: 0.000003194443625022941",
            "extra": "mean: 45.036647248202634 usec\nrounds: 13321"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_decode_large",
            "value": 2591.320588140228,
            "unit": "iter/sec",
            "range": "stddev: 0.00001783384662668243",
            "extra": "mean: 385.90362171964705 usec\nrounds: 838"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_roundtrip_small",
            "value": 136023.0386258361,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012219665945666107",
            "extra": "mean: 7.351695786996342 usec\nrounds: 30311"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_roundtrip_medium",
            "value": 15211.848439445981,
            "unit": "iter/sec",
            "range": "stddev: 0.000005190516956933772",
            "extra": "mean: 65.73823056288748 usec\nrounds: 9685"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_roundtrip_large",
            "value": 1927.4526168115697,
            "unit": "iter/sec",
            "range": "stddev: 0.000020450281686541482",
            "extra": "mean: 518.8194984809638 usec\nrounds: 1645"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_to_dict_large",
            "value": 9497.889397171843,
            "unit": "iter/sec",
            "range": "stddev: 0.000006870559304384729",
            "extra": "mean: 105.28654927249067 usec\nrounds: 6596"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_from_dict_large",
            "value": 5891.542723158603,
            "unit": "iter/sec",
            "range": "stddev: 0.00000974362225269623",
            "extra": "mean: 169.7348295666564 usec\nrounds: 4248"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_zerodep_small",
            "value": 490243.8403770719,
            "unit": "iter/sec",
            "range": "stddev: 8.775227352982966e-7",
            "extra": "mean: 2.0398012532515417 usec\nrounds: 60021"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_google_small",
            "value": 5564846.133853729,
            "unit": "iter/sec",
            "range": "stddev: 6.630628887041876e-8",
            "extra": "mean: 179.69948781090324 nsec\nrounds: 194970"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_zerodep_medium",
            "value": 56261.00927421511,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018181680022420663",
            "extra": "mean: 17.77429898432889 usec\nrounds: 22446"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_google_medium",
            "value": 3137794.0897580534,
            "unit": "iter/sec",
            "range": "stddev: 4.552043128937194e-8",
            "extra": "mean: 318.69522709092337 nsec\nrounds: 152161"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_zerodep_large",
            "value": 7974.756978016376,
            "unit": "iter/sec",
            "range": "stddev: 0.000014073607071414103",
            "extra": "mean: 125.39567070904496 usec\nrounds: 5773"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_google_large",
            "value": 418088.5465805245,
            "unit": "iter/sec",
            "range": "stddev: 5.211761276800795e-7",
            "extra": "mean: 2.391837825213895 usec\nrounds: 137099"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_zerodep_small",
            "value": 203378.75481447665,
            "unit": "iter/sec",
            "range": "stddev: 7.902986077861279e-7",
            "extra": "mean: 4.91693442076684 usec\nrounds: 44069"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_google_small",
            "value": 1295808.7298481006,
            "unit": "iter/sec",
            "range": "stddev: 0.000026033615642811595",
            "extra": "mean: 771.7188323906597 nsec\nrounds: 151447"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_zerodep_medium",
            "value": 22225.69023814254,
            "unit": "iter/sec",
            "range": "stddev: 0.0000031678366554532504",
            "extra": "mean: 44.992978363562976 usec\nrounds: 13773"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_google_medium",
            "value": 724795.5072473153,
            "unit": "iter/sec",
            "range": "stddev: 0.00003902375928935605",
            "extra": "mean: 1.379699501446798 usec\nrounds: 134157"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_zerodep_large",
            "value": 2609.4031981414832,
            "unit": "iter/sec",
            "range": "stddev: 0.000016886032239166612",
            "extra": "mean: 383.22939157591213 usec\nrounds: 2255"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_google_large",
            "value": 223609.29286895666,
            "unit": "iter/sec",
            "range": "stddev: 0.000002621260813469565",
            "extra": "mean: 4.472086053176856 usec\nrounds: 75558"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_zerodep_small",
            "value": 137615.7699592531,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012681071421950516",
            "extra": "mean: 7.2666090542972785 usec\nrounds: 24011"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_google_small",
            "value": 1000410.2460011236,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013996647226977382",
            "extra": "mean: 999.589922231641 nsec\nrounds: 98435"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_zerodep_medium",
            "value": 14893.387351560932,
            "unit": "iter/sec",
            "range": "stddev: 0.000009155169113232391",
            "extra": "mean: 67.1438925473991 usec\nrounds: 8534"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_google_medium",
            "value": 562033.3349773431,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016971223126965165",
            "extra": "mean: 1.7792538943269482 usec\nrounds: 88013"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_zerodep_large",
            "value": 1921.5292419072423,
            "unit": "iter/sec",
            "range": "stddev: 0.000015443366588125122",
            "extra": "mean: 520.4188300602884 usec\nrounds: 153"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_google_large",
            "value": 145707.57764309214,
            "unit": "iter/sec",
            "range": "stddev: 0.000002558342128465926",
            "extra": "mean: 6.863061044426121 usec\nrounds: 58269"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[10items]",
            "value": 185173.2226609988,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010221863685295752",
            "extra": "mean: 5.4003488497401415 usec\nrounds: 30506"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[50items]",
            "value": 97574.43201906717,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012827821536887195",
            "extra": "mean: 10.24858643096778 usec\nrounds: 40460"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[100items]",
            "value": 60041.34947660468,
            "unit": "iter/sec",
            "range": "stddev: 0.00007274208010245753",
            "extra": "mean: 16.65518861113629 usec\nrounds: 33699"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[500items]",
            "value": 11315.168758398238,
            "unit": "iter/sec",
            "range": "stddev: 0.000004744637817947839",
            "extra": "mean: 88.37694084392594 usec\nrounds: 7607"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[1Kitems]",
            "value": 5577.639609679096,
            "unit": "iter/sec",
            "range": "stddev: 0.0000070508126361511615",
            "extra": "mean: 179.2873096828739 usec\nrounds: 3707"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[5Kitems]",
            "value": 1118.690461697974,
            "unit": "iter/sec",
            "range": "stddev: 0.000022316572703058098",
            "extra": "mean: 893.9023208280306 usec\nrounds: 1013"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[10Kitems]",
            "value": 563.6956814563614,
            "unit": "iter/sec",
            "range": "stddev: 0.00015535401071077855",
            "extra": "mean: 1.774006849611487 msec\nrounds: 512"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[50Kitems]",
            "value": 82.83305352889846,
            "unit": "iter/sec",
            "range": "stddev: 0.0003609480501115859",
            "extra": "mean: 12.072475387510906 msec\nrounds: 80"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[10items]",
            "value": 89642.69851721819,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018856438624369787",
            "extra": "mean: 11.15539822585689 usec\nrounds: 19951"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[50items]",
            "value": 41447.73020059619,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018872774533549252",
            "extra": "mean: 24.1267735328391 usec\nrounds: 22851"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[100items]",
            "value": 24166.678584729845,
            "unit": "iter/sec",
            "range": "stddev: 0.0000047110358876466425",
            "extra": "mean: 41.37928993816586 usec\nrounds: 16807"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[500items]",
            "value": 4097.0154689484025,
            "unit": "iter/sec",
            "range": "stddev: 0.000008260223064688703",
            "extra": "mean: 244.0801133359338 usec\nrounds: 3247"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[1Kitems]",
            "value": 1968.9787268936996,
            "unit": "iter/sec",
            "range": "stddev: 0.00001667412454954965",
            "extra": "mean: 507.87750336826656 usec\nrounds: 1782"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[5Kitems]",
            "value": 382.3486271527503,
            "unit": "iter/sec",
            "range": "stddev: 0.000053340821710551924",
            "extra": "mean: 2.6154141246608815 msec\nrounds: 369"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[10Kitems]",
            "value": 188.39965099347972,
            "unit": "iter/sec",
            "range": "stddev: 0.00008718899759519678",
            "extra": "mean: 5.307865459021517 msec\nrounds: 183"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[50Kitems]",
            "value": 29.97914775233424,
            "unit": "iter/sec",
            "range": "stddev: 0.004441147294194577",
            "extra": "mean: 33.3565186129128 msec\nrounds: 31"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[10items]",
            "value": 54434.57414255106,
            "unit": "iter/sec",
            "range": "stddev: 0.0000025840841849265433",
            "extra": "mean: 18.37067738201167 usec\nrounds: 14683"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[50items]",
            "value": 27474.488816431407,
            "unit": "iter/sec",
            "range": "stddev: 0.0000028854035276837116",
            "extra": "mean: 36.39740148329673 usec\nrounds: 16053"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[100items]",
            "value": 16427.157154528988,
            "unit": "iter/sec",
            "range": "stddev: 0.0000043591836097031626",
            "extra": "mean: 60.87480570089382 usec\nrounds: 11436"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[500items]",
            "value": 2869.7560807232894,
            "unit": "iter/sec",
            "range": "stddev: 0.000031567622454376174",
            "extra": "mean: 348.4616712609112 usec\nrounds: 2540"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[1Kitems]",
            "value": 1399.5899387930874,
            "unit": "iter/sec",
            "range": "stddev: 0.000021484400713952166",
            "extra": "mean: 714.4949904843794 usec\nrounds: 1261"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[5Kitems]",
            "value": 272.7057540379877,
            "unit": "iter/sec",
            "range": "stddev: 0.00027593520096194754",
            "extra": "mean: 3.666955996317925 msec\nrounds: 272"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[10Kitems]",
            "value": 137.98999834695087,
            "unit": "iter/sec",
            "range": "stddev: 0.0001191586217383813",
            "extra": "mean: 7.246902036230778 msec\nrounds: 138"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[50Kitems]",
            "value": 22.340410803237557,
            "unit": "iter/sec",
            "range": "stddev: 0.00027515963157416517",
            "extra": "mean: 44.76193427271627 msec\nrounds: 22"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[10items]",
            "value": 4647062.919601866,
            "unit": "iter/sec",
            "range": "stddev: 3.3517351245721576e-8",
            "extra": "mean: 215.18968374236567 nsec\nrounds: 198847"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[50items]",
            "value": 3844574.282475622,
            "unit": "iter/sec",
            "range": "stddev: 4.592252811340447e-8",
            "extra": "mean: 260.10682237516136 nsec\nrounds: 197629"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[100items]",
            "value": 3403497.953164263,
            "unit": "iter/sec",
            "range": "stddev: 4.5295996793540775e-8",
            "extra": "mean: 293.8153669433798 nsec\nrounds: 198808"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[500items]",
            "value": 304149.5170644684,
            "unit": "iter/sec",
            "range": "stddev: 5.630070920818973e-7",
            "extra": "mean: 3.2878566096425437 usec\nrounds: 159439"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[1Kitems]",
            "value": 141872.58165637666,
            "unit": "iter/sec",
            "range": "stddev: 9.60533285040582e-7",
            "extra": "mean: 7.0485782969824005 usec\nrounds: 94697"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[5Kitems]",
            "value": 27392.456508020932,
            "unit": "iter/sec",
            "range": "stddev: 0.000002520486155590509",
            "extra": "mean: 36.506400939513576 usec\nrounds: 23420"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[10Kitems]",
            "value": 13573.415547104214,
            "unit": "iter/sec",
            "range": "stddev: 0.000005157141714561891",
            "extra": "mean: 73.67342409356519 usec\nrounds: 13016"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[50Kitems]",
            "value": 2485.5339329576877,
            "unit": "iter/sec",
            "range": "stddev: 0.00001620217895116184",
            "extra": "mean: 402.3280417700994 usec\nrounds: 2035"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[10items]",
            "value": 1486067.308696639,
            "unit": "iter/sec",
            "range": "stddev: 0.0000019244257650115763",
            "extra": "mean: 672.9170301694166 nsec\nrounds: 182482"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[50items]",
            "value": 1124825.542925332,
            "unit": "iter/sec",
            "range": "stddev: 5.591224696009778e-7",
            "extra": "mean: 889.0267528947659 nsec\nrounds: 185874"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[100items]",
            "value": 909621.911321463,
            "unit": "iter/sec",
            "range": "stddev: 6.490958636119367e-7",
            "extra": "mean: 1.099357862375192 usec\nrounds: 178572"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[500items]",
            "value": 273501.7398528329,
            "unit": "iter/sec",
            "range": "stddev: 0.000002425185069398361",
            "extra": "mean: 3.6562838705819005 usec\nrounds: 131338"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[1Kitems]",
            "value": 146310.6204896145,
            "unit": "iter/sec",
            "range": "stddev: 0.000024476062781546693",
            "extra": "mean: 6.834773830181266 usec\nrounds: 98824"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[5Kitems]",
            "value": 33155.040562447546,
            "unit": "iter/sec",
            "range": "stddev: 0.000005536260218288463",
            "extra": "mean: 30.16132639368965 usec\nrounds: 19020"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[10Kitems]",
            "value": 16576.55008324937,
            "unit": "iter/sec",
            "range": "stddev: 0.000009891011315221452",
            "extra": "mean: 60.32618337216629 usec\nrounds: 10176"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[50Kitems]",
            "value": 3085.4841206935093,
            "unit": "iter/sec",
            "range": "stddev: 0.000023247242373384478",
            "extra": "mean: 324.098248729679 usec\nrounds: 2951"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParseSimple::test_zerodep",
            "value": 69431.72001302896,
            "unit": "iter/sec",
            "range": "stddev: 0.00011796314609998466",
            "extra": "mean: 14.402639021651035 usec\nrounds: 22572"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParseSimple::test_packaging",
            "value": 169019.71803336454,
            "unit": "iter/sec",
            "range": "stddev: 9.912707678226296e-7",
            "extra": "mean: 5.916469460696885 usec\nrounds: 50411"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParsePrerelease::test_zerodep",
            "value": 49728.94245007703,
            "unit": "iter/sec",
            "range": "stddev: 0.00000212507884904704",
            "extra": "mean: 20.10901400133135 usec\nrounds: 19641"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParsePrerelease::test_packaging",
            "value": 48718.72875000028,
            "unit": "iter/sec",
            "range": "stddev: 0.0000019353384435715255",
            "extra": "mean: 20.5259871441123 usec\nrounds: 20458"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParseComplex::test_zerodep",
            "value": 42491.070268785916,
            "unit": "iter/sec",
            "range": "stddev: 0.0000038034608555902444",
            "extra": "mean: 23.534356599499528 usec\nrounds: 14069"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParseComplex::test_packaging",
            "value": 45206.512499828634,
            "unit": "iter/sec",
            "range": "stddev: 0.0000021181426274518208",
            "extra": "mean: 22.12070661287554 usec\nrounds: 16105"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestSort::test_zerodep",
            "value": 589567.0893903156,
            "unit": "iter/sec",
            "range": "stddev: 4.194276404200362e-7",
            "extra": "mean: 1.696159806060617 usec\nrounds: 99020"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestSort::test_packaging",
            "value": 532226.9069712921,
            "unit": "iter/sec",
            "range": "stddev: 4.927079510796956e-7",
            "extra": "mean: 1.8788978664957636 usec\nrounds: 30979"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestCompare::test_zerodep",
            "value": 314946.4004063288,
            "unit": "iter/sec",
            "range": "stddev: 6.09832776663728e-7",
            "extra": "mean: 3.1751434488847874 usec\nrounds: 75330"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestCompare::test_packaging",
            "value": 266579.46149554924,
            "unit": "iter/sec",
            "range": "stddev: 8.860122615839363e-7",
            "extra": "mean: 3.751226723881336 usec\nrounds: 53263"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestPropertyAccess::test_zerodep",
            "value": 844009.5496447042,
            "unit": "iter/sec",
            "range": "stddev: 2.942751932623208e-7",
            "extra": "mean: 1.1848207172785685 usec\nrounds: 28324"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestPropertyAccess::test_packaging",
            "value": 113002.2780980681,
            "unit": "iter/sec",
            "range": "stddev: 0.000001205482640394101",
            "extra": "mean: 8.849379117225922 usec\nrounds: 27535"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSmall::test_zerodep",
            "value": 3540.6821635176684,
            "unit": "iter/sec",
            "range": "stddev: 0.00008418585605513933",
            "extra": "mean: 282.43145072544434 usec\nrounds: 1786"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSmall::test_readability_lxml",
            "value": 1319.8374325365048,
            "unit": "iter/sec",
            "range": "stddev: 0.000054143015290143134",
            "extra": "mean: 757.6690699536903 usec\nrounds: 629"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSmall::test_mozilla_js",
            "value": 55.81500585152939,
            "unit": "iter/sec",
            "range": "stddev: 0.003540466646302807",
            "extra": "mean: 17.91632885715444 msec\nrounds: 7"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestMedium::test_zerodep",
            "value": 334.7492787365357,
            "unit": "iter/sec",
            "range": "stddev: 0.000201979402372098",
            "extra": "mean: 2.9873103947359048 msec\nrounds: 304"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestMedium::test_readability_lxml",
            "value": 245.61340189250234,
            "unit": "iter/sec",
            "range": "stddev: 0.000141646730042177",
            "extra": "mean: 4.071439067635528 msec\nrounds: 207"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestMedium::test_mozilla_js",
            "value": 35.40584877839496,
            "unit": "iter/sec",
            "range": "stddev: 0.00607927979381354",
            "extra": "mean: 28.243921117637804 msec\nrounds: 17"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestLarge::test_zerodep",
            "value": 28.135115874815035,
            "unit": "iter/sec",
            "range": "stddev: 0.001404886565669218",
            "extra": "mean: 35.54277168963585 msec\nrounds: 29"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestLarge::test_readability_lxml",
            "value": 27.913353885270507,
            "unit": "iter/sec",
            "range": "stddev: 0.0004869040532542349",
            "extra": "mean: 35.82514677778245 msec\nrounds: 27"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestLarge::test_mozilla_js",
            "value": 1.4253162379995161,
            "unit": "iter/sec",
            "range": "stddev: 0.04496786856999042",
            "extra": "mean: 701.5986862000091 msec\nrounds: 5"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestIsProbablyReadable::test_zerodep",
            "value": 590.3302105803778,
            "unit": "iter/sec",
            "range": "stddev: 0.00029577546287332037",
            "extra": "mean: 1.6939671764669797 msec\nrounds: 170"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticSmall::test_zerodep",
            "value": 2202.3980406032215,
            "unit": "iter/sec",
            "range": "stddev: 0.00006662009746297429",
            "extra": "mean: 454.0505310866091 usec\nrounds: 1898"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticSmall::test_readability_lxml",
            "value": 1107.4299718681382,
            "unit": "iter/sec",
            "range": "stddev: 0.00011027989832582928",
            "extra": "mean: 902.9916341464796 usec\nrounds: 820"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticSmall::test_mozilla_js",
            "value": 70.80791852739056,
            "unit": "iter/sec",
            "range": "stddev: 0.03607148853566015",
            "extra": "mean: 14.122714250005401 msec\nrounds: 100"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticMedium::test_zerodep",
            "value": 916.826269020016,
            "unit": "iter/sec",
            "range": "stddev: 0.00007624217658434234",
            "extra": "mean: 1.090719183983338 msec\nrounds: 462"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticMedium::test_readability_lxml",
            "value": 386.13473862154376,
            "unit": "iter/sec",
            "range": "stddev: 0.00006931244698832643",
            "extra": "mean: 2.5897695803539564 msec\nrounds: 336"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticMedium::test_mozilla_js",
            "value": 68.00337593836957,
            "unit": "iter/sec",
            "range": "stddev: 0.0026414521071106254",
            "extra": "mean: 14.705152298707713 msec\nrounds: 77"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticLarge::test_zerodep",
            "value": 187.37538897872022,
            "unit": "iter/sec",
            "range": "stddev: 0.0005356093958410233",
            "extra": "mean: 5.336880181812819 msec\nrounds: 154"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticLarge::test_readability_lxml",
            "value": 70.79213334205025,
            "unit": "iter/sec",
            "range": "stddev: 0.0002459051933901211",
            "extra": "mean: 14.12586332394088 msec\nrounds: 71"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticLarge::test_mozilla_js",
            "value": 22.002783638165116,
            "unit": "iter/sec",
            "range": "stddev: 0.0013846427264802485",
            "extra": "mean: 45.448794863639044 msec\nrounds: 22"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfTiny::test_zerodep",
            "value": 51590.27491825311,
            "unit": "iter/sec",
            "range": "stddev: 0.000002001907619015455",
            "extra": "mean: 19.38349818031675 usec\nrounds: 14288"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfTiny::test_allof_merge_js",
            "value": 4884.0167963349495,
            "unit": "iter/sec",
            "range": "stddev: 0.00006452085534708899",
            "extra": "mean: 204.74950060581634 usec\nrounds: 825"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfSmall::test_zerodep",
            "value": 26132.03986666376,
            "unit": "iter/sec",
            "range": "stddev: 0.0000031098478456462223",
            "extra": "mean: 38.267200153620024 usec\nrounds: 10447"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfSmall::test_allof_merge_js",
            "value": 4628.675326111137,
            "unit": "iter/sec",
            "range": "stddev: 0.00004418286641576658",
            "extra": "mean: 216.0445331645604 usec\nrounds: 1568"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfMedium::test_zerodep",
            "value": 10136.728611326858,
            "unit": "iter/sec",
            "range": "stddev: 0.000010090923070728825",
            "extra": "mean: 98.65115643745185 usec\nrounds: 5018"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfMedium::test_allof_merge_js",
            "value": 2642.7646666654214,
            "unit": "iter/sec",
            "range": "stddev: 0.00009095533702880918",
            "extra": "mean: 378.39161867627683 usec\nrounds: 514"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfLarge::test_zerodep",
            "value": 3371.9682545207525,
            "unit": "iter/sec",
            "range": "stddev: 0.000012893272550126057",
            "extra": "mean: 296.56269707145475 usec\nrounds: 2423"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfLarge::test_allof_merge_js",
            "value": 1235.9432368752173,
            "unit": "iter/sec",
            "range": "stddev: 0.00028982137418138456",
            "extra": "mean: 809.0986464137766 usec\nrounds: 543"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfXlarge::test_zerodep",
            "value": 574.0369557421725,
            "unit": "iter/sec",
            "range": "stddev: 0.00003366073260857333",
            "extra": "mean: 1.7420481207644547 msec\nrounds: 472"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfXlarge::test_allof_merge_js",
            "value": 308.5562008570226,
            "unit": "iter/sec",
            "range": "stddev: 0.00016955343804020802",
            "extra": "mean: 3.24090067618954 msec\nrounds: 210"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchValidateMedium::test_ours",
            "value": 36401.07914311676,
            "unit": "iter/sec",
            "range": "stddev: 0.0000027035070128205243",
            "extra": "mean: 27.471713024450114 usec\nrounds: 7931"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchValidateMedium::test_jsonschema_ref",
            "value": 247.13074647974028,
            "unit": "iter/sec",
            "range": "stddev: 0.00023020886134061843",
            "extra": "mean: 4.046441061035599 msec\nrounds: 213"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchValidateLarge::test_ours",
            "value": 11334.286173580369,
            "unit": "iter/sec",
            "range": "stddev: 0.000006486774089904431",
            "extra": "mean: 88.2278764348608 usec\nrounds: 6013"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchValidateLarge::test_jsonschema_ref",
            "value": 85.22060847915873,
            "unit": "iter/sec",
            "range": "stddev: 0.0001917394695802459",
            "extra": "mean: 11.73425087952237 msec\nrounds: 83"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchResolveOnceVsEveryTime::test_resolve_every_time",
            "value": 1497.3818683004024,
            "unit": "iter/sec",
            "range": "stddev: 0.0000230834085445647",
            "extra": "mean: 667.8323153031405 usec\nrounds: 1294"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchResolveOnceVsEveryTime::test_resolve_once",
            "value": 5393.2448533887455,
            "unit": "iter/sec",
            "range": "stddev: 0.000012295833953471525",
            "extra": "mean: 185.41713331848237 usec\nrounds: 4403"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeSmallRGBA::test_zerodep",
            "value": 672.5212866471891,
            "unit": "iter/sec",
            "range": "stddev: 0.00003077153479339958",
            "extra": "mean: 1.4869417814050683 msec\nrounds: 613"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeSmallRGBA::test_pillow",
            "value": 17380.015296698457,
            "unit": "iter/sec",
            "range": "stddev: 0.000005092712448832791",
            "extra": "mean: 57.53734866907522 usec\nrounds: 3608"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumRGBA::test_zerodep",
            "value": 37.84602311434268,
            "unit": "iter/sec",
            "range": "stddev: 0.0013353906091498797",
            "extra": "mean: 26.422855500001674 msec\nrounds: 32"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumRGBA::test_pillow",
            "value": 815.2969512202756,
            "unit": "iter/sec",
            "range": "stddev: 0.000015094472002498489",
            "extra": "mean: 1.2265469636594062 msec\nrounds: 743"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeLargeRGBA::test_zerodep",
            "value": 2.0872711843678378,
            "unit": "iter/sec",
            "range": "stddev: 0.0011546855070521322",
            "extra": "mean: 479.0944308000235 msec\nrounds: 5"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeLargeRGBA::test_pillow",
            "value": 46.185360169169286,
            "unit": "iter/sec",
            "range": "stddev: 0.00015405071815485704",
            "extra": "mean: 21.651882681810132 msec\nrounds: 44"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumRGB::test_zerodep",
            "value": 44.71758337441324,
            "unit": "iter/sec",
            "range": "stddev: 0.0002403297642662308",
            "extra": "mean: 22.362568022228718 msec\nrounds: 45"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumRGB::test_pillow",
            "value": 1002.939050272385,
            "unit": "iter/sec",
            "range": "stddev: 0.000018075261464667892",
            "extra": "mean: 997.0695624309506 usec\nrounds: 873"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumGray::test_zerodep",
            "value": 171.17988419319755,
            "unit": "iter/sec",
            "range": "stddev: 0.000058221951339740584",
            "extra": "mean: 5.841807901163065 msec\nrounds: 172"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumGray::test_pillow",
            "value": 3636.139087262597,
            "unit": "iter/sec",
            "range": "stddev: 0.00001971821567760665",
            "extra": "mean: 275.0169825744571 usec\nrounds: 2525"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeSmallRGBA::test_zerodep",
            "value": 74.5724181051539,
            "unit": "iter/sec",
            "range": "stddev: 0.00020452578801939203",
            "extra": "mean: 13.4097837432321 msec\nrounds: 74"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeSmallRGBA::test_pillow",
            "value": 1889.9552557400732,
            "unit": "iter/sec",
            "range": "stddev: 0.000022704168953968723",
            "extra": "mean: 529.1130554349645 usec\nrounds: 1407"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeMediumRGBA::test_zerodep",
            "value": 4.406450966661779,
            "unit": "iter/sec",
            "range": "stddev: 0.0027412223279175765",
            "extra": "mean: 226.94000399999368 msec\nrounds: 5"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeMediumRGBA::test_pillow",
            "value": 92.69248240077516,
            "unit": "iter/sec",
            "range": "stddev: 0.00008577366331564966",
            "extra": "mean: 10.78836140860154 msec\nrounds: 93"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeLargeRGBA::test_zerodep",
            "value": 0.272406246863704,
            "unit": "iter/sec",
            "range": "stddev: 0.044362574871013576",
            "extra": "mean: 3.6709877673999927 sec\nrounds: 5"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeLargeRGBA::test_pillow",
            "value": 5.683415776000186,
            "unit": "iter/sec",
            "range": "stddev: 0.001946936406475739",
            "extra": "mean: 175.95052683331383 msec\nrounds: 6"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeBmpMediumRGB::test_zerodep",
            "value": 1467.8744629192577,
            "unit": "iter/sec",
            "range": "stddev: 0.00001756032848559914",
            "extra": "mean: 681.2571682807497 usec\nrounds: 1343"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeBmpMediumRGB::test_pillow",
            "value": 10891.219406074757,
            "unit": "iter/sec",
            "range": "stddev: 0.000006541009192460327",
            "extra": "mean: 91.81708335085358 usec\nrounds: 4727"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeBmpMediumRGB::test_zerodep",
            "value": 1698.0022869605011,
            "unit": "iter/sec",
            "range": "stddev: 0.00001640981851304383",
            "extra": "mean: 588.9273575656038 usec\nrounds: 1527"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeBmpMediumRGB::test_pillow",
            "value": 12101.144495441407,
            "unit": "iter/sec",
            "range": "stddev: 0.000006119084870806956",
            "extra": "mean: 82.63681178063013 usec\nrounds: 4872"
          },
          {
            "name": "png/test_png_benchmark.py::TestMatrixRoundTrip::test_zerodep_encode",
            "value": 11.922266867710812,
            "unit": "iter/sec",
            "range": "stddev: 0.0005952352402986446",
            "extra": "mean: 83.87666633333879 msec\nrounds: 12"
          },
          {
            "name": "png/test_png_benchmark.py::TestMatrixRoundTrip::test_zerodep_decode",
            "value": 60.98033828003553,
            "unit": "iter/sec",
            "range": "stddev: 0.000251648659518108",
            "extra": "mean: 16.39872831481802 msec\nrounds: 54"
          },
          {
            "name": "png/test_png_benchmark.py::TestMatrixRoundTrip::test_pillow_encode",
            "value": 391.38894630594837,
            "unit": "iter/sec",
            "range": "stddev: 0.00003089875555933752",
            "extra": "mean: 2.555003173795054 msec\nrounds: 374"
          },
          {
            "name": "png/test_png_benchmark.py::TestMatrixRoundTrip::test_pillow_decode",
            "value": 3944.31756849123,
            "unit": "iter/sec",
            "range": "stddev: 0.000013737753180660146",
            "extra": "mean: 253.52928171615693 usec\nrounds: 2215"
          },
          {
            "name": "llmstxt/test_llmstxt_benchmark.py::TestParseSmall::test_zerodep",
            "value": 84284.11661225335,
            "unit": "iter/sec",
            "range": "stddev: 0.000001627855164685225",
            "extra": "mean: 11.864631679067971 usec\nrounds: 19483"
          },
          {
            "name": "llmstxt/test_llmstxt_benchmark.py::TestParseMedium::test_zerodep",
            "value": 20680.30670625884,
            "unit": "iter/sec",
            "range": "stddev: 0.000004164896215082924",
            "extra": "mean: 48.355182261264645 usec\nrounds: 13327"
          },
          {
            "name": "llmstxt/test_llmstxt_benchmark.py::TestParseLarge::test_zerodep",
            "value": 829.9452695473932,
            "unit": "iter/sec",
            "range": "stddev: 0.000033026394439839025",
            "extra": "mean: 1.2048987284972963 msec\nrounds: 593"
          },
          {
            "name": "llmstxt/test_llmstxt_benchmark.py::TestCandidateUrls::test_zerodep",
            "value": 77556.04006312382,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015084842052591883",
            "extra": "mean: 12.893902256820846 usec\nrounds: 13474"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateDefault::test_zerodep",
            "value": 182393.93982419878,
            "unit": "iter/sec",
            "range": "stddev: 0.000013447200790901589",
            "extra": "mean: 5.482638299078657 usec\nrounds: 21045"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateDefault::test_ua_generator",
            "value": 74438.30380325051,
            "unit": "iter/sec",
            "range": "stddev: 0.0000031298428813343308",
            "extra": "mean: 13.43394393621759 usec\nrounds: 10720"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateChromeDesktop::test_zerodep",
            "value": 199366.9422098188,
            "unit": "iter/sec",
            "range": "stddev: 0.0000060968467503223775",
            "extra": "mean: 5.0158766990947505 usec\nrounds: 55393"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateChromeDesktop::test_ua_generator",
            "value": 80805.4102753805,
            "unit": "iter/sec",
            "range": "stddev: 0.00003293527075786665",
            "extra": "mean: 12.375408980562733 usec\nrounds: 21045"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateEdgeMobile::test_zerodep",
            "value": 191171.7506859443,
            "unit": "iter/sec",
            "range": "stddev: 0.000006127582941930495",
            "extra": "mean: 5.230898374952862 usec\nrounds: 48738"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateEdgeMobile::test_ua_generator",
            "value": 66793.9325414251,
            "unit": "iter/sec",
            "range": "stddev: 0.0000029268878740217193",
            "extra": "mean: 14.971419737560852 usec\nrounds: 16770"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestHeadersGet::test_zerodep",
            "value": 125513.48850721118,
            "unit": "iter/sec",
            "range": "stddev: 0.000007317670127372709",
            "extra": "mean: 7.967271182511564 usec\nrounds: 27369"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestHeadersGet::test_ua_generator",
            "value": 59926.62213385354,
            "unit": "iter/sec",
            "range": "stddev: 0.0000022554880698451623",
            "extra": "mean: 16.68707436515237 usec\nrounds: 12896"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetJSON::test_zerodep",
            "value": 2209.6372817508327,
            "unit": "iter/sec",
            "range": "stddev: 0.00004115665923244437",
            "extra": "mean: 452.56296508883935 usec\nrounds: 888"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetJSON::test_flask",
            "value": 1227.923148934749,
            "unit": "iter/sec",
            "range": "stddev: 0.00007529147399472245",
            "extra": "mean: 814.3832135321518 usec\nrounds: 473"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetJSON::test_microdot",
            "value": 1247.3737721483467,
            "unit": "iter/sec",
            "range": "stddev: 0.00065862964985172",
            "extra": "mean: 801.684324561117 usec\nrounds: 1026"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetJSON::test_bottle",
            "value": 1321.6897853351536,
            "unit": "iter/sec",
            "range": "stddev: 0.00008414623200171541",
            "extra": "mean: 756.6071941355137 usec\nrounds: 989"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestPostJSON::test_zerodep",
            "value": 2022.6817746523486,
            "unit": "iter/sec",
            "range": "stddev: 0.00005793122762137669",
            "extra": "mean: 494.3931430696144 usec\nrounds: 1342"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestPostJSON::test_flask",
            "value": 1053.5065409651268,
            "unit": "iter/sec",
            "range": "stddev: 0.00009565777840851821",
            "extra": "mean: 949.2110026045885 usec\nrounds: 768"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestPostJSON::test_microdot",
            "value": 1125.2660971765831,
            "unit": "iter/sec",
            "range": "stddev: 0.0001987956439686062",
            "extra": "mean: 888.678688986641 usec\nrounds: 926"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestPostJSON::test_bottle",
            "value": 1276.6721207142814,
            "unit": "iter/sec",
            "range": "stddev: 0.000117168117505686",
            "extra": "mean: 783.2864709542753 usec\nrounds: 964"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetText::test_zerodep",
            "value": 2448.3051191686072,
            "unit": "iter/sec",
            "range": "stddev: 0.000051349889080157903",
            "extra": "mean: 408.4458232638826 usec\nrounds: 1556"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetText::test_flask",
            "value": 1239.2749555352038,
            "unit": "iter/sec",
            "range": "stddev: 0.00008343383407707455",
            "extra": "mean: 806.9234317481479 usec\nrounds: 989"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetText::test_microdot",
            "value": 1232.617007278584,
            "unit": "iter/sec",
            "range": "stddev: 0.00011572199611101343",
            "extra": "mean: 811.2820073834904 usec\nrounds: 948"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetText::test_bottle",
            "value": 1435.1450200593592,
            "unit": "iter/sec",
            "range": "stddev: 0.00007600946099659879",
            "extra": "mean: 696.7936940328433 usec\nrounds: 1206"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestSyncVsAsyncHandler::test_async_handler",
            "value": 2389.776496494448,
            "unit": "iter/sec",
            "range": "stddev: 0.00005284237431552833",
            "extra": "mean: 418.4491735804144 usec\nrounds: 1567"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestSyncVsAsyncHandler::test_sync_handler",
            "value": 1879.997059525193,
            "unit": "iter/sec",
            "range": "stddev: 0.00005394901733595484",
            "extra": "mean: 531.9157255770162 usec\nrounds: 1075"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentGet::test_zerodep",
            "value": 107.7471621980542,
            "unit": "iter/sec",
            "range": "stddev: 0.0038162633603516668",
            "extra": "mean: 9.280986891904044 msec\nrounds: 111"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentGet::test_flask",
            "value": 91.58509209136466,
            "unit": "iter/sec",
            "range": "stddev: 0.0010593765971893877",
            "extra": "mean: 10.918807604652587 msec\nrounds: 86"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentGet::test_microdot",
            "value": 89.7374048422366,
            "unit": "iter/sec",
            "range": "stddev: 0.0021572459579109475",
            "extra": "mean: 11.143625133332709 msec\nrounds: 105"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentGet::test_bottle",
            "value": 0.9766108519651681,
            "unit": "iter/sec",
            "range": "stddev: 0.0007316322698585737",
            "extra": "mean: 1.0239493017999621 sec\nrounds: 5"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentPost::test_zerodep",
            "value": 97.7830310037638,
            "unit": "iter/sec",
            "range": "stddev: 0.00599269517954239",
            "extra": "mean: 10.226723284549328 msec\nrounds: 123"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentPost::test_flask",
            "value": 89.6781443404135,
            "unit": "iter/sec",
            "range": "stddev: 0.0007828965784413689",
            "extra": "mean: 11.150988987952884 msec\nrounds: 83"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentPost::test_microdot",
            "value": 96.74929126170304,
            "unit": "iter/sec",
            "range": "stddev: 0.0013794979256274763",
            "extra": "mean: 10.335993028569472 msec\nrounds: 105"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentPost::test_bottle",
            "value": 0.9767201378611032,
            "unit": "iter/sec",
            "range": "stddev: 0.0004121864211627937",
            "extra": "mean: 1.0238347314000067 sec\nrounds: 5"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestLargePayload::test_zerodep",
            "value": 1297.5729852772129,
            "unit": "iter/sec",
            "range": "stddev: 0.00006208418314058455",
            "extra": "mean: 770.669558742671 usec\nrounds: 698"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestLargePayload::test_flask",
            "value": 785.3421303159445,
            "unit": "iter/sec",
            "range": "stddev: 0.00013366583397044895",
            "extra": "mean: 1.2733303886265446 msec\nrounds: 633"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestLargePayload::test_microdot",
            "value": 877.4983610689526,
            "unit": "iter/sec",
            "range": "stddev: 0.00014239104129105186",
            "extra": "mean: 1.1396032680697183 msec\nrounds: 761"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestLargePayload::test_bottle",
            "value": 1011.6457403010244,
            "unit": "iter/sec",
            "range": "stddev: 0.00008649783890513536",
            "extra": "mean: 988.488321714715 usec\nrounds: 746"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestJsonRpcRoundtrip::test_zerodep",
            "value": 9885.688952506283,
            "unit": "iter/sec",
            "range": "stddev: 0.0000164224116428932",
            "extra": "mean: 101.15632858815304 usec\nrounds: 6181"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestJsonRpcRoundtrip::test_websockets",
            "value": 6713.74721920484,
            "unit": "iter/sec",
            "range": "stddev: 0.000018275983595949765",
            "extra": "mean: 148.9481160594601 usec\nrounds: 3369"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestLargePayload::test_zerodep",
            "value": 176.48319992483837,
            "unit": "iter/sec",
            "range": "stddev: 0.0007444944965960197",
            "extra": "mean: 5.666261720242411 msec\nrounds: 168"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestLargePayload::test_websockets",
            "value": 334.7568393521465,
            "unit": "iter/sec",
            "range": "stddev: 0.00028267695115577463",
            "extra": "mean: 2.987242925149179 msec\nrounds: 334"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestBurstMessages::test_zerodep",
            "value": 185.0522589336318,
            "unit": "iter/sec",
            "range": "stddev: 0.00132393626846688",
            "extra": "mean: 5.403878913786434 msec\nrounds: 116"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestBurstMessages::test_websockets",
            "value": 117.75740899606711,
            "unit": "iter/sec",
            "range": "stddev: 0.0009271160540329631",
            "extra": "mean: 8.492034671324996 msec\nrounds: 143"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestConnectionSetup::test_zerodep",
            "value": 2049.8511211205728,
            "unit": "iter/sec",
            "range": "stddev: 0.00006929851105930738",
            "extra": "mean: 487.8403068869409 usec\nrounds: 1336"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestConnectionSetup::test_websockets",
            "value": 628.0331510999832,
            "unit": "iter/sec",
            "range": "stddev: 0.0014549875760779371",
            "extra": "mean: 1.5922726344119364 msec\nrounds: 558"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestConcurrentMessages::test_zerodep",
            "value": 63.18154894137967,
            "unit": "iter/sec",
            "range": "stddev: 0.004035370031441045",
            "extra": "mean: 15.827405575760855 msec\nrounds: 66"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestConcurrentMessages::test_websockets",
            "value": 45.98986971379806,
            "unit": "iter/sec",
            "range": "stddev: 0.005886944920588244",
            "extra": "mean: 21.74391895917844 msec\nrounds: 49"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestFullRenderPipeline::test_get_rendered_text",
            "value": 912.1115462039368,
            "unit": "iter/sec",
            "range": "stddev: 0.00013008226567486943",
            "extra": "mean: 1.0963571332495912 msec\nrounds: 818"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestFullRenderPipeline::test_get_rendered_text_fresh_client",
            "value": 569.7519276906984,
            "unit": "iter/sec",
            "range": "stddev: 0.0004935899617325528",
            "extra": "mean: 1.7551498317051253 msec\nrounds: 511"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestRenderHtml::test_get_rendered_html",
            "value": 897.4036100105401,
            "unit": "iter/sec",
            "range": "stddev: 0.00014291568398472126",
            "extra": "mean: 1.1143258048496762 msec\nrounds: 989"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestMultiTarget::test_multi_target_pipeline",
            "value": 174.45290417759958,
            "unit": "iter/sec",
            "range": "stddev: 0.0006445862010232556",
            "extra": "mean: 5.732206091461582 msec\nrounds: 164"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestJsEvalThroughput::test_evaluate_burst",
            "value": 652.843870366318,
            "unit": "iter/sec",
            "range": "stddev: 0.00017239796445587345",
            "extra": "mean: 1.531759805662093 msec\nrounds: 530"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestCommandThroughput::test_send_command_burst",
            "value": 180.07993668917067,
            "unit": "iter/sec",
            "range": "stddev: 0.0005912724662894026",
            "extra": "mean: 5.553089468962126 msec\nrounds: 145"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseSmall::test_zerodep",
            "value": 45708.066013944874,
            "unit": "iter/sec",
            "range": "stddev: 0.000002234152529269038",
            "extra": "mean: 21.87797662878395 usec\nrounds: 3637"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseSmall::test_python_multipart",
            "value": 23415.002920893945,
            "unit": "iter/sec",
            "range": "stddev: 0.000003459469750326394",
            "extra": "mean: 42.707660698503204 usec\nrounds: 6145"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseMedium::test_zerodep",
            "value": 16848.982329323255,
            "unit": "iter/sec",
            "range": "stddev: 0.00000487195301939477",
            "extra": "mean: 59.35076555096402 usec\nrounds: 8697"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseMedium::test_python_multipart",
            "value": 10880.010889499537,
            "unit": "iter/sec",
            "range": "stddev: 0.00000633590182496411",
            "extra": "mean: 91.91167271395979 usec\nrounds: 6835"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseLarge::test_zerodep",
            "value": 3046.9166386307315,
            "unit": "iter/sec",
            "range": "stddev: 0.000013847201393003346",
            "extra": "mean: 328.20064301115724 usec\nrounds: 2297"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseLarge::test_python_multipart",
            "value": 3455.1214521935485,
            "unit": "iter/sec",
            "range": "stddev: 0.0000131054019077012",
            "extra": "mean: 289.4254265259276 usec\nrounds: 2933"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestEncodeSmall::test_zerodep",
            "value": 290259.43589350354,
            "unit": "iter/sec",
            "range": "stddev: 7.255805512861577e-7",
            "extra": "mean: 3.445193769228233 usec\nrounds: 60861"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestEncodeMedium::test_zerodep",
            "value": 138524.72114492426,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011913632376564733",
            "extra": "mean: 7.2189280854339515 usec\nrounds: 33665"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestEncodeLarge::test_zerodep",
            "value": 22615.32365939691,
            "unit": "iter/sec",
            "range": "stddev: 0.000009570695743410351",
            "extra": "mean: 44.217806256533024 usec\nrounds: 5466"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestRoundTrip::test_small",
            "value": 37349.973419346934,
            "unit": "iter/sec",
            "range": "stddev: 0.000009242573933914765",
            "extra": "mean: 26.77378076745858 usec\nrounds: 12229"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestRoundTrip::test_medium",
            "value": 13754.188973932687,
            "unit": "iter/sec",
            "range": "stddev: 0.000005469535471441449",
            "extra": "mean: 72.70512291893235 usec\nrounds: 8526"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseFormWithFile::test_zerodep",
            "value": 17179.408709660536,
            "unit": "iter/sec",
            "range": "stddev: 0.0000056240497193636316",
            "extra": "mean: 58.20922110303294 usec\nrounds: 9421"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseFormWithFile::test_python_multipart",
            "value": 10657.798356438694,
            "unit": "iter/sec",
            "range": "stddev: 0.000006791159100976348",
            "extra": "mean: 93.82800898985579 usec\nrounds: 6563"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseMixedCharsets::test_zerodep",
            "value": 24136.426561578253,
            "unit": "iter/sec",
            "range": "stddev: 0.00000340351123269411",
            "extra": "mean: 41.431153756283756 usec\nrounds: 11128"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseMixedCharsets::test_python_multipart",
            "value": 14059.97412602627,
            "unit": "iter/sec",
            "range": "stddev: 0.000007535035255114408",
            "extra": "mean: 71.12388622031035 usec\nrounds: 8077"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseLargeBinary::test_zerodep",
            "value": 13493.291757323788,
            "unit": "iter/sec",
            "range": "stddev: 0.0000058316382167365484",
            "extra": "mean: 74.11090028919205 usec\nrounds: 7602"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseLargeBinary::test_python_multipart",
            "value": 9399.12554152564,
            "unit": "iter/sec",
            "range": "stddev: 0.0000073783827115559315",
            "extra": "mean: 106.39287618640348 usec\nrounds: 6324"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[100B]",
            "value": 83586.13279410652,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017057951025400287",
            "extra": "mean: 11.96370697593163 usec\nrounds: 17862"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[500B]",
            "value": 83984.3777038844,
            "unit": "iter/sec",
            "range": "stddev: 0.000001733287698116939",
            "extra": "mean: 11.906976360839886 usec\nrounds: 29654"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[1KB]",
            "value": 46216.76644805925,
            "unit": "iter/sec",
            "range": "stddev: 0.0000037643101443330814",
            "extra": "mean: 21.637169297074273 usec\nrounds: 17490"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[5KB]",
            "value": 19922.71882316103,
            "unit": "iter/sec",
            "range": "stddev: 0.000004374392757829203",
            "extra": "mean: 50.19395238552764 usec\nrounds: 10585"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[10KB]",
            "value": 18992.555024362024,
            "unit": "iter/sec",
            "range": "stddev: 0.000005114246107375206",
            "extra": "mean: 52.6522102327615 usec\nrounds: 10769"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[50KB]",
            "value": 8249.202615316046,
            "unit": "iter/sec",
            "range": "stddev: 0.000013396967917149783",
            "extra": "mean: 121.22383782201327 usec\nrounds: 5050"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[100KB]",
            "value": 6391.103943117871,
            "unit": "iter/sec",
            "range": "stddev: 0.00001548612193786245",
            "extra": "mean: 156.46749120342963 usec\nrounds: 4377"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[500KB]",
            "value": 1981.0363781721983,
            "unit": "iter/sec",
            "range": "stddev: 0.000015711092913988134",
            "extra": "mean: 504.78628813603575 usec\nrounds: 413"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[100B]",
            "value": 31912.286309405317,
            "unit": "iter/sec",
            "range": "stddev: 0.000003410326445913347",
            "extra": "mean: 31.335893339151824 usec\nrounds: 12985"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[500B]",
            "value": 32054.742844597306,
            "unit": "iter/sec",
            "range": "stddev: 0.000003072775184988565",
            "extra": "mean: 31.19663148907607 usec\nrounds: 16952"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[1KB]",
            "value": 20166.748082591315,
            "unit": "iter/sec",
            "range": "stddev: 0.00000563604012946461",
            "extra": "mean: 49.586576670893066 usec\nrounds: 12234"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[5KB]",
            "value": 11078.802547892416,
            "unit": "iter/sec",
            "range": "stddev: 0.000007175077578417321",
            "extra": "mean: 90.262462542961 usec\nrounds: 6661"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[10KB]",
            "value": 10987.581489738595,
            "unit": "iter/sec",
            "range": "stddev: 0.000010416308885021502",
            "extra": "mean: 91.01183922357339 usec\nrounds: 8347"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[50KB]",
            "value": 6011.835747057072,
            "unit": "iter/sec",
            "range": "stddev: 0.000011068685250944402",
            "extra": "mean: 166.33854317951423 usec\nrounds: 4435"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[100KB]",
            "value": 5381.414568280862,
            "unit": "iter/sec",
            "range": "stddev: 0.00003387552676471272",
            "extra": "mean: 185.824746878674 usec\nrounds: 4085"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[500KB]",
            "value": 2293.3554158204274,
            "unit": "iter/sec",
            "range": "stddev: 0.000017301849670179334",
            "extra": "mean: 436.0423129801967 usec\nrounds: 1556"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[100B]",
            "value": 405148.3096281927,
            "unit": "iter/sec",
            "range": "stddev: 5.381400180955512e-7",
            "extra": "mean: 2.4682319442914786 usec\nrounds: 87866"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[500B]",
            "value": 381877.60662710463,
            "unit": "iter/sec",
            "range": "stddev: 7.865536245555405e-7",
            "extra": "mean: 2.6186400633239506 usec\nrounds: 103746"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[1KB]",
            "value": 285075.446203648,
            "unit": "iter/sec",
            "range": "stddev: 6.670962230836258e-7",
            "extra": "mean: 3.507843321187454 usec\nrounds: 65497"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[5KB]",
            "value": 171236.79823065843,
            "unit": "iter/sec",
            "range": "stddev: 9.330799487336255e-7",
            "extra": "mean: 5.839866257327387 usec\nrounds: 51502"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[10KB]",
            "value": 164817.48575463222,
            "unit": "iter/sec",
            "range": "stddev: 0.000001022094997633763",
            "extra": "mean: 6.0673174051976755 usec\nrounds: 29549"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[50KB]",
            "value": 85783.3326494747,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016443171065413075",
            "extra": "mean: 11.657276176086212 usec\nrounds: 15396"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[100KB]",
            "value": 69191.34757945928,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017043991004720846",
            "extra": "mean: 14.452674141829668 usec\nrounds: 9498"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[500KB]",
            "value": 18164.74344677397,
            "unit": "iter/sec",
            "range": "stddev: 0.000004192174715443744",
            "extra": "mean: 55.051699625165824 usec\nrounds: 2154"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[100B]",
            "value": 66025.4871979938,
            "unit": "iter/sec",
            "range": "stddev: 0.000002394223005960908",
            "extra": "mean: 15.145666354588975 usec\nrounds: 16017"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[500B]",
            "value": 63271.66892400285,
            "unit": "iter/sec",
            "range": "stddev: 0.0000024857498869066337",
            "extra": "mean: 15.804862065534016 usec\nrounds: 22779"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[1KB]",
            "value": 36872.32767048805,
            "unit": "iter/sec",
            "range": "stddev: 0.0000042457207420965075",
            "extra": "mean: 27.120609497088576 usec\nrounds: 12973"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[5KB]",
            "value": 16557.629518408285,
            "unit": "iter/sec",
            "range": "stddev: 0.000010475500268028118",
            "extra": "mean: 60.39511869064526 usec\nrounds: 9866"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[10KB]",
            "value": 15753.787647677773,
            "unit": "iter/sec",
            "range": "stddev: 0.000006187317411307246",
            "extra": "mean: 63.4767982382578 usec\nrounds: 9992"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[50KB]",
            "value": 7121.149746927816,
            "unit": "iter/sec",
            "range": "stddev: 0.000008323214503379653",
            "extra": "mean: 140.42676190476362 usec\nrounds: 5355"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[100KB]",
            "value": 5677.424880823174,
            "unit": "iter/sec",
            "range": "stddev: 0.00000820493558771477",
            "extra": "mean: 176.13619219828573 usec\nrounds: 4589"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[500KB]",
            "value": 1745.5505011133305,
            "unit": "iter/sec",
            "range": "stddev: 0.000043903433390564074",
            "extra": "mean: 572.8851725356495 usec\nrounds: 1136"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectSmall::test_zerodep",
            "value": 489.10719155753696,
            "unit": "iter/sec",
            "range": "stddev: 0.0001105976010046177",
            "extra": "mean: 2.044541600002958 msec\nrounds: 5"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectSmall::test_boto3",
            "value": 332.00722819380707,
            "unit": "iter/sec",
            "range": "stddev: 0.00020700080566175884",
            "extra": "mean: 3.0119826168852457 msec\nrounds: 154"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectSmall::test_minio",
            "value": 521.7345712673106,
            "unit": "iter/sec",
            "range": "stddev: 0.00008880708391944184",
            "extra": "mean: 1.9166834154213068 msec\nrounds: 402"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectMedium::test_zerodep",
            "value": 337.5301266735662,
            "unit": "iter/sec",
            "range": "stddev: 0.00009943051161459512",
            "extra": "mean: 2.962698499998268 msec\nrounds: 274"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectMedium::test_boto3",
            "value": 244.8264035104025,
            "unit": "iter/sec",
            "range": "stddev: 0.00013684421028090448",
            "extra": "mean: 4.084526773508359 msec\nrounds: 234"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectMedium::test_minio",
            "value": 351.5375122159274,
            "unit": "iter/sec",
            "range": "stddev: 0.00011237978913257191",
            "extra": "mean: 2.8446466315826995 msec\nrounds: 323"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectLarge::test_zerodep",
            "value": 88.1069293502293,
            "unit": "iter/sec",
            "range": "stddev: 0.00038162158828970196",
            "extra": "mean: 11.349845095894239 msec\nrounds: 73"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectLarge::test_boto3",
            "value": 80.60236543311579,
            "unit": "iter/sec",
            "range": "stddev: 0.00043460941722889144",
            "extra": "mean: 12.406583784812177 msec\nrounds: 79"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectLarge::test_minio",
            "value": 96.86408200535956,
            "unit": "iter/sec",
            "range": "stddev: 0.0002724884934943213",
            "extra": "mean: 10.32374415053734 msec\nrounds: 93"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectSmall::test_zerodep",
            "value": 747.6302027578726,
            "unit": "iter/sec",
            "range": "stddev: 0.00005349211925159535",
            "extra": "mean: 1.3375596602587494 msec\nrounds: 468"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectSmall::test_boto3",
            "value": 470.4128024485841,
            "unit": "iter/sec",
            "range": "stddev: 0.0002182057238241681",
            "extra": "mean: 2.1257924843771647 msec\nrounds: 256"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectSmall::test_minio",
            "value": 835.1590613063809,
            "unit": "iter/sec",
            "range": "stddev: 0.00004851827501705255",
            "extra": "mean: 1.1973766990395458 msec\nrounds: 731"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectMedium::test_zerodep",
            "value": 632.7216719590609,
            "unit": "iter/sec",
            "range": "stddev: 0.00009822045098001492",
            "extra": "mean: 1.5804737601349352 msec\nrounds: 592"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectMedium::test_boto3",
            "value": 440.03515015827554,
            "unit": "iter/sec",
            "range": "stddev: 0.00021811039077095274",
            "extra": "mean: 2.2725457264955122 msec\nrounds: 351"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectMedium::test_minio",
            "value": 736.3729831096448,
            "unit": "iter/sec",
            "range": "stddev: 0.00005277737028403557",
            "extra": "mean: 1.3580074540174998 msec\nrounds: 685"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectLarge::test_zerodep",
            "value": 367.6631071768189,
            "unit": "iter/sec",
            "range": "stddev: 0.0003515027677817612",
            "extra": "mean: 2.719881273045635 msec\nrounds: 282"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectLarge::test_boto3",
            "value": 320.8123910490626,
            "unit": "iter/sec",
            "range": "stddev: 0.00024274970898019292",
            "extra": "mean: 3.117086583625966 msec\nrounds: 281"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectLarge::test_minio",
            "value": 451.68789765628213,
            "unit": "iter/sec",
            "range": "stddev: 0.00029688763570179873",
            "extra": "mean: 2.2139180730517674 msec\nrounds: 397"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestBucketExists::test_zerodep",
            "value": 936.2828119992001,
            "unit": "iter/sec",
            "range": "stddev: 0.00004158462261123597",
            "extra": "mean: 1.0680533565117443 msec\nrounds: 791"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestBucketExists::test_boto3",
            "value": 655.2736154357046,
            "unit": "iter/sec",
            "range": "stddev: 0.0000717771309819441",
            "extra": "mean: 1.5260800625019517 msec\nrounds: 384"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestBucketExists::test_minio",
            "value": 1088.6528933060513,
            "unit": "iter/sec",
            "range": "stddev: 0.00009356241339486384",
            "extra": "mean: 918.5664284262106 usec\nrounds: 978"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestMakeBucket::test_zerodep",
            "value": 405.2953319576114,
            "unit": "iter/sec",
            "range": "stddev: 0.0001321024067765261",
            "extra": "mean: 2.4673365843369424 msec\nrounds: 332"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestMakeBucket::test_boto3",
            "value": 306.98429033097966,
            "unit": "iter/sec",
            "range": "stddev: 0.00011185833230579799",
            "extra": "mean: 3.2574956813647864 msec\nrounds: 204"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestMakeBucket::test_minio",
            "value": 430.97379486890566,
            "unit": "iter/sec",
            "range": "stddev: 0.00008499096384269546",
            "extra": "mean: 2.3203266924945676 msec\nrounds: 413"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestStatObject::test_zerodep",
            "value": 879.2689844654213,
            "unit": "iter/sec",
            "range": "stddev: 0.00014935757839985712",
            "extra": "mean: 1.1373083978482204 msec\nrounds: 744"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestStatObject::test_boto3",
            "value": 553.917392467097,
            "unit": "iter/sec",
            "range": "stddev: 0.00009236644444050121",
            "extra": "mean: 1.8053233453206663 msec\nrounds: 278"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestStatObject::test_minio",
            "value": 970.0466939668887,
            "unit": "iter/sec",
            "range": "stddev: 0.000060415880268274075",
            "extra": "mean: 1.0308782105226513 msec\nrounds: 114"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsSmall::test_zerodep",
            "value": 599.1608124492227,
            "unit": "iter/sec",
            "range": "stddev: 0.00015827726652034452",
            "extra": "mean: 1.6690010081137399 msec\nrounds: 493"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsSmall::test_boto3",
            "value": 324.8614202093653,
            "unit": "iter/sec",
            "range": "stddev: 0.0001273228240586916",
            "extra": "mean: 3.0782356346146744 msec\nrounds: 208"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsSmall::test_minio",
            "value": 447.72176844328,
            "unit": "iter/sec",
            "range": "stddev: 0.0001622765780310147",
            "extra": "mean: 2.2335299967142115 msec\nrounds: 304"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsMedium::test_zerodep",
            "value": 304.1857636386313,
            "unit": "iter/sec",
            "range": "stddev: 0.0003574591301658015",
            "extra": "mean: 3.2874648308261625 msec\nrounds: 266"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsMedium::test_boto3",
            "value": 83.90420176912166,
            "unit": "iter/sec",
            "range": "stddev: 0.0007042692364779993",
            "extra": "mean: 11.91835425300499 msec\nrounds: 83"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsMedium::test_minio",
            "value": 117.4380935770943,
            "unit": "iter/sec",
            "range": "stddev: 0.0001766810855521964",
            "extra": "mean: 8.515124603445068 msec\nrounds: 116"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsLarge::test_zerodep",
            "value": 49.37361230512038,
            "unit": "iter/sec",
            "range": "stddev: 0.002285655951750354",
            "extra": "mean: 20.25373379245928 msec\nrounds: 53"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsLarge::test_boto3",
            "value": 6.6700642551038705,
            "unit": "iter/sec",
            "range": "stddev: 0.003730433698615874",
            "extra": "mean: 149.92359319999196 msec\nrounds: 5"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsLarge::test_minio",
            "value": 9.606362827446217,
            "unit": "iter/sec",
            "range": "stddev: 0.0010342396019566615",
            "extra": "mean: 104.09767129999636 msec\nrounds: 10"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestCopyObject::test_zerodep",
            "value": 325.6786856055751,
            "unit": "iter/sec",
            "range": "stddev: 0.00011218256291461179",
            "extra": "mean: 3.070511041091237 msec\nrounds: 219"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestCopyObject::test_boto3",
            "value": 264.3212461284229,
            "unit": "iter/sec",
            "range": "stddev: 0.00015039917871385947",
            "extra": "mean: 3.7832751420751882 msec\nrounds: 183"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestCopyObject::test_minio",
            "value": 248.93638918040543,
            "unit": "iter/sec",
            "range": "stddev: 0.0002710911869509859",
            "extra": "mean: 4.0170904836066175 msec\nrounds: 244"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestRemoveObject::test_zerodep",
            "value": 324.49491571605387,
            "unit": "iter/sec",
            "range": "stddev: 0.00009160117290646515",
            "extra": "mean: 3.0817123830532998 msec\nrounds: 295"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestRemoveObject::test_boto3",
            "value": 223.39910650721603,
            "unit": "iter/sec",
            "range": "stddev: 0.00008827744218195913",
            "extra": "mean: 4.476293641611762 msec\nrounds: 173"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestRemoveObject::test_minio",
            "value": 350.9263267114734,
            "unit": "iter/sec",
            "range": "stddev: 0.00009949455850858417",
            "extra": "mean: 2.8496009671630755 msec\nrounds: 335"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_token_bucket_acquire",
            "value": 834327.2965613087,
            "unit": "iter/sec",
            "range": "stddev: 3.569410445560323e-7",
            "extra": "mean: 1.1985703981177573 usec\nrounds: 59341"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_fixed_window_acquire",
            "value": 822582.4504334552,
            "unit": "iter/sec",
            "range": "stddev: 5.201805919491812e-7",
            "extra": "mean: 1.2156836065163508 usec\nrounds: 109446"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_sliding_window_acquire",
            "value": 645161.4532176002,
            "unit": "iter/sec",
            "range": "stddev: 4.0511781909387126e-7",
            "extra": "mean: 1.5499996086448142 usec\nrounds: 71449"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_gcra_acquire",
            "value": 841512.790972595,
            "unit": "iter/sec",
            "range": "stddev: 3.9426524112407137e-7",
            "extra": "mean: 1.1883360665786558 usec\nrounds: 151470"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_token_bucket_peek",
            "value": 662816.1184178143,
            "unit": "iter/sec",
            "range": "stddev: 4.786912194668584e-7",
            "extra": "mean: 1.5087140644483206 usec\nrounds: 62696"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_fixed_window_peek",
            "value": 780065.7564845129,
            "unit": "iter/sec",
            "range": "stddev: 5.026983306935038e-7",
            "extra": "mean: 1.2819432101553268 usec\nrounds: 124301"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_composite_two_buckets_acquire",
            "value": 124363.84931570078,
            "unit": "iter/sec",
            "range": "stddev: 0.00000131157711818946",
            "extra": "mean: 8.040921903771848 usec\nrounds: 28324"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_composite_mixed_acquire",
            "value": 128670.36192136789,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011904474594230455",
            "extra": "mean: 7.7717975225026015 usec\nrounds: 44963"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestLimitsBenchmarks::test_fixed_window_hit",
            "value": 271463.5512736225,
            "unit": "iter/sec",
            "range": "stddev: 0.000003023664128770295",
            "extra": "mean: 3.6837357918155536 usec\nrounds: 22206"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestLimitsBenchmarks::test_moving_window_hit",
            "value": 269644.36347843846,
            "unit": "iter/sec",
            "range": "stddev: 0.000021613548070854035",
            "extra": "mean: 3.7085885538266137 usec\nrounds: 39298"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestLimitsBenchmarks::test_sliding_window_hit",
            "value": 188977.4800478689,
            "unit": "iter/sec",
            "range": "stddev: 0.0000026157023577320006",
            "extra": "mean: 5.291635806270118 usec\nrounds: 27543"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestLimitsBenchmarks::test_fixed_window_test",
            "value": 482176.70509089204,
            "unit": "iter/sec",
            "range": "stddev: 6.506500451063653e-7",
            "extra": "mean: 2.0739284777589915 usec\nrounds: 85610"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestProfilerOverhead::test_zerodep",
            "value": 4630.829164185278,
            "unit": "iter/sec",
            "range": "stddev: 0.000023840205303852534",
            "extra": "mean: 215.94404901264247 usec\nrounds: 2632"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestProfilerOverhead::test_raw_cprofile",
            "value": 5357.742536959503,
            "unit": "iter/sec",
            "range": "stddev: 0.00001864608375646987",
            "extra": "mean: 186.64577349539755 usec\nrounds: 4256"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestProfilerOverhead::test_pyinstrument",
            "value": 3073.8275722159533,
            "unit": "iter/sec",
            "range": "stddev: 0.00003604668896540665",
            "extra": "mean: 325.3272919531689 usec\nrounds: 1603"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestOutputGeneration::test_zerodep_text",
            "value": 33123.270341609605,
            "unit": "iter/sec",
            "range": "stddev: 0.0000036938413084306375",
            "extra": "mean: 30.190255662762727 usec\nrounds: 8476"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestOutputGeneration::test_zerodep_html",
            "value": 40768.74027065514,
            "unit": "iter/sec",
            "range": "stddev: 0.000004714110169739265",
            "extra": "mean: 24.528596992725536 usec\nrounds: 10573"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestOutputGeneration::test_pyinstrument_text",
            "value": 2664.342827797164,
            "unit": "iter/sec",
            "range": "stddev: 0.00009466239559037821",
            "extra": "mean: 375.3270748670073 usec\nrounds: 187"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestOutputGeneration::test_pyinstrument_html",
            "value": 6806.153328297518,
            "unit": "iter/sec",
            "range": "stddev: 0.00000902905400088136",
            "extra": "mean: 146.92587013024854 usec\nrounds: 2926"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingProfilerOverhead::test_zerodep_tracing",
            "value": 5274.360902276905,
            "unit": "iter/sec",
            "range": "stddev: 0.00001115521283142294",
            "extra": "mean: 189.59643045440953 usec\nrounds: 3264"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingProfilerOverhead::test_yappi",
            "value": 4353.134521603757,
            "unit": "iter/sec",
            "range": "stddev: 0.000013011047351287294",
            "extra": "mean: 229.71952624877432 usec\nrounds: 3105"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingOutputGeneration::test_zerodep_tracing_text",
            "value": 92168.1453309063,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014970244754336963",
            "extra": "mean: 10.849735517729624 usec\nrounds: 13033"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingOutputGeneration::test_zerodep_tracing_html_table",
            "value": 66858.28467043764,
            "unit": "iter/sec",
            "range": "stddev: 0.000002008044379183913",
            "extra": "mean: 14.957009515414091 usec\nrounds: 19442"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingOutputGeneration::test_zerodep_tracing_html_flamegraph",
            "value": 58820.44655338866,
            "unit": "iter/sec",
            "range": "stddev: 0.00000895285147454236",
            "extra": "mean: 17.00089099276635 usec\nrounds: 11247"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestMultiThreadOverhead::test_zerodep_tracing_multithread",
            "value": 892.3771464138364,
            "unit": "iter/sec",
            "range": "stddev: 0.0016599201935322476",
            "extra": "mean: 1.1206024314032061 msec\nrounds: 656"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestMultiThreadOverhead::test_yappi_multithread",
            "value": 876.6290613885168,
            "unit": "iter/sec",
            "range": "stddev: 0.0012806501120116406",
            "extra": "mean: 1.1407333432638802 msec\nrounds: 772"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestFlatSearchPerformance::test_our_flat",
            "value": 418.8784930188113,
            "unit": "iter/sec",
            "range": "stddev: 0.00006171522469444897",
            "extra": "mean: 2.387327152542757 msec\nrounds: 354"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestFlatSearchPerformance::test_faiss_flat",
            "value": 115035.71606836199,
            "unit": "iter/sec",
            "range": "stddev: 0.000001284013906782539",
            "extra": "mean: 8.692952364513753 usec\nrounds: 11609"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestIVFSearchPerformance::test_our_ivf",
            "value": 216.85165107248787,
            "unit": "iter/sec",
            "range": "stddev: 0.00009258927958858815",
            "extra": "mean: 4.611447480589972 msec\nrounds: 206"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestBuildPerformance::test_ivf_build_500",
            "value": 2.883783333265432,
            "unit": "iter/sec",
            "range": "stddev: 0.002862947723059504",
            "extra": "mean: 346.7666895999628 msec\nrounds: 5"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestHNSWSearchPerformance::test_our_ivf",
            "value": 220.7758265658705,
            "unit": "iter/sec",
            "range": "stddev: 0.00008178798361556304",
            "extra": "mean: 4.5294814000011945 msec\nrounds: 210"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestHNSWSearchPerformance::test_hnswlib_hnsw",
            "value": 30138.78750558715,
            "unit": "iter/sec",
            "range": "stddev: 0.0000036521719325232565",
            "extra": "mean: 33.17983511495342 usec\nrounds: 13931"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestHNSWBuildPerformance::test_our_ivf_build",
            "value": 0.08704532480575487,
            "unit": "iter/sec",
            "range": "stddev: 0.06551963143808054",
            "extra": "mean: 11.488267775800022 sec\nrounds: 5"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestHNSWBuildPerformance::test_hnswlib_build",
            "value": 13.37209577875056,
            "unit": "iter/sec",
            "range": "stddev: 0.007853214075632603",
            "extra": "mean: 74.78259328572027 msec\nrounds: 14"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestSpawnTeardown::test_ptyx",
            "value": 76.08162029893288,
            "unit": "iter/sec",
            "range": "stddev: 0.00038712359534443875",
            "extra": "mean: 13.143778958319926 msec\nrounds: 72"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestSpawnTeardown::test_ptyprocess",
            "value": 4.195507603342214,
            "unit": "iter/sec",
            "range": "stddev: 0.001478494226607871",
            "extra": "mean: 238.35018180002407 msec\nrounds: 5"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestEchoRoundTrip::test_ptyx",
            "value": 77.33322365715897,
            "unit": "iter/sec",
            "range": "stddev: 0.00028644546096584766",
            "extra": "mean: 12.931052821919018 msec\nrounds: 73"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestEchoRoundTrip::test_ptyprocess",
            "value": 4.202412810272185,
            "unit": "iter/sec",
            "range": "stddev: 0.0012087772068855565",
            "extra": "mean: 237.95853599999646 msec\nrounds: 5"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestBulkOutput::test_ptyx",
            "value": 74.73001159964268,
            "unit": "iter/sec",
            "range": "stddev: 0.0003327903179777838",
            "extra": "mean: 13.38150468057443 msec\nrounds: 72"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestBulkOutput::test_ptyprocess",
            "value": 4.1926220050846466,
            "unit": "iter/sec",
            "range": "stddev: 0.0007767667750989228",
            "extra": "mean: 238.51422779998757 msec\nrounds: 5"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestRsaVerify::test_pyjwt",
            "value": 11488.968824142532,
            "unit": "iter/sec",
            "range": "stddev: 0.000008377529132566008",
            "extra": "mean: 87.04001336470108 usec\nrounds: 2170"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestRsaVerify::test_zerodep",
            "value": 11794.123270019307,
            "unit": "iter/sec",
            "range": "stddev: 0.000008680915739506519",
            "extra": "mean: 84.78798950168705 usec\nrounds: 1524"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestRsaPssVerify::test_pyjwt",
            "value": 10355.531325757938,
            "unit": "iter/sec",
            "range": "stddev: 0.000008359675009793589",
            "extra": "mean: 96.5667495508067 usec\nrounds: 3885"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestRsaPssVerify::test_zerodep",
            "value": 9078.291216473172,
            "unit": "iter/sec",
            "range": "stddev: 0.00001152757325154179",
            "extra": "mean: 110.15288848472194 usec\nrounds: 4412"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestEcdsaVerify::test_pyjwt",
            "value": 7579.636672605185,
            "unit": "iter/sec",
            "range": "stddev: 0.000008501189890066211",
            "extra": "mean: 131.93244520733626 usec\nrounds: 3221"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestEcdsaVerify::test_zerodep",
            "value": 7054.110029211819,
            "unit": "iter/sec",
            "range": "stddev: 0.000010048201147466164",
            "extra": "mean: 141.76132720625193 usec\nrounds: 2558"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestHmacVerify::test_pyjwt",
            "value": 15593.377229007128,
            "unit": "iter/sec",
            "range": "stddev: 0.000007580287655509136",
            "extra": "mean: 64.12978954551161 usec\nrounds: 3787"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestHmacVerify::test_zerodep",
            "value": 36890.772326804145,
            "unit": "iter/sec",
            "range": "stddev: 0.000003716775867294529",
            "extra": "mean: 27.107049728894363 usec\nrounds: 925"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestHmacSign::test_pyjwt",
            "value": 31433.16470923825,
            "unit": "iter/sec",
            "range": "stddev: 0.00000489095629468021",
            "extra": "mean: 31.81353227554903 usec\nrounds: 6677"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestHmacSign::test_zerodep",
            "value": 62168.912187621354,
            "unit": "iter/sec",
            "range": "stddev: 0.000002274601067061459",
            "extra": "mean: 16.085209871166334 usec\nrounds: 15662"
          }
        ]
      }
    ]
  }
};
