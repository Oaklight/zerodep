window.BENCHMARK_DATA = {
  "lastUpdate": 1798103926848,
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
          "id": "b93605d340964de5c13aeecf57cfb601593268ad",
          "message": "release: v2026.12.24.1",
          "timestamp": "2026-12-24T09:00:59Z",
          "url": "https://github.com/Oaklight/zerodep/commit/b93605d340964de5c13aeecf57cfb601593268ad"
        },
        "date": 1798103925280,
        "tool": "pytest",
        "benches": [
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptSmall::test_pure_python",
            "value": 23250.922583379222,
            "unit": "iter/sec",
            "range": "stddev: 0.000003478888938030583",
            "extra": "mean: 43.00904604597685 usec\nrounds: 10989"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptSmall::test_openssl",
            "value": 279939.8051086319,
            "unit": "iter/sec",
            "range": "stddev: 7.001370613662473e-7",
            "extra": "mean: 3.5721965285070683 usec\nrounds: 1786"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptSmall::test_pycryptodome",
            "value": 186637.32307319157,
            "unit": "iter/sec",
            "range": "stddev: 0.000001211168803388759",
            "extra": "mean: 5.357985120735153 usec\nrounds: 17474"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptMedium::test_pure_python",
            "value": 469.37538028412126,
            "unit": "iter/sec",
            "range": "stddev: 0.00008161405116997639",
            "extra": "mean: 2.1304909503235603 msec\nrounds: 463"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptMedium::test_openssl",
            "value": 248598.49215485377,
            "unit": "iter/sec",
            "range": "stddev: 0.000001153253681413742",
            "extra": "mean: 4.022550544582921 usec\nrounds: 9823"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptMedium::test_pycryptodome",
            "value": 177872.26844341354,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012485807896520581",
            "extra": "mean: 5.622011844517122 usec\nrounds: 11651"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptLarge::test_pure_python",
            "value": 7.584926343898994,
            "unit": "iter/sec",
            "range": "stddev: 0.0003140344981391554",
            "extra": "mean: 131.84043650000098 msec\nrounds: 8"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptLarge::test_openssl",
            "value": 73431.83599216714,
            "unit": "iter/sec",
            "range": "stddev: 0.000001827277615316182",
            "extra": "mean: 13.618071596448555 usec\nrounds: 7654"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptLarge::test_pycryptodome",
            "value": 71523.22077143134,
            "unit": "iter/sec",
            "range": "stddev: 0.000001865138577631843",
            "extra": "mean: 13.98147327838782 usec\nrounds: 9468"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptSmall::test_pure_python",
            "value": 17851.899800594583,
            "unit": "iter/sec",
            "range": "stddev: 0.000003794455398748928",
            "extra": "mean: 56.01644705437421 usec\nrounds: 7876"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptSmall::test_openssl",
            "value": 273040.11983664404,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010249658831884205",
            "extra": "mean: 3.662465430348791 usec\nrounds: 9329"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptSmall::test_pycryptodome",
            "value": 176572.55918837132,
            "unit": "iter/sec",
            "range": "stddev: 0.000001324149853754966",
            "extra": "mean: 5.6633941570342134 usec\nrounds: 8489"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptMedium::test_pure_python",
            "value": 338.6656713368125,
            "unit": "iter/sec",
            "range": "stddev: 0.00003815533263507312",
            "extra": "mean: 2.9527645835868377 msec\nrounds: 329"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptMedium::test_openssl",
            "value": 243915.03920632735,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010153897297783688",
            "extra": "mean: 4.099788201883286 usec\nrounds: 9849"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptMedium::test_pycryptodome",
            "value": 166389.37598775295,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012151365327574863",
            "extra": "mean: 6.009999100384899 usec\nrounds: 14450"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptLarge::test_pure_python",
            "value": 5.172168226581754,
            "unit": "iter/sec",
            "range": "stddev: 0.00816066386294243",
            "extra": "mean: 193.34251250000278 msec\nrounds: 6"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptLarge::test_openssl",
            "value": 80407.61176782736,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018035502611114887",
            "extra": "mean: 12.436633522799385 usec\nrounds: 8448"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptLarge::test_pycryptodome",
            "value": 69778.05918573316,
            "unit": "iter/sec",
            "range": "stddev: 0.000001962075950748072",
            "extra": "mean: 14.331152394741016 usec\nrounds: 13780"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptSmall::test_pure_python",
            "value": 21147.875888725623,
            "unit": "iter/sec",
            "range": "stddev: 0.000011625900924175893",
            "extra": "mean: 47.28607285486865 usec\nrounds: 11969"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptSmall::test_openssl",
            "value": 176655.38452472963,
            "unit": "iter/sec",
            "range": "stddev: 0.0000031772198490442555",
            "extra": "mean: 5.660738859958226 usec\nrounds: 12702"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptSmall::test_pycryptodome",
            "value": 107422.25533034296,
            "unit": "iter/sec",
            "range": "stddev: 0.000004325385978656327",
            "extra": "mean: 9.309057950094402 usec\nrounds: 9698"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptMedium::test_pure_python",
            "value": 427.18368163646545,
            "unit": "iter/sec",
            "range": "stddev: 0.0003110672772835575",
            "extra": "mean: 2.340913389222117 msec\nrounds: 167"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptMedium::test_openssl",
            "value": 215536.07070879318,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012611648041658286",
            "extra": "mean: 4.639594647482841 usec\nrounds: 8706"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptMedium::test_pycryptodome",
            "value": 128660.98288957874,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014514485365004121",
            "extra": "mean: 7.772364065166784 usec\nrounds: 13992"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptLarge::test_pure_python",
            "value": 7.151533638879676,
            "unit": "iter/sec",
            "range": "stddev: 0.0006690120727787762",
            "extra": "mean: 139.8301470000014 msec\nrounds: 8"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptLarge::test_openssl",
            "value": 23721.716761215877,
            "unit": "iter/sec",
            "range": "stddev: 0.0000033554194412660977",
            "extra": "mean: 42.15546497186758 usec\nrounds: 6923"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptLarge::test_pycryptodome",
            "value": 14123.436242532203,
            "unit": "iter/sec",
            "range": "stddev: 0.000003987635358527386",
            "extra": "mean: 70.80429881423171 usec\nrounds: 6325"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptSmall::test_pure_python",
            "value": 17430.298769281017,
            "unit": "iter/sec",
            "range": "stddev: 0.000004111402676790445",
            "extra": "mean: 57.371363121003405 usec\nrounds: 9702"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptSmall::test_openssl",
            "value": 260219.65820933392,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010119866630121954",
            "extra": "mean: 3.8429072072469985 usec\nrounds: 9990"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptSmall::test_pycryptodome",
            "value": 151283.41431139334,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012814690040645978",
            "extra": "mean: 6.6101099353935515 usec\nrounds: 9451"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptMedium::test_pure_python",
            "value": 325.54860920619194,
            "unit": "iter/sec",
            "range": "stddev: 0.00011511375027570077",
            "extra": "mean: 3.0717378963417175 msec\nrounds: 328"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptMedium::test_openssl",
            "value": 235896.28124311526,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014889859019122306",
            "extra": "mean: 4.239151184284239 usec\nrounds: 10808"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptMedium::test_pycryptodome",
            "value": 125195.96365407688,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016712812504974611",
            "extra": "mean: 7.987477957061405 usec\nrounds: 16604"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptLarge::test_pure_python",
            "value": 5.325983844895576,
            "unit": "iter/sec",
            "range": "stddev: 0.0006150668948235846",
            "extra": "mean: 187.75873700000054 msec\nrounds: 6"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptLarge::test_openssl",
            "value": 70085.68563179509,
            "unit": "iter/sec",
            "range": "stddev: 0.0000025799870182513",
            "extra": "mean: 14.268248801240803 usec\nrounds: 7299"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptLarge::test_pycryptodome",
            "value": 12584.212952077034,
            "unit": "iter/sec",
            "range": "stddev: 0.000008100417690393415",
            "extra": "mean: 79.46464382064906 usec\nrounds: 6376"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptSmall::test_pure_python",
            "value": 22409.119593943942,
            "unit": "iter/sec",
            "range": "stddev: 0.000003905061793074907",
            "extra": "mean: 44.62468932827909 usec\nrounds: 9811"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptSmall::test_openssl",
            "value": 242365.22230831088,
            "unit": "iter/sec",
            "range": "stddev: 9.336033991645953e-7",
            "extra": "mean: 4.126004508715809 usec\nrounds: 8650"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptSmall::test_pycryptodome",
            "value": 138816.00807721648,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014531809828195734",
            "extra": "mean: 7.203780124866791 usec\nrounds: 11693"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptMedium::test_pure_python",
            "value": 459.44688764437444,
            "unit": "iter/sec",
            "range": "stddev: 0.000052214548680157845",
            "extra": "mean: 2.176530142857404 msec\nrounds: 420"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptMedium::test_openssl",
            "value": 220095.66795971687,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011873447866120212",
            "extra": "mean: 4.543478793880784 usec\nrounds: 15255"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptMedium::test_pycryptodome",
            "value": 119014.64431489588,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017479698238747412",
            "extra": "mean: 8.402327341786123 usec\nrounds: 11850"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptLarge::test_pure_python",
            "value": 7.234362396666951,
            "unit": "iter/sec",
            "range": "stddev: 0.00023529264798611126",
            "extra": "mean: 138.22918249999816 msec\nrounds: 8"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptLarge::test_openssl",
            "value": 72194.19630860533,
            "unit": "iter/sec",
            "range": "stddev: 0.0000022607714722576033",
            "extra": "mean: 13.851528947359485 usec\nrounds: 8740"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptLarge::test_pycryptodome",
            "value": 18128.700387664663,
            "unit": "iter/sec",
            "range": "stddev: 0.000004078667894998796",
            "extra": "mean: 55.16115212982566 usec\nrounds: 6902"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptSmall::test_pure_python",
            "value": 6743.793334547044,
            "unit": "iter/sec",
            "range": "stddev: 0.000024920864222323718",
            "extra": "mean: 148.2844966314743 usec\nrounds: 4750"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptSmall::test_openssl",
            "value": 189496.80200482337,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013466411152120233",
            "extra": "mean: 5.277133911603144 usec\nrounds: 6340"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptSmall::test_pycryptodome",
            "value": 29933.893671245773,
            "unit": "iter/sec",
            "range": "stddev: 0.0000051458628515819355",
            "extra": "mean: 33.40694702074762 usec\nrounds: 7871"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptMedium::test_pure_python",
            "value": 287.77223296691943,
            "unit": "iter/sec",
            "range": "stddev: 0.000278876442634663",
            "extra": "mean: 3.474970429530475 msec\nrounds: 298"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptMedium::test_openssl",
            "value": 184461.4113857409,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014201144476838476",
            "extra": "mean: 5.421188054930503 usec\nrounds: 9912"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptMedium::test_pycryptodome",
            "value": 30808.459890397837,
            "unit": "iter/sec",
            "range": "stddev: 0.000003939312807194844",
            "extra": "mean: 32.45861700187334 usec\nrounds: 6564"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptLarge::test_pure_python",
            "value": 4.866178244268854,
            "unit": "iter/sec",
            "range": "stddev: 0.000663270649293503",
            "extra": "mean: 205.5000761999935 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptLarge::test_openssl",
            "value": 82141.15647233359,
            "unit": "iter/sec",
            "range": "stddev: 0.0000021641406503646604",
            "extra": "mean: 12.174165095141014 usec\nrounds: 6257"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptLarge::test_pycryptodome",
            "value": 11445.629231621146,
            "unit": "iter/sec",
            "range": "stddev: 0.000006433274441534039",
            "extra": "mean: 87.36959583115565 usec\nrounds: 4174"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptSmall::test_pure_python",
            "value": 6857.46610128465,
            "unit": "iter/sec",
            "range": "stddev: 0.00000830426738899211",
            "extra": "mean: 145.8264591074922 usec\nrounds: 4683"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptSmall::test_openssl",
            "value": 201058.54617646695,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012725448710388715",
            "extra": "mean: 4.973675673165918 usec\nrounds: 11214"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptSmall::test_pycryptodome",
            "value": 23622.150209063348,
            "unit": "iter/sec",
            "range": "stddev: 0.0000049835451594858605",
            "extra": "mean: 42.333148809472895 usec\nrounds: 2688"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptMedium::test_pure_python",
            "value": 295.45871631111527,
            "unit": "iter/sec",
            "range": "stddev: 0.00008327639116703596",
            "extra": "mean: 3.3845676055365024 msec\nrounds: 289"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptMedium::test_openssl",
            "value": 180621.59082476993,
            "unit": "iter/sec",
            "range": "stddev: 0.000001336630556637831",
            "extra": "mean: 5.536436676444458 usec\nrounds: 10928"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptMedium::test_pycryptodome",
            "value": 22678.19073717837,
            "unit": "iter/sec",
            "range": "stddev: 0.0000047442044566511535",
            "extra": "mean: 44.09522838877139 usec\nrounds: 4847"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptLarge::test_pure_python",
            "value": 4.663854218304473,
            "unit": "iter/sec",
            "range": "stddev: 0.006579050836278107",
            "extra": "mean: 214.41493519999995 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptLarge::test_openssl",
            "value": 84339.40187763155,
            "unit": "iter/sec",
            "range": "stddev: 0.000002030210160289903",
            "extra": "mean: 11.856854302226434 usec\nrounds: 8147"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptLarge::test_pycryptodome",
            "value": 10244.566057000911,
            "unit": "iter/sec",
            "range": "stddev: 0.0000068725758712523975",
            "extra": "mean: 97.61272409548495 usec\nrounds: 4063"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestSingleInsertSelect::test_zerodep",
            "value": 428.8296586049563,
            "unit": "iter/sec",
            "range": "stddev: 0.0009350220232338576",
            "extra": "mean: 2.331928260869693 msec\nrounds: 46"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestSingleInsertSelect::test_aiosqlite",
            "value": 448.7284486552712,
            "unit": "iter/sec",
            "range": "stddev: 0.0009983329282026528",
            "extra": "mean: 2.2285192815315233 msec\nrounds: 444"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestBulkInsert::test_zerodep",
            "value": 399.5068306376042,
            "unit": "iter/sec",
            "range": "stddev: 0.0013093559563200276",
            "extra": "mean: 2.503086113456488 msec\nrounds: 379"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestBulkInsert::test_aiosqlite",
            "value": 359.1550702918459,
            "unit": "iter/sec",
            "range": "stddev: 0.0025185801951650363",
            "extra": "mean: 2.784312634616044 msec\nrounds: 364"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestBulkSelect::test_zerodep",
            "value": 1050.3981441987498,
            "unit": "iter/sec",
            "range": "stddev: 0.0001739807728173944",
            "extra": "mean: 952.0199607386077 usec\nrounds: 866"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestBulkSelect::test_aiosqlite",
            "value": 1116.8968444370678,
            "unit": "iter/sec",
            "range": "stddev: 0.00011182050038287267",
            "extra": "mean: 895.3378326572446 usec\nrounds: 986"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestCursorIteration::test_zerodep",
            "value": 21.04759814940199,
            "unit": "iter/sec",
            "range": "stddev: 0.005428268261031865",
            "extra": "mean: 47.511359391304815 msec\nrounds: 23"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestCursorIteration::test_aiosqlite",
            "value": 405.56262873222556,
            "unit": "iter/sec",
            "range": "stddev: 0.00017217299871914472",
            "extra": "mean: 2.4657104209181324 msec\nrounds: 392"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestExecuteInsert::test_zerodep",
            "value": 111.10898985159383,
            "unit": "iter/sec",
            "range": "stddev: 0.002347426035605645",
            "extra": "mean: 9.000171825301273 msec\nrounds: 166"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestExecuteInsert::test_aiosqlite",
            "value": 110.1474788746364,
            "unit": "iter/sec",
            "range": "stddev: 0.001620826187990611",
            "extra": "mean: 9.0787370733936 msec\nrounds: 109"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeRowInsert::test_zerodep",
            "value": 41.19564715831408,
            "unit": "iter/sec",
            "range": "stddev: 0.0036270016651987333",
            "extra": "mean: 24.274409287879838 msec\nrounds: 66"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeRowInsert::test_aiosqlite",
            "value": 45.425855472624654,
            "unit": "iter/sec",
            "range": "stddev: 0.0035127134552321664",
            "extra": "mean: 22.01389472131434 msec\nrounds: 61"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeRowSelect::test_zerodep",
            "value": 733.864103874571,
            "unit": "iter/sec",
            "range": "stddev: 0.00024434243335551124",
            "extra": "mean: 1.3626501074522044 msec\nrounds: 577"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeRowSelect::test_aiosqlite",
            "value": 839.2778066127429,
            "unit": "iter/sec",
            "range": "stddev: 0.00013875340780065753",
            "extra": "mean: 1.1915005879113123 msec\nrounds: 546"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeResultFetchall::test_zerodep",
            "value": 208.95080914832064,
            "unit": "iter/sec",
            "range": "stddev: 0.00027297260035871995",
            "extra": "mean: 4.785815398734182 msec\nrounds: 158"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeResultFetchall::test_aiosqlite",
            "value": 219.92139209931977,
            "unit": "iter/sec",
            "range": "stddev: 0.00021995869421509524",
            "extra": "mean: 4.547079256157059 msec\nrounds: 203"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeResultIteration::test_zerodep",
            "value": 2.5468592157365357,
            "unit": "iter/sec",
            "range": "stddev: 0.0407691277669234",
            "extra": "mean: 392.64047020000135 msec\nrounds: 5"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeResultIteration::test_aiosqlite",
            "value": 54.19160946375635,
            "unit": "iter/sec",
            "range": "stddev: 0.0025879451054664363",
            "extra": "mean: 18.453041160713365 msec\nrounds: 56"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestConcurrentTasks::test_zerodep",
            "value": 7.2897808933704455,
            "unit": "iter/sec",
            "range": "stddev: 0.0008629963425839818",
            "extra": "mean: 137.17833424999526 msec\nrounds: 8"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestConcurrentTasks::test_aiosqlite",
            "value": 7.275797143201653,
            "unit": "iter/sec",
            "range": "stddev: 0.0015007772745604774",
            "extra": "mean: 137.4419847499979 msec\nrounds: 8"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestMixedReadWrite::test_zerodep",
            "value": 23.635565298590524,
            "unit": "iter/sec",
            "range": "stddev: 0.006784225812459245",
            "extra": "mean: 42.309121333333785 msec\nrounds: 27"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestMixedReadWrite::test_aiosqlite",
            "value": 22.30758728073794,
            "unit": "iter/sec",
            "range": "stddev: 0.007456281415374563",
            "extra": "mean: 44.82779726086629 msec\nrounds: 23"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeShort::test_zerodep",
            "value": 725.7892537288418,
            "unit": "iter/sec",
            "range": "stddev: 0.000033979339506212925",
            "extra": "mean: 1.3778104248063232 msec\nrounds: 645"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeShort::test_qrcode",
            "value": 997.8790760297354,
            "unit": "iter/sec",
            "range": "stddev: 0.000015703931503841637",
            "extra": "mean: 1.0021254318496216 msec\nrounds: 741"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeURL::test_zerodep",
            "value": 315.9516665736244,
            "unit": "iter/sec",
            "range": "stddev: 0.000033873470504150166",
            "extra": "mean: 3.165041067339886 msec\nrounds: 297"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeURL::test_qrcode",
            "value": 347.0668422020182,
            "unit": "iter/sec",
            "range": "stddev: 0.00004190840708238466",
            "extra": "mean: 2.8812893610214916 msec\nrounds: 313"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeLong::test_zerodep",
            "value": 153.59097559932434,
            "unit": "iter/sec",
            "range": "stddev: 0.00014604117639192715",
            "extra": "mean: 6.510799193103107 msec\nrounds: 145"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeLong::test_qrcode",
            "value": 139.73856235410653,
            "unit": "iter/sec",
            "range": "stddev: 0.00042068836315851976",
            "extra": "mean: 7.156220753623724 msec\nrounds: 138"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeNumeric::test_zerodep",
            "value": 384.9790495848499,
            "unit": "iter/sec",
            "range": "stddev: 0.000044926587546956424",
            "extra": "mean: 2.597543947075485 msec\nrounds: 359"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeNumeric::test_qrcode",
            "value": 380.24072052888823,
            "unit": "iter/sec",
            "range": "stddev: 0.00012366472795272197",
            "extra": "mean: 2.62991296305422 msec\nrounds: 406"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeBinary::test_zerodep",
            "value": 47.763655206518074,
            "unit": "iter/sec",
            "range": "stddev: 0.00023099055683028466",
            "extra": "mean: 20.936421127659738 msec\nrounds: 47"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeBinary::test_qrcode",
            "value": 37.89896272405901,
            "unit": "iter/sec",
            "range": "stddev: 0.0008989541859079387",
            "extra": "mean: 26.38594642499754 msec\nrounds: 40"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeHighEcc::test_zerodep",
            "value": 259.4312113643074,
            "unit": "iter/sec",
            "range": "stddev: 0.00010805800030307918",
            "extra": "mean: 3.854586326530102 msec\nrounds: 245"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeHighEcc::test_qrcode",
            "value": 279.4390975480498,
            "unit": "iter/sec",
            "range": "stddev: 0.00004183104856815898",
            "extra": "mean: 3.5785973000004025 msec\nrounds: 270"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeLargeData::test_zerodep",
            "value": 48.51772421989851,
            "unit": "iter/sec",
            "range": "stddev: 0.00011574893625237881",
            "extra": "mean: 20.611024446811776 msec\nrounds: 47"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeLargeData::test_qrcode",
            "value": 35.892566854819215,
            "unit": "iter/sec",
            "range": "stddev: 0.00025022452382794875",
            "extra": "mean: 27.860921846154678 msec\nrounds: 39"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncGet::test_zerodep",
            "value": 1786.4250405493121,
            "unit": "iter/sec",
            "range": "stddev: 0.00010315735683557345",
            "extra": "mean: 559.7771959648011 usec\nrounds: 694"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncGet::test_httpx",
            "value": 211.29513904843392,
            "unit": "iter/sec",
            "range": "stddev: 0.00183004813682618",
            "extra": "mean: 4.732716542857978 msec\nrounds: 35"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncPostJSON::test_zerodep",
            "value": 1657.0312017638712,
            "unit": "iter/sec",
            "range": "stddev: 0.00012182877622243863",
            "extra": "mean: 603.4889378881479 usec\nrounds: 1288"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncPostJSON::test_httpx",
            "value": 173.01330983207947,
            "unit": "iter/sec",
            "range": "stddev: 0.010331931248011603",
            "extra": "mean: 5.779902141462783 msec\nrounds: 205"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncClientGet::test_zerodep",
            "value": 1783.8017648037105,
            "unit": "iter/sec",
            "range": "stddev: 0.00009169534886089066",
            "extra": "mean: 560.6004096032723 usec\nrounds: 1333"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncClientGet::test_httpx",
            "value": 1253.9241025586562,
            "unit": "iter/sec",
            "range": "stddev: 0.0001889530324170441",
            "extra": "mean: 797.4964337630012 usec\nrounds: 853"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncGet::test_zerodep",
            "value": 1114.1387389232834,
            "unit": "iter/sec",
            "range": "stddev: 0.00015785615068311199",
            "extra": "mean: 897.5542857134756 usec\nrounds: 672"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncGet::test_httpx",
            "value": 91.7526624911442,
            "unit": "iter/sec",
            "range": "stddev: 0.0016069320938711608",
            "extra": "mean: 10.898866287357254 msec\nrounds: 87"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncPostJSON::test_zerodep",
            "value": 1058.972368394762,
            "unit": "iter/sec",
            "range": "stddev: 0.00014486029226120874",
            "extra": "mean: 944.3117024062158 usec\nrounds: 914"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncPostJSON::test_httpx",
            "value": 89.24461717532814,
            "unit": "iter/sec",
            "range": "stddev: 0.0017012445895873546",
            "extra": "mean: 11.205157595504282 msec\nrounds: 89"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncStreaming::test_zerodep",
            "value": 1820.809921607964,
            "unit": "iter/sec",
            "range": "stddev: 0.00009664041533565851",
            "extra": "mean: 549.2061461950385 usec\nrounds: 1327"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncStreaming::test_httpx",
            "value": 213.58113806771976,
            "unit": "iter/sec",
            "range": "stddev: 0.0018975924022955589",
            "extra": "mean: 4.682061389161302 msec\nrounds: 203"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncStreaming::test_zerodep",
            "value": 1079.7951155434557,
            "unit": "iter/sec",
            "range": "stddev: 0.0000744901405731371",
            "extra": "mean: 926.1016146537252 usec\nrounds: 737"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncStreaming::test_httpx",
            "value": 91.48579342910323,
            "unit": "iter/sec",
            "range": "stddev: 0.0016252106431487153",
            "extra": "mean: 10.930658876287154 msec\nrounds: 97"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncFileUpload::test_zerodep",
            "value": 1210.0837119230912,
            "unit": "iter/sec",
            "range": "stddev: 0.00014120301697455963",
            "extra": "mean: 826.3891085772723 usec\nrounds: 921"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncFileUpload::test_httpx",
            "value": 187.71374937824487,
            "unit": "iter/sec",
            "range": "stddev: 0.001914207845670573",
            "extra": "mean: 5.3272602742859885 msec\nrounds: 175"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncFileUpload::test_zerodep",
            "value": 870.097871962713,
            "unit": "iter/sec",
            "range": "stddev: 0.00014707669057196655",
            "extra": "mean: 1.149295995569167 msec\nrounds: 677"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncFileUpload::test_httpx",
            "value": 88.88283035632297,
            "unit": "iter/sec",
            "range": "stddev: 0.0015613953531839516",
            "extra": "mean: 11.250766835294211 msec\nrounds: 85"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncGzipDecompression::test_zerodep",
            "value": 1678.356946487994,
            "unit": "iter/sec",
            "range": "stddev: 0.000051781478407413177",
            "extra": "mean: 595.8208127851028 usec\nrounds: 1095"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncGzipDecompression::test_httpx",
            "value": 209.9371571563036,
            "unit": "iter/sec",
            "range": "stddev: 0.0019261446463725265",
            "extra": "mean: 4.763330196261895 msec\nrounds: 214"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncClientGet::test_zerodep",
            "value": 1125.8040170076997,
            "unit": "iter/sec",
            "range": "stddev: 0.00013115698551172136",
            "extra": "mean: 888.2540698850258 usec\nrounds: 787"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncClientGet::test_httpx",
            "value": 81.78885547520235,
            "unit": "iter/sec",
            "range": "stddev: 0.0019493015521099511",
            "extra": "mean: 12.22660464179244 msec\nrounds: 67"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5Get::test_zerodep",
            "value": 934.918704205884,
            "unit": "iter/sec",
            "range": "stddev: 0.00015364776673398872",
            "extra": "mean: 1.0696117165068335 msec\nrounds: 836"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5Get::test_httpx",
            "value": 111.30516189421822,
            "unit": "iter/sec",
            "range": "stddev: 0.0019102889553286938",
            "extra": "mean: 8.984309289719882 msec\nrounds: 107"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5PostJSON::test_zerodep",
            "value": 23.813619374063087,
            "unit": "iter/sec",
            "range": "stddev: 0.00008766205209567524",
            "extra": "mean: 41.99277666666509 msec\nrounds: 24"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5PostJSON::test_httpx",
            "value": 108.9767924288379,
            "unit": "iter/sec",
            "range": "stddev: 0.0020087368521207734",
            "extra": "mean: 9.176265677419368 msec\nrounds: 93"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncSocks5Get::test_zerodep",
            "value": 632.4216272232514,
            "unit": "iter/sec",
            "range": "stddev: 0.00017795551945991878",
            "extra": "mean: 1.5812235966544352 msec\nrounds: 538"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncSocks5Get::test_httpx",
            "value": 60.06744822011781,
            "unit": "iter/sec",
            "range": "stddev: 0.0024889353521785835",
            "extra": "mean: 16.647952087717947 msec\nrounds: 57"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5Streaming::test_zerodep",
            "value": 922.440673213747,
            "unit": "iter/sec",
            "range": "stddev: 0.00014095543768294542",
            "extra": "mean: 1.0840805582824522 msec\nrounds: 815"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5Streaming::test_httpx",
            "value": 105.6335800565074,
            "unit": "iter/sec",
            "range": "stddev: 0.001935249138859853",
            "extra": "mean: 9.466686630000254 msec\nrounds: 100"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncGet::test_zerodep[N=10]",
            "value": 22.130723326459094,
            "unit": "iter/sec",
            "range": "stddev: 0.196166525474879",
            "extra": "mean: 45.1860513209895 msec\nrounds: 81"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncGet::test_zerodep[N=50]",
            "value": 0.8979071559715884,
            "unit": "iter/sec",
            "range": "stddev: 0.10098464812775378",
            "extra": "mean: 1.1137008914000035 sec\nrounds: 5"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncGet::test_httpx[N=10]",
            "value": 18.05700146517048,
            "unit": "iter/sec",
            "range": "stddev: 0.004642332466189728",
            "extra": "mean: 55.380180476191754 msec\nrounds: 21"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncGet::test_httpx[N=50]",
            "value": 0.8403892847681643,
            "unit": "iter/sec",
            "range": "stddev: 0.09975620417045442",
            "extra": "mean: 1.1899247386000014 sec\nrounds: 5"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConnectionPoolReuse::test_zerodep",
            "value": 17.309192390053493,
            "unit": "iter/sec",
            "range": "stddev: 0.0012511538144970935",
            "extra": "mean: 57.77277052941171 msec\nrounds: 17"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConnectionPoolReuse::test_httpx",
            "value": 12.145096717487759,
            "unit": "iter/sec",
            "range": "stddev: 0.002224434209051894",
            "extra": "mean: 82.33775516666715 msec\nrounds: 12"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncPost::test_zerodep",
            "value": 41.945949847223126,
            "unit": "iter/sec",
            "range": "stddev: 0.13044706544496568",
            "extra": "mean: 23.84020396825514 msec\nrounds: 126"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncPost::test_httpx",
            "value": 8.914747555942657,
            "unit": "iter/sec",
            "range": "stddev: 0.24329170354984117",
            "extra": "mean: 112.1736755555563 msec\nrounds: 18"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseSmall::test_zerodep",
            "value": 61303.71174795192,
            "unit": "iter/sec",
            "range": "stddev: 0.0000023943928747339656",
            "extra": "mean: 16.312225989047207 usec\nrounds: 17846"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseSmall::test_python_dotenv",
            "value": 1376.1734106991773,
            "unit": "iter/sec",
            "range": "stddev: 0.00001956385392956274",
            "extra": "mean: 726.6526094934075 usec\nrounds: 927"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseMedium::test_zerodep",
            "value": 8525.322752058812,
            "unit": "iter/sec",
            "range": "stddev: 0.000006517458596391005",
            "extra": "mean: 117.29761195944239 usec\nrounds: 3863"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseMedium::test_python_dotenv",
            "value": 263.36855230398635,
            "unit": "iter/sec",
            "range": "stddev: 0.00007410955907504169",
            "extra": "mean: 3.796960537816132 msec\nrounds: 238"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseLarge::test_zerodep",
            "value": 1262.9761881367754,
            "unit": "iter/sec",
            "range": "stddev: 0.00001545902199358331",
            "extra": "mean: 791.7805651389715 usec\nrounds: 1113"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseLarge::test_python_dotenv",
            "value": 25.745393021093534,
            "unit": "iter/sec",
            "range": "stddev: 0.00021214220114891156",
            "extra": "mean: 38.841900730771016 msec\nrounds: 26"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadSmall::test_zerodep",
            "value": 43380.91675025324,
            "unit": "iter/sec",
            "range": "stddev: 0.0000028217774378127993",
            "extra": "mean: 23.051610590828805 usec\nrounds: 15693"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadSmall::test_pyyaml",
            "value": 5807.610984314288,
            "unit": "iter/sec",
            "range": "stddev: 0.000010898744193902267",
            "extra": "mean: 172.18784155841172 usec\nrounds: 2695"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadMedium::test_zerodep",
            "value": 6450.536251086653,
            "unit": "iter/sec",
            "range": "stddev: 0.000007734859677448856",
            "extra": "mean: 155.02587088500445 usec\nrounds: 3524"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadMedium::test_pyyaml",
            "value": 924.7842905585785,
            "unit": "iter/sec",
            "range": "stddev: 0.00003120510309195244",
            "extra": "mean: 1.0813332473413777 msec\nrounds: 752"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadLarge::test_zerodep",
            "value": 302.35961267295886,
            "unit": "iter/sec",
            "range": "stddev: 0.00010761757375271137",
            "extra": "mean: 3.3073200192303123 msec\nrounds: 260"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadLarge::test_pyyaml",
            "value": 38.37529685772402,
            "unit": "iter/sec",
            "range": "stddev: 0.005253372735916114",
            "extra": "mean: 26.058430341463907 msec\nrounds: 41"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpSmall::test_zerodep",
            "value": 83050.76710598926,
            "unit": "iter/sec",
            "range": "stddev: 0.0000020285095058717153",
            "extra": "mean: 12.040827976023406 usec\nrounds: 16271"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpSmall::test_pyyaml",
            "value": 9844.001336178573,
            "unit": "iter/sec",
            "range": "stddev: 0.0000063185269104627825",
            "extra": "mean: 101.58470786922896 usec\nrounds: 2783"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpMedium::test_zerodep",
            "value": 12865.950555423675,
            "unit": "iter/sec",
            "range": "stddev: 0.000005653674127358378",
            "extra": "mean: 77.72453311492382 usec\nrounds: 7323"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpMedium::test_pyyaml",
            "value": 1766.6836033903012,
            "unit": "iter/sec",
            "range": "stddev: 0.000020387796553574158",
            "extra": "mean: 566.0323093965326 usec\nrounds: 1309"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpLarge::test_zerodep",
            "value": 607.0648809427684,
            "unit": "iter/sec",
            "range": "stddev: 0.00005587923772782772",
            "extra": "mean: 1.6472703847519652 msec\nrounds: 564"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpLarge::test_pyyaml",
            "value": 75.40297369852281,
            "unit": "iter/sec",
            "range": "stddev: 0.0161340111271086",
            "extra": "mean: 13.262076426829179 msec\nrounds: 82"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadGithubActions::test_zerodep",
            "value": 1640.144194336778,
            "unit": "iter/sec",
            "range": "stddev: 0.00002582447263186891",
            "extra": "mean: 609.7024904596076 usec\nrounds: 1415"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadGithubActions::test_pyyaml",
            "value": 270.9619329039416,
            "unit": "iter/sec",
            "range": "stddev: 0.00006634098188503104",
            "extra": "mean: 3.6905553089426357 msec\nrounds: 246"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadDockerCompose::test_zerodep",
            "value": 1423.420064945,
            "unit": "iter/sec",
            "range": "stddev: 0.00001745157265414524",
            "extra": "mean: 702.5333031529518 usec\nrounds: 1237"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadDockerCompose::test_pyyaml",
            "value": 240.60928802554733,
            "unit": "iter/sec",
            "range": "stddev: 0.00008011227389023693",
            "extra": "mean: 4.156115535713743 msec\nrounds: 224"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadK8sDeployment::test_zerodep",
            "value": 699.9197918165717,
            "unit": "iter/sec",
            "range": "stddev: 0.0000270619992233308",
            "extra": "mean: 1.4287351374999702 msec\nrounds: 640"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadK8sDeployment::test_pyyaml",
            "value": 110.31349812613738,
            "unit": "iter/sec",
            "range": "stddev: 0.00014215259276408016",
            "extra": "mean: 9.065073785046282 msec\nrounds: 107"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpGithubActions::test_zerodep",
            "value": 3577.883098936998,
            "unit": "iter/sec",
            "range": "stddev: 0.000012745833795315988",
            "extra": "mean: 279.4948779341347 usec\nrounds: 2556"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpGithubActions::test_pyyaml",
            "value": 524.5155129758928,
            "unit": "iter/sec",
            "range": "stddev: 0.000030196748678412394",
            "extra": "mean: 1.906521304444166 msec\nrounds: 450"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpDockerCompose::test_zerodep",
            "value": 3234.1452608662635,
            "unit": "iter/sec",
            "range": "stddev: 0.000018774597780298576",
            "extra": "mean: 309.2007066287897 usec\nrounds: 2444"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpDockerCompose::test_pyyaml",
            "value": 446.70118520715846,
            "unit": "iter/sec",
            "range": "stddev: 0.0001582958449402212",
            "extra": "mean: 2.2386329678893695 msec\nrounds: 436"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpK8sDeployment::test_zerodep",
            "value": 2045.2129177937657,
            "unit": "iter/sec",
            "range": "stddev: 0.000023607236065504204",
            "extra": "mean: 488.9466477058686 usec\nrounds: 1635"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpK8sDeployment::test_pyyaml",
            "value": 308.01382782699613,
            "unit": "iter/sec",
            "range": "stddev: 0.00006864704844143319",
            "extra": "mean: 3.2466074885497536 msec\nrounds: 262"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[100B]",
            "value": 45529.62437152211,
            "unit": "iter/sec",
            "range": "stddev: 0.0000026070977778989614",
            "extra": "mean: 21.963721726320244 usec\nrounds: 19488"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[500B]",
            "value": 9554.154792670675,
            "unit": "iter/sec",
            "range": "stddev: 0.00001063819118780925",
            "extra": "mean: 104.66650600711796 usec\nrounds: 7824"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[1KB]",
            "value": 4820.875860711784,
            "unit": "iter/sec",
            "range": "stddev: 0.000008300548655556158",
            "extra": "mean: 207.43118655047755 usec\nrounds: 4015"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[5KB]",
            "value": 896.6340741429372,
            "unit": "iter/sec",
            "range": "stddev: 0.00009908772947202058",
            "extra": "mean: 1.1152821745658805 msec\nrounds: 865"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[10KB]",
            "value": 466.6032726447484,
            "unit": "iter/sec",
            "range": "stddev: 0.00007088073859722915",
            "extra": "mean: 2.1431482774047255 msec\nrounds: 447"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[50KB]",
            "value": 90.62649040070056,
            "unit": "iter/sec",
            "range": "stddev: 0.00033720298544203975",
            "extra": "mean: 11.034301290699323 msec\nrounds: 86"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[100KB]",
            "value": 39.025578144423655,
            "unit": "iter/sec",
            "range": "stddev: 0.022838172303849474",
            "extra": "mean: 25.624220000002474 msec\nrounds: 45"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[500KB]",
            "value": 6.540794569445022,
            "unit": "iter/sec",
            "range": "stddev: 0.06542479966302368",
            "extra": "mean: 152.8866240000026 msec\nrounds: 9"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[100B]",
            "value": 7207.978923467589,
            "unit": "iter/sec",
            "range": "stddev: 0.000008115538800435276",
            "extra": "mean: 138.7351448468059 usec\nrounds: 3590"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[500B]",
            "value": 1669.6498747598596,
            "unit": "iter/sec",
            "range": "stddev: 0.00004329205517804239",
            "extra": "mean: 598.9279639504222 usec\nrounds: 1387"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[1KB]",
            "value": 848.7656916648189,
            "unit": "iter/sec",
            "range": "stddev: 0.000031468602382928225",
            "extra": "mean: 1.1781814578750718 msec\nrounds: 819"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[5KB]",
            "value": 168.4920833663909,
            "unit": "iter/sec",
            "range": "stddev: 0.00008458342183137171",
            "extra": "mean: 5.9349969447850635 msec\nrounds: 163"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[10KB]",
            "value": 84.40488736066699,
            "unit": "iter/sec",
            "range": "stddev: 0.00007853011113507527",
            "extra": "mean: 11.847655168674557 msec\nrounds: 83"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[50KB]",
            "value": 12.702976765286264,
            "unit": "iter/sec",
            "range": "stddev: 0.0498032997985556",
            "extra": "mean: 78.72170582352985 msec\nrounds: 17"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[100KB]",
            "value": 6.505925959744297,
            "unit": "iter/sec",
            "range": "stddev: 0.06587970985272695",
            "extra": "mean: 153.70602219999796 msec\nrounds: 5"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[500KB]",
            "value": 1.223643313137008,
            "unit": "iter/sec",
            "range": "stddev: 0.07145262863760558",
            "extra": "mean: 817.2316142000057 msec\nrounds: 5"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[100B]",
            "value": 78917.86433250144,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016701218093778747",
            "extra": "mean: 12.671402203520618 usec\nrounds: 24505"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[500B]",
            "value": 16965.630838544013,
            "unit": "iter/sec",
            "range": "stddev: 0.000004881660148591154",
            "extra": "mean: 58.942694764294416 usec\nrounds: 10772"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[1KB]",
            "value": 8646.937448046141,
            "unit": "iter/sec",
            "range": "stddev: 0.0000064355480390252305",
            "extra": "mean: 115.64788180883158 usec\nrounds: 7454"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[5KB]",
            "value": 1737.729872271226,
            "unit": "iter/sec",
            "range": "stddev: 0.000021678010873574883",
            "extra": "mean: 575.4634341947477 usec\nrounds: 1626"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[10KB]",
            "value": 824.6926759665372,
            "unit": "iter/sec",
            "range": "stddev: 0.00008720586095381527",
            "extra": "mean: 1.2125729124828266 msec\nrounds: 777"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[50KB]",
            "value": 167.4911305910345,
            "unit": "iter/sec",
            "range": "stddev: 0.00010040245475078914",
            "extra": "mean: 5.970465399996101 msec\nrounds: 150"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[100KB]",
            "value": 84.28387716846541,
            "unit": "iter/sec",
            "range": "stddev: 0.00018165390151400404",
            "extra": "mean: 11.864665385542414 msec\nrounds: 83"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[500KB]",
            "value": 16.61595652668282,
            "unit": "iter/sec",
            "range": "stddev: 0.0003856283834619149",
            "extra": "mean: 60.18311364706238 msec\nrounds: 17"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[100B]",
            "value": 11599.121448745707,
            "unit": "iter/sec",
            "range": "stddev: 0.000006240795618506015",
            "extra": "mean: 86.21342611324557 usec\nrounds: 4940"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[500B]",
            "value": 2945.187546969672,
            "unit": "iter/sec",
            "range": "stddev: 0.00001345700245129791",
            "extra": "mean: 339.53695106069165 usec\nrounds: 2452"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[1KB]",
            "value": 1480.209516648279,
            "unit": "iter/sec",
            "range": "stddev: 0.000049735637357436337",
            "extra": "mean: 675.5800369831128 usec\nrounds: 1379"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[5KB]",
            "value": 318.5947727226189,
            "unit": "iter/sec",
            "range": "stddev: 0.00011025752662332722",
            "extra": "mean: 3.138783450382091 msec\nrounds: 262"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[10KB]",
            "value": 157.80811105047167,
            "unit": "iter/sec",
            "range": "stddev: 0.00006585025921116845",
            "extra": "mean: 6.336809897434046 msec\nrounds: 156"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[50KB]",
            "value": 30.718642668195123,
            "unit": "iter/sec",
            "range": "stddev: 0.00018071713850314856",
            "extra": "mean: 32.55352167741971 msec\nrounds: 31"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[100KB]",
            "value": 15.302862829887019,
            "unit": "iter/sec",
            "range": "stddev: 0.0003455345429719502",
            "extra": "mean: 65.34724980001556 msec\nrounds: 5"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[500KB]",
            "value": 2.3379847589991654,
            "unit": "iter/sec",
            "range": "stddev: 0.08275997139893304",
            "extra": "mean: 427.7187847999812 msec\nrounds: 5"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadSmall::test_zerodep",
            "value": 75594.04832457028,
            "unit": "iter/sec",
            "range": "stddev: 0.0000020185153362439006",
            "extra": "mean: 13.228554656927546 usec\nrounds: 14097"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadSmall::test_commentjson",
            "value": 1335.4273522619173,
            "unit": "iter/sec",
            "range": "stddev: 0.00008200904859822083",
            "extra": "mean: 748.8239613380855 usec\nrounds: 957"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadMedium::test_zerodep",
            "value": 15141.706169372337,
            "unit": "iter/sec",
            "range": "stddev: 0.000005028610725773837",
            "extra": "mean: 66.04275560588643 usec\nrounds: 8384"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadMedium::test_commentjson",
            "value": 181.29213513527688,
            "unit": "iter/sec",
            "range": "stddev: 0.00007509749635436996",
            "extra": "mean: 5.515959085890948 msec\nrounds: 163"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadLarge::test_zerodep",
            "value": 805.1295194373275,
            "unit": "iter/sec",
            "range": "stddev: 0.0000240432724938561",
            "extra": "mean: 1.242036189033113 msec\nrounds: 693"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadLarge::test_commentjson",
            "value": 6.825474769717929,
            "unit": "iter/sec",
            "range": "stddev: 0.0611620557522293",
            "extra": "mean: 146.50995480001257 msec\nrounds: 5"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadPlainJson::test_zerodep",
            "value": 26641.250596308095,
            "unit": "iter/sec",
            "range": "stddev: 0.0000031260208802094913",
            "extra": "mean: 37.5357754466143 usec\nrounds: 15778"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadPlainJson::test_stdlib",
            "value": 27079.96414719089,
            "unit": "iter/sec",
            "range": "stddev: 0.0000033251982101000198",
            "extra": "mean: 36.92767075187335 usec\nrounds: 17868"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadVscodeSettings::test_zerodep",
            "value": 2655.782077945608,
            "unit": "iter/sec",
            "range": "stddev: 0.000012035501423799892",
            "extra": "mean: 376.53691856131303 usec\nrounds: 1891"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadVscodeSettings::test_commentjson",
            "value": 53.282333123519834,
            "unit": "iter/sec",
            "range": "stddev: 0.00021542908135638701",
            "extra": "mean: 18.767946923078355 msec\nrounds: 52"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadTsconfig::test_zerodep",
            "value": 5672.432274957598,
            "unit": "iter/sec",
            "range": "stddev: 0.000007294434329668743",
            "extra": "mean: 176.2912189211594 usec\nrounds: 3668"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadTsconfig::test_commentjson",
            "value": 84.25586099479635,
            "unit": "iter/sec",
            "range": "stddev: 0.014792425703426468",
            "extra": "mean: 11.868610541666177 msec\nrounds: 96"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadEslintConfig::test_zerodep",
            "value": 1825.5329260257101,
            "unit": "iter/sec",
            "range": "stddev: 0.00003651625424303917",
            "extra": "mean: 547.7852443763134 usec\nrounds: 978"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadEslintConfig::test_commentjson",
            "value": 26.55370312487383,
            "unit": "iter/sec",
            "range": "stddev: 0.027032619664543452",
            "extra": "mean: 37.659530774194096 msec\nrounds: 31"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlSmall::test_zerodep",
            "value": 174040.93517852962,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012005250593658978",
            "extra": "mean: 5.7457746878583995 usec\nrounds: 43797"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlSmall::test_jsonlines",
            "value": 58339.88733125617,
            "unit": "iter/sec",
            "range": "stddev: 0.0000023145866865218625",
            "extra": "mean: 17.140931286376347 usec\nrounds: 4657"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlSmall::test_ndjson",
            "value": 152152.5698464456,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012165385774371393",
            "extra": "mean: 6.572350378368325 usec\nrounds: 23917"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlMedium::test_zerodep",
            "value": 16408.871009759114,
            "unit": "iter/sec",
            "range": "stddev: 0.000004200632582426364",
            "extra": "mean: 60.942644951334785 usec\nrounds: 7675"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlMedium::test_jsonlines",
            "value": 5667.536183022671,
            "unit": "iter/sec",
            "range": "stddev: 0.000014524136478601343",
            "extra": "mean: 176.44351402564303 usec\nrounds: 4064"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlMedium::test_ndjson",
            "value": 15517.53072628525,
            "unit": "iter/sec",
            "range": "stddev: 0.00000479675829153731",
            "extra": "mean: 64.4432427838595 usec\nrounds: 9008"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlLarge::test_zerodep",
            "value": 1012.0779628437585,
            "unit": "iter/sec",
            "range": "stddev: 0.00004484884336346375",
            "extra": "mean: 988.0661734696587 usec\nrounds: 392"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlLarge::test_jsonlines",
            "value": 398.1754534496099,
            "unit": "iter/sec",
            "range": "stddev: 0.00737516979832317",
            "extra": "mean: 2.5114556694453603 msec\nrounds: 360"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlLarge::test_ndjson",
            "value": 800.9149583586826,
            "unit": "iter/sec",
            "range": "stddev: 0.006586723509796671",
            "extra": "mean: 1.2485720107529306 msec\nrounds: 930"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestRepair::test_fast_path",
            "value": 3159.424784188824,
            "unit": "iter/sec",
            "range": "stddev: 0.00001968207950421919",
            "extra": "mean: 316.51331122185525 usec\nrounds: 2397"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestRepair::test_repair_damaged",
            "value": 395.84472975681246,
            "unit": "iter/sec",
            "range": "stddev: 0.00018437095612446814",
            "extra": "mean: 2.526243056499327 msec\nrounds: 354"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestSimpleLog::test_zerodep",
            "value": 181337.8200735794,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012626173569690352",
            "extra": "mean: 5.514569435070087 usec\nrounds: 14978"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestSimpleLog::test_structlog",
            "value": 121408.9955755166,
            "unit": "iter/sec",
            "range": "stddev: 0.000003961710803419464",
            "extra": "mean: 8.23662196742249 usec\nrounds: 15869"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestBoundLog::test_zerodep",
            "value": 161428.25230371128,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012937386556642158",
            "extra": "mean: 6.194702511668148 usec\nrounds: 18794"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestBoundLog::test_structlog",
            "value": 100672.17366090248,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018264986411538551",
            "extra": "mean: 9.933231434619998 usec\nrounds: 17573"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestJSONRendering::test_zerodep",
            "value": 189665.38486799528,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012047274640437806",
            "extra": "mean: 5.272443364908084 usec\nrounds: 25223"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestJSONRendering::test_structlog",
            "value": 162331.72886947935,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013693962815236528",
            "extra": "mean: 6.160225157239818 usec\nrounds: 24343"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestBindAndLog::test_zerodep",
            "value": 166786.24791330294,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012500089454034615",
            "extra": "mean: 5.99569816163626 usec\nrounds: 19421"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestBindAndLog::test_structlog",
            "value": 93859.53281433365,
            "unit": "iter/sec",
            "range": "stddev: 0.000013440981618940732",
            "extra": "mean: 10.65421880991172 usec\nrounds: 16279"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestDecoratorOverhead::test_zerodep",
            "value": 6122583.356663012,
            "unit": "iter/sec",
            "range": "stddev: 3.269284279147027e-8",
            "extra": "mean: 163.32974853037024 nsec\nrounds: 199681"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestDecoratorOverhead::test_tenacity",
            "value": 89543.54302177027,
            "unit": "iter/sec",
            "range": "stddev: 0.00001801747651294249",
            "extra": "mean: 11.167751087946955 usec\nrounds: 10116"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestRetryWithFailures::test_zerodep",
            "value": 7375.734001821058,
            "unit": "iter/sec",
            "range": "stddev: 0.000010463981472927849",
            "extra": "mean: 135.57972667575885 usec\nrounds: 6399"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestRetryWithFailures::test_tenacity",
            "value": 5827.197087506618,
            "unit": "iter/sec",
            "range": "stddev: 0.00001764757762890448",
            "extra": "mean: 171.6090918125934 usec\nrounds: 3420"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestBackoffCalculation::test_zerodep",
            "value": 456058.14638544916,
            "unit": "iter/sec",
            "range": "stddev: 7.721026738644096e-7",
            "extra": "mean: 2.192702855821425 usec\nrounds: 108826"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestBackoffCalculation::test_tenacity",
            "value": 109098.45030591196,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018700041644367179",
            "extra": "mean: 9.166033038929527 usec\nrounds: 41436"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_small_ours",
            "value": 213882.04221120448,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010359726053858135",
            "extra": "mean: 4.675474339320731 usec\nrounds: 19446"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_small_ref",
            "value": 226733.33940118545,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011656153538073836",
            "extra": "mean: 4.4104673915228005 usec\nrounds: 28796"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_medium_ours",
            "value": 9195.290039688032,
            "unit": "iter/sec",
            "range": "stddev: 0.000009923531245062904",
            "extra": "mean: 108.75132765621028 usec\nrounds: 5402"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_medium_ref",
            "value": 9537.0164719682,
            "unit": "iter/sec",
            "range": "stddev: 0.000007071690460799774",
            "extra": "mean: 104.85459503391475 usec\nrounds: 6887"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_large_ours",
            "value": 1583.157629844352,
            "unit": "iter/sec",
            "range": "stddev: 0.000016093062595854996",
            "extra": "mean: 631.6490418571365 usec\nrounds: 1314"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_large_ref",
            "value": 1594.2479124850695,
            "unit": "iter/sec",
            "range": "stddev: 0.000015504627280599933",
            "extra": "mean: 627.2550160917117 usec\nrounds: 1305"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_small_ours",
            "value": 147565.7968698612,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015072434500341418",
            "extra": "mean: 6.776638091019856 usec\nrounds: 22572"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_small_ref",
            "value": 151697.9688139522,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013307583689529747",
            "extra": "mean: 6.59204607562304 usec\nrounds: 15735"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_medium_ours",
            "value": 13274.215541673528,
            "unit": "iter/sec",
            "range": "stddev: 0.000005388492145753127",
            "extra": "mean: 75.33401856106417 usec\nrounds: 7381"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_medium_ref",
            "value": 13558.025573103818,
            "unit": "iter/sec",
            "range": "stddev: 0.00000538107255361171",
            "extra": "mean: 73.75705220557948 usec\nrounds: 6302"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_large_ours",
            "value": 1878.2840657678382,
            "unit": "iter/sec",
            "range": "stddev: 0.000017687827917128255",
            "extra": "mean: 532.4008323475833 usec\nrounds: 1521"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_large_ref",
            "value": 1892.5998132934305,
            "unit": "iter/sec",
            "range": "stddev: 0.00003042447304912167",
            "extra": "mean: 528.373717981002 usec\nrounds: 1585"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestSmallTable::test_zerodep",
            "value": 34084.78559309333,
            "unit": "iter/sec",
            "range": "stddev: 0.00000359695010416852",
            "extra": "mean: 29.33860320959836 usec\nrounds: 6792"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestSmallTable::test_reference",
            "value": 9937.233913689426,
            "unit": "iter/sec",
            "range": "stddev: 0.000008410114294124921",
            "extra": "mean: 100.63162532809163 usec\nrounds: 1524"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestMediumTable::test_zerodep",
            "value": 4342.089047370323,
            "unit": "iter/sec",
            "range": "stddev: 0.000012721212737475441",
            "extra": "mean: 230.3038903832764 usec\nrounds: 2901"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestMediumTable::test_reference",
            "value": 958.33439099243,
            "unit": "iter/sec",
            "range": "stddev: 0.000021497368104750434",
            "extra": "mean: 1.0434771092420276 msec\nrounds: 833"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestLargeTable::test_zerodep",
            "value": 291.18407018908727,
            "unit": "iter/sec",
            "range": "stddev: 0.00004499715522210054",
            "extra": "mean: 3.434253801557985 msec\nrounds: 257"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestLargeTable::test_reference",
            "value": 62.308549381876766,
            "unit": "iter/sec",
            "range": "stddev: 0.00010209182000239949",
            "extra": "mean: 16.04916195161595 msec\nrounds: 62"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSmall::test_zerodep",
            "value": 6578.167823916261,
            "unit": "iter/sec",
            "range": "stddev: 0.00002371979542101384",
            "extra": "mean: 152.01801273058092 usec\nrounds: 2671"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSmall::test_beautifulsoup4",
            "value": 2379.3464590273907,
            "unit": "iter/sec",
            "range": "stddev: 0.00005687163340114413",
            "extra": "mean: 420.2834758283884 usec\nrounds: 1055"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestMedium::test_zerodep",
            "value": 718.0275197096369,
            "unit": "iter/sec",
            "range": "stddev: 0.005259458364130307",
            "extra": "mean: 1.3927042801986058 msec\nrounds: 803"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestMedium::test_beautifulsoup4",
            "value": 314.15226986660167,
            "unit": "iter/sec",
            "range": "stddev: 0.0003449247287491131",
            "extra": "mean: 3.1831697425730185 msec\nrounds: 303"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestLarge::test_zerodep",
            "value": 47.81093564589004,
            "unit": "iter/sec",
            "range": "stddev: 0.03954953174753325",
            "extra": "mean: 20.91571701098811 msec\nrounds: 91"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestLarge::test_beautifulsoup4",
            "value": 19.667936623408153,
            "unit": "iter/sec",
            "range": "stddev: 0.0566276056309093",
            "extra": "mean: 50.84417441175968 msec\nrounds: 34"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeSmall::test_zerodep",
            "value": 6339.093288548861,
            "unit": "iter/sec",
            "range": "stddev: 0.00002589602427722899",
            "extra": "mean: 157.75126733131248 usec\nrounds: 4212"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeSmall::test_beautifulsoup4",
            "value": 1848.145179762604,
            "unit": "iter/sec",
            "range": "stddev: 0.000059953545869875235",
            "extra": "mean: 541.0830333840175 usec\nrounds: 1318"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeMedium::test_zerodep",
            "value": 807.7272574293208,
            "unit": "iter/sec",
            "range": "stddev: 0.0001920332596362152",
            "extra": "mean: 1.2380416666668004 msec\nrounds: 711"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeMedium::test_beautifulsoup4",
            "value": 193.6578884283435,
            "unit": "iter/sec",
            "range": "stddev: 0.013391657980823498",
            "extra": "mean: 5.163745242270448 msec\nrounds: 194"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeLarge::test_zerodep",
            "value": 47.79796840870351,
            "unit": "iter/sec",
            "range": "stddev: 0.03803906408427234",
            "extra": "mean: 20.921391291139276 msec\nrounds: 79"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeLarge::test_beautifulsoup4",
            "value": 16.37218030321293,
            "unit": "iter/sec",
            "range": "stddev: 0.05807647603177576",
            "extra": "mean: 61.07921983999631 msec\nrounds: 25"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsSmall::test_zerodep",
            "value": 6040.090990520388,
            "unit": "iter/sec",
            "range": "stddev: 0.000022539641873958494",
            "extra": "mean: 165.56041979656408 usec\nrounds: 3142"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsSmall::test_beautifulsoup4",
            "value": 2029.1768244613402,
            "unit": "iter/sec",
            "range": "stddev: 0.000057008160822568486",
            "extra": "mean: 492.8106747254308 usec\nrounds: 1365"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsMedium::test_zerodep",
            "value": 800.535322071539,
            "unit": "iter/sec",
            "range": "stddev: 0.0001512659042175481",
            "extra": "mean: 1.2491641185954268 msec\nrounds: 683"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsMedium::test_beautifulsoup4",
            "value": 238.97662234909953,
            "unit": "iter/sec",
            "range": "stddev: 0.011252921537209457",
            "extra": "mean: 4.184509723880814 msec\nrounds: 268"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsLarge::test_zerodep",
            "value": 51.74416401539023,
            "unit": "iter/sec",
            "range": "stddev: 0.035213880179109015",
            "extra": "mean: 19.3258509249965 msec\nrounds: 80"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsLarge::test_beautifulsoup4",
            "value": 19.250158706329437,
            "unit": "iter/sec",
            "range": "stddev: 0.05632103225867488",
            "extra": "mean: 51.94762366666623 msec\nrounds: 30"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectSmall::test_zerodep",
            "value": 4217.863416659955,
            "unit": "iter/sec",
            "range": "stddev: 0.00002674705370623848",
            "extra": "mean: 237.08686157312337 usec\nrounds: 2644"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectSmall::test_beautifulsoup4",
            "value": 1504.698009184616,
            "unit": "iter/sec",
            "range": "stddev: 0.000059396781285625204",
            "extra": "mean: 664.5851818079377 usec\nrounds: 11"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectMedium::test_zerodep",
            "value": 591.1716443016443,
            "unit": "iter/sec",
            "range": "stddev: 0.00021563193611583923",
            "extra": "mean: 1.6915560981976865 msec\nrounds: 499"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectMedium::test_beautifulsoup4",
            "value": 215.68005233337132,
            "unit": "iter/sec",
            "range": "stddev: 0.0004384864396833572",
            "extra": "mean: 4.636497391304063 msec\nrounds: 207"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectLarge::test_zerodep",
            "value": 40.00190305053525,
            "unit": "iter/sec",
            "range": "stddev: 0.03969517993838467",
            "extra": "mean: 24.9988106500003 msec\nrounds: 60"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectLarge::test_beautifulsoup4",
            "value": 14.956783534754221,
            "unit": "iter/sec",
            "range": "stddev: 0.06073784578137422",
            "extra": "mean: 66.85929482608059 msec\nrounds: 23"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectSmall::test_zerodep",
            "value": 3581.876390382937,
            "unit": "iter/sec",
            "range": "stddev: 0.000025996457089846712",
            "extra": "mean: 279.183280217297 usec\nrounds: 2027"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectSmall::test_beautifulsoup4",
            "value": 1189.781521265135,
            "unit": "iter/sec",
            "range": "stddev: 0.00005818218461688485",
            "extra": "mean: 840.4904447807074 usec\nrounds: 661"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectMedium::test_zerodep",
            "value": 360.20875259371627,
            "unit": "iter/sec",
            "range": "stddev: 0.009120848005503465",
            "extra": "mean: 2.7761679659347753 msec\nrounds: 411"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectMedium::test_beautifulsoup4",
            "value": 169.0584612221215,
            "unit": "iter/sec",
            "range": "stddev: 0.00041792592460662047",
            "extra": "mean: 5.915113581248832 msec\nrounds: 160"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectLarge::test_zerodep",
            "value": 14.830529219162786,
            "unit": "iter/sec",
            "range": "stddev: 0.04434182928753527",
            "extra": "mean: 67.42847711111229 msec\nrounds: 18"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectLarge::test_beautifulsoup4",
            "value": 13.119775583731528,
            "unit": "iter/sec",
            "range": "stddev: 0.0592833271608016",
            "extra": "mean: 76.22081594444315 msec\nrounds: 18"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseBlogPost::test_zerodep",
            "value": 485.2679080153538,
            "unit": "iter/sec",
            "range": "stddev: 0.00839889589478988",
            "extra": "mean: 2.060717355264219 msec\nrounds: 532"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseBlogPost::test_beautifulsoup4",
            "value": 174.18983974160818,
            "unit": "iter/sec",
            "range": "stddev: 0.013272608711000531",
            "extra": "mean: 5.740862965850317 msec\nrounds: 205"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseDocsPage::test_zerodep",
            "value": 410.56037460704556,
            "unit": "iter/sec",
            "range": "stddev: 0.0003109940161079168",
            "extra": "mean: 2.4356953613877557 msec\nrounds: 404"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseDocsPage::test_beautifulsoup4",
            "value": 105.06680325598005,
            "unit": "iter/sec",
            "range": "stddev: 0.02172071135110298",
            "extra": "mean: 9.517754124141808 msec\nrounds: 145"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseEcommerce::test_zerodep",
            "value": 230.59324461385464,
            "unit": "iter/sec",
            "range": "stddev: 0.01299756906745825",
            "extra": "mean: 4.336640484306354 msec\nrounds: 223"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseEcommerce::test_beautifulsoup4",
            "value": 80.37259942011521,
            "unit": "iter/sec",
            "range": "stddev: 0.018965915786523353",
            "extra": "mean: 12.44205123655271 msec\nrounds: 93"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSerializeBlogPost::test_zerodep",
            "value": 467.33657383958075,
            "unit": "iter/sec",
            "range": "stddev: 0.008070688805235178",
            "extra": "mean: 2.139785447956964 msec\nrounds: 538"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSerializeBlogPost::test_beautifulsoup4",
            "value": 129.92853670619766,
            "unit": "iter/sec",
            "range": "stddev: 0.015051686119602052",
            "extra": "mean: 7.6965386153871735 msec\nrounds: 156"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSerializeEcommerce::test_zerodep",
            "value": 270.8850539533098,
            "unit": "iter/sec",
            "range": "stddev: 0.0003755645285499299",
            "extra": "mean: 3.691602712685513 msec\nrounds: 268"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSerializeEcommerce::test_beautifulsoup4",
            "value": 52.511170910331884,
            "unit": "iter/sec",
            "range": "stddev: 0.032807436751360136",
            "extra": "mean: 19.04356697182778 msec\nrounds: 71"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSelectEcommerce::test_zerodep",
            "value": 200.9008403830318,
            "unit": "iter/sec",
            "range": "stddev: 0.0004220180109131384",
            "extra": "mean: 4.977579974744897 msec\nrounds: 198"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSelectEcommerce::test_beautifulsoup4",
            "value": 50.02609088031528,
            "unit": "iter/sec",
            "range": "stddev: 0.03331508173602638",
            "extra": "mean: 19.989569090905903 msec\nrounds: 66"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSelectDocsPage::test_zerodep",
            "value": 276.87954185883785,
            "unit": "iter/sec",
            "range": "stddev: 0.0003355792975182948",
            "extra": "mean: 3.611678902986022 msec\nrounds: 268"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSelectDocsPage::test_beautifulsoup4",
            "value": 80.95093007483894,
            "unit": "iter/sec",
            "range": "stddev: 0.019510880161972888",
            "extra": "mean: 12.353162577323108 msec\nrounds: 97"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[5nodes]",
            "value": 6675.4347749848,
            "unit": "iter/sec",
            "range": "stddev: 0.00002584757165853462",
            "extra": "mean: 149.80297669109905 usec\nrounds: 4805"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[25nodes]",
            "value": 1666.5965858881634,
            "unit": "iter/sec",
            "range": "stddev: 0.00007201122481156773",
            "extra": "mean: 600.02523014115 usec\nrounds: 1347"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[50nodes]",
            "value": 700.6718470701098,
            "unit": "iter/sec",
            "range": "stddev: 0.006642245036551936",
            "extra": "mean: 1.4272016268122432 msec\nrounds: 828"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[250nodes]",
            "value": 128.55653832672365,
            "unit": "iter/sec",
            "range": "stddev: 0.01944159250730467",
            "extra": "mean: 7.778678650000061 msec\nrounds: 180"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[500nodes]",
            "value": 52.01558675293893,
            "unit": "iter/sec",
            "range": "stddev: 0.03719954173991307",
            "extra": "mean: 19.225006626374334 msec\nrounds: 91"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[2500nodes]",
            "value": 9.266029099243008,
            "unit": "iter/sec",
            "range": "stddev: 0.08530176719440166",
            "extra": "mean: 107.9210942777738 msec\nrounds: 18"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[5000nodes]",
            "value": 4.638777893800583,
            "unit": "iter/sec",
            "range": "stddev: 0.09764803099687433",
            "extra": "mean: 215.57402033333676 msec\nrounds: 9"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[25000nodes]",
            "value": 1.0272355512352482,
            "unit": "iter/sec",
            "range": "stddev: 0.11837943937521803",
            "extra": "mean: 973.4865570000011 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[5nodes]",
            "value": 2436.706084223085,
            "unit": "iter/sec",
            "range": "stddev: 0.00005394038612565922",
            "extra": "mean: 410.3900780133843 usec\nrounds: 1692"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[25nodes]",
            "value": 564.1981940289016,
            "unit": "iter/sec",
            "range": "stddev: 0.00031454307595024666",
            "extra": "mean: 1.7724268006940374 msec\nrounds: 577"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[50nodes]",
            "value": 310.56905015151045,
            "unit": "iter/sec",
            "range": "stddev: 0.00036900502259307037",
            "extra": "mean: 3.219895863776999 msec\nrounds: 323"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[250nodes]",
            "value": 39.422191015941266,
            "unit": "iter/sec",
            "range": "stddev: 0.04606575166777657",
            "extra": "mean: 25.36642368750197 msec\nrounds: 64"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[500nodes]",
            "value": 18.946965146232397,
            "unit": "iter/sec",
            "range": "stddev: 0.05805362082198704",
            "extra": "mean: 52.77890112120937 msec\nrounds: 33"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[2500nodes]",
            "value": 3.860428263696922,
            "unit": "iter/sec",
            "range": "stddev: 0.10045506606318078",
            "extra": "mean: 259.0386174000173 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[5000nodes]",
            "value": 1.9732855357059957,
            "unit": "iter/sec",
            "range": "stddev: 0.01558315009411728",
            "extra": "mean: 506.76903159999256 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[25000nodes]",
            "value": 0.42016814695291055,
            "unit": "iter/sec",
            "range": "stddev: 0.0721334386516447",
            "extra": "mean: 2.3799995484000194 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[5nodes]",
            "value": 6406.159220718356,
            "unit": "iter/sec",
            "range": "stddev: 0.000024626733899750214",
            "extra": "mean: 156.09977297564964 usec\nrounds: 3841"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[25nodes]",
            "value": 1576.700307528884,
            "unit": "iter/sec",
            "range": "stddev: 0.00007327271425603103",
            "extra": "mean: 634.2359389573979 usec\nrounds: 1458"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[50nodes]",
            "value": 591.0844482597104,
            "unit": "iter/sec",
            "range": "stddev: 0.013010752999046863",
            "extra": "mean: 1.691805634447382 msec\nrounds: 807"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[250nodes]",
            "value": 122.28940017952627,
            "unit": "iter/sec",
            "range": "stddev: 0.020160218258372446",
            "extra": "mean: 8.17732361539067 msec\nrounds: 169"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[500nodes]",
            "value": 49.372431749077776,
            "unit": "iter/sec",
            "range": "stddev: 0.03814583396765805",
            "extra": "mean: 20.254218084339726 msec\nrounds: 83"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[2500nodes]",
            "value": 9.13707358760425,
            "unit": "iter/sec",
            "range": "stddev: 0.08479032266948137",
            "extra": "mean: 109.44423183333483 msec\nrounds: 18"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[5000nodes]",
            "value": 4.428021020750885,
            "unit": "iter/sec",
            "range": "stddev: 0.09989811373715624",
            "extra": "mean: 225.83451960000502 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[25000nodes]",
            "value": 0.9141353093362169,
            "unit": "iter/sec",
            "range": "stddev: 0.09327671349103361",
            "extra": "mean: 1.093929957399996 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[5nodes]",
            "value": 1868.623129519776,
            "unit": "iter/sec",
            "range": "stddev: 0.00005849444788439019",
            "extra": "mean: 535.153388718352 usec\nrounds: 1294"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[25nodes]",
            "value": 463.38022254508115,
            "unit": "iter/sec",
            "range": "stddev: 0.00026908630755035647",
            "extra": "mean: 2.158054986696616 msec\nrounds: 451"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[50nodes]",
            "value": 234.74471424301808,
            "unit": "iter/sec",
            "range": "stddev: 0.00039496819696873385",
            "extra": "mean: 4.259946824467178 msec\nrounds: 188"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[250nodes]",
            "value": 32.83757785297228,
            "unit": "iter/sec",
            "range": "stddev: 0.05194002172061307",
            "extra": "mean: 30.45291599999923 msec\nrounds: 49"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[500nodes]",
            "value": 15.760101609385886,
            "unit": "iter/sec",
            "range": "stddev: 0.06370354290724464",
            "extra": "mean: 63.451367559994196 msec\nrounds: 25"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[2500nodes]",
            "value": 3.136407260224413,
            "unit": "iter/sec",
            "range": "stddev: 0.10676028003268033",
            "extra": "mean: 318.8361450000116 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[5000nodes]",
            "value": 1.5546064807359108,
            "unit": "iter/sec",
            "range": "stddev: 0.06618885725321223",
            "extra": "mean: 643.249602000003 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[25000nodes]",
            "value": 0.34903487344123485,
            "unit": "iter/sec",
            "range": "stddev: 0.06949851085114837",
            "extra": "mean: 2.8650432266000054 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[5nodes]",
            "value": 4372.98671213303,
            "unit": "iter/sec",
            "range": "stddev: 0.00002551948350557937",
            "extra": "mean: 228.6766610164763 usec\nrounds: 2124"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[25nodes]",
            "value": 1154.0858833069483,
            "unit": "iter/sec",
            "range": "stddev: 0.00007113766731739686",
            "extra": "mean: 866.4866406082133 usec\nrounds: 985"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[50nodes]",
            "value": 435.16317566669335,
            "unit": "iter/sec",
            "range": "stddev: 0.014961145382743351",
            "extra": "mean: 2.297988561343561 msec\nrounds: 595"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[250nodes]",
            "value": 103.97337869914365,
            "unit": "iter/sec",
            "range": "stddev: 0.016907992733452105",
            "extra": "mean: 9.617846534482544 msec\nrounds: 116"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[500nodes]",
            "value": 39.6027293342571,
            "unit": "iter/sec",
            "range": "stddev: 0.04143985191001062",
            "extra": "mean: 25.250784903225885 msec\nrounds: 62"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[2500nodes]",
            "value": 7.213391252026671,
            "unit": "iter/sec",
            "range": "stddev: 0.08840695963426613",
            "extra": "mean: 138.63104953845954 msec\nrounds: 13"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[5000nodes]",
            "value": 4.1178327459508255,
            "unit": "iter/sec",
            "range": "stddev: 0.10841115518407439",
            "extra": "mean: 242.8461916000174 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[25000nodes]",
            "value": 0.7262162576491834,
            "unit": "iter/sec",
            "range": "stddev: 0.0932938108535625",
            "extra": "mean: 1.3770002935999741 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[5nodes]",
            "value": 1571.5537657059,
            "unit": "iter/sec",
            "range": "stddev: 0.000056589342731145164",
            "extra": "mean: 636.3129418934175 usec\nrounds: 1067"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[25nodes]",
            "value": 383.9027952704617,
            "unit": "iter/sec",
            "range": "stddev: 0.00033253232110263566",
            "extra": "mean: 2.6048260453417496 msec\nrounds: 397"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[50nodes]",
            "value": 213.13771977003756,
            "unit": "iter/sec",
            "range": "stddev: 0.00039507785108941826",
            "extra": "mean: 4.691802094340402 msec\nrounds: 212"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[250nodes]",
            "value": 30.176151939077442,
            "unit": "iter/sec",
            "range": "stddev: 0.05399734777704831",
            "extra": "mean: 33.138751488887564 msec\nrounds: 45"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[500nodes]",
            "value": 14.531838013354632,
            "unit": "iter/sec",
            "range": "stddev: 0.06462829948300537",
            "extra": "mean: 68.81441969563717 msec\nrounds: 23"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[2500nodes]",
            "value": 2.937964249104675,
            "unit": "iter/sec",
            "range": "stddev: 0.10386431849309012",
            "extra": "mean: 340.3717388000018 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[5000nodes]",
            "value": 1.5150783676270656,
            "unit": "iter/sec",
            "range": "stddev: 0.004767922048270301",
            "extra": "mean: 660.0318645999891 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[25000nodes]",
            "value": 0.32350351654132603,
            "unit": "iter/sec",
            "range": "stddev: 0.05845570961389949",
            "extra": "mean: 3.0911565064 sec\nrounds: 5"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkSimple::test_ours",
            "value": 270358.6320008891,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010534820875114797",
            "extra": "mean: 3.6987907232668324 usec\nrounds: 10866"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkSimple::test_pydantic",
            "value": 1259296.8067579893,
            "unit": "iter/sec",
            "range": "stddev: 4.7230273203578743e-7",
            "extra": "mean: 794.0939694546364 nsec\nrounds: 56348"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkNested::test_ours",
            "value": 151379.02130515606,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013928754934438224",
            "extra": "mean: 6.605935164451611 usec\nrounds: 13619"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkNested::test_pydantic",
            "value": 829451.9287828266,
            "unit": "iter/sec",
            "range": "stddev: 4.3308071091974595e-7",
            "extra": "mean: 1.2056153772135332 usec\nrounds: 51544"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConstrained::test_ours",
            "value": 161840.7120815862,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016300669063265525",
            "extra": "mean: 6.178914978425735 usec\nrounds: 9033"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConstrained::test_pydantic",
            "value": 1192290.962112106,
            "unit": "iter/sec",
            "range": "stddev: 5.766414505304436e-7",
            "extra": "mean: 838.7214461716052 nsec\nrounds: 48242"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkListOfDicts::test_ours",
            "value": 6592.161515143547,
            "unit": "iter/sec",
            "range": "stddev: 0.000007854517625859303",
            "extra": "mean: 151.69531233462573 usec\nrounds: 4143"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkListOfDicts::test_pydantic",
            "value": 51858.03866636373,
            "unit": "iter/sec",
            "range": "stddev: 0.0000022645601720919304",
            "extra": "mean: 19.28341344403027 usec\nrounds: 16498"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkJsonSchema::test_ours",
            "value": 170256.07101458567,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011655526816392902",
            "extra": "mean: 5.873505679068154 usec\nrounds: 16639"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkJsonSchema::test_pydantic",
            "value": 9728.248047065958,
            "unit": "iter/sec",
            "range": "stddev: 0.00006583990167591376",
            "extra": "mean: 102.79343157801165 usec\nrounds: 1710"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkDiscUnionFlat50::test_ours",
            "value": 4229.449525979684,
            "unit": "iter/sec",
            "range": "stddev: 0.00000846714572938567",
            "extra": "mean: 236.43738833090012 usec\nrounds: 2091"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkDiscUnionFlat500::test_ours",
            "value": 436.83724076376416,
            "unit": "iter/sec",
            "range": "stddev: 0.000027165552224434273",
            "extra": "mean: 2.2891821179247556 msec\nrounds: 424"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkDiscUnionFlat2000::test_ours",
            "value": 108.82237790852737,
            "unit": "iter/sec",
            "range": "stddev: 0.0002456638314386161",
            "extra": "mean: 9.189286424530883 msec\nrounds: 106"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConversationSmall::test_ours",
            "value": 2790.355331780828,
            "unit": "iter/sec",
            "range": "stddev: 0.000017537036176332375",
            "extra": "mean: 358.377296472056 usec\nrounds: 2324"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConversationMedium::test_ours",
            "value": 192.66120858633792,
            "unit": "iter/sec",
            "range": "stddev: 0.00005861763569693645",
            "extra": "mean: 5.19045845989213 msec\nrounds: 187"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConversationLarge::test_ours",
            "value": 27.887448839742266,
            "unit": "iter/sec",
            "range": "stddev: 0.05984657052164587",
            "extra": "mean: 35.858425263156555 msec\nrounds: 38"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkTools10::test_ours",
            "value": 3877.666371639075,
            "unit": "iter/sec",
            "range": "stddev: 0.000009835277631782395",
            "extra": "mean: 257.88706509510865 usec\nrounds: 2673"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkTools50::test_ours",
            "value": 516.9377337803285,
            "unit": "iter/sec",
            "range": "stddev: 0.000028798099110698606",
            "extra": "mean: 1.9344689595148563 msec\nrounds: 494"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkTools200::test_ours",
            "value": 104.60651601403163,
            "unit": "iter/sec",
            "range": "stddev: 0.00009887740850559064",
            "extra": "mean: 9.559633932037874 msec\nrounds: 103"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestSmallStream::test_zerodep",
            "value": 58146.231780812566,
            "unit": "iter/sec",
            "range": "stddev: 0.0000022708342537945702",
            "extra": "mean: 17.198019018147036 usec\nrounds: 19613"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestSmallStream::test_httpx_sse",
            "value": 81548.34658017734,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018721916247944188",
            "extra": "mean: 12.26266432044471 usec\nrounds: 28840"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestMediumStream::test_zerodep",
            "value": 4314.388039164651,
            "unit": "iter/sec",
            "range": "stddev: 0.000011359763455102432",
            "extra": "mean: 231.78258212342428 usec\nrounds: 3927"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestMediumStream::test_httpx_sse",
            "value": 5436.929771421357,
            "unit": "iter/sec",
            "range": "stddev: 0.000013200793823803543",
            "extra": "mean: 183.9273343673471 usec\nrounds: 4836"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestLargeStream::test_zerodep",
            "value": 587.5204131039832,
            "unit": "iter/sec",
            "range": "stddev: 0.00003293822004337659",
            "extra": "mean: 1.7020685199971317 msec\nrounds: 375"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestLargeStream::test_httpx_sse",
            "value": 689.7536977314545,
            "unit": "iter/sec",
            "range": "stddev: 0.005621150069902591",
            "extra": "mean: 1.4497928801091187 msec\nrounds: 734"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderSmall::test_zerodep",
            "value": 33508.18143045596,
            "unit": "iter/sec",
            "range": "stddev: 0.000003327300810623689",
            "extra": "mean: 29.843457845524522 usec\nrounds: 4353"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderSmall::test_mistune",
            "value": 14852.03505994121,
            "unit": "iter/sec",
            "range": "stddev: 0.000005907505392105876",
            "extra": "mean: 67.3308402494411 usec\nrounds: 482"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderMedium::test_zerodep",
            "value": 4416.899449532068,
            "unit": "iter/sec",
            "range": "stddev: 0.00001122217382773146",
            "extra": "mean: 226.40316163546387 usec\nrounds: 2153"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderMedium::test_mistune",
            "value": 1872.6488635637038,
            "unit": "iter/sec",
            "range": "stddev: 0.000014211632974441994",
            "extra": "mean: 534.0029406778223 usec\nrounds: 236"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderLarge::test_zerodep",
            "value": 273.66624535019537,
            "unit": "iter/sec",
            "range": "stddev: 0.00009492238163900167",
            "extra": "mean: 3.654086015322628 msec\nrounds: 261"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderLarge::test_mistune",
            "value": 126.66397880118903,
            "unit": "iter/sec",
            "range": "stddev: 0.00007631720612200127",
            "extra": "mean: 7.894904371901924 msec\nrounds: 121"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderGFMMedium::test_zerodep",
            "value": 4780.86868807544,
            "unit": "iter/sec",
            "range": "stddev: 0.000011370208206825488",
            "extra": "mean: 209.16700818289038 usec\nrounds: 2688"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderGFMMedium::test_mistune",
            "value": 2189.6785000225345,
            "unit": "iter/sec",
            "range": "stddev: 0.000015792576355991057",
            "extra": "mean: 456.68804803522926 usec\nrounds: 458"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderGFMLarge::test_zerodep",
            "value": 241.19292729898157,
            "unit": "iter/sec",
            "range": "stddev: 0.00011579243947095119",
            "extra": "mean: 4.146058556519797 msec\nrounds: 230"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderGFMLarge::test_mistune",
            "value": 129.95181822550705,
            "unit": "iter/sec",
            "range": "stddev: 0.0001690648333864393",
            "extra": "mean: 7.6951597419336375 msec\nrounds: 124"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseSmall::test_zerodep",
            "value": 166456.57993453147,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011586317314705376",
            "extra": "mean: 6.007572667859131 usec\nrounds: 25245"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseSmall::test_unidiff",
            "value": 81778.59117763239,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017644508059580349",
            "extra": "mean: 12.228139242798722 usec\nrounds: 13085"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseMedium::test_zerodep",
            "value": 54846.01722569642,
            "unit": "iter/sec",
            "range": "stddev: 0.0000023395647209644804",
            "extra": "mean: 18.232864491963156 usec\nrounds: 20781"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseMedium::test_unidiff",
            "value": 25985.53964669245,
            "unit": "iter/sec",
            "range": "stddev: 0.00001171440141336401",
            "extra": "mean: 38.48294142035585 usec\nrounds: 13486"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseLarge::test_zerodep",
            "value": 17683.127229675807,
            "unit": "iter/sec",
            "range": "stddev: 0.000004163589446600315",
            "extra": "mean: 56.5510832451514 usec\nrounds: 9490"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseLarge::test_unidiff",
            "value": 9298.129680423777,
            "unit": "iter/sec",
            "range": "stddev: 0.000006546684345707102",
            "extra": "mean: 107.54851076183564 usec\nrounds: 5668"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestApplySmall::test_zerodep",
            "value": 711904.7303151767,
            "unit": "iter/sec",
            "range": "stddev: 4.5914481513608523e-7",
            "extra": "mean: 1.404682336577925 usec\nrounds: 63731"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestApplyMedium::test_zerodep",
            "value": 219381.84028819512,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010319752972554858",
            "extra": "mean: 4.558262428131385 usec\nrounds: 75735"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestApplyLarge::test_zerodep",
            "value": 26843.43802776993,
            "unit": "iter/sec",
            "range": "stddev: 0.0000034140984418652787",
            "extra": "mean: 37.25305227167568 usec\nrounds: 6868"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestCronParsing::test_zerodep",
            "value": 39590.25132766173,
            "unit": "iter/sec",
            "range": "stddev: 0.0000026276717075141975",
            "extra": "mean: 25.258743414475354 usec\nrounds: 16248"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestCronParsing::test_croniter",
            "value": 5323.614498116176,
            "unit": "iter/sec",
            "range": "stddev: 0.000010008870042819084",
            "extra": "mean: 187.84230157045778 usec\nrounds: 1784"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestCronParsing::test_apscheduler",
            "value": 10413.947667659615,
            "unit": "iter/sec",
            "range": "stddev: 0.000005933737692549342",
            "extra": "mean: 96.02506483737072 usec\nrounds: 401"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestNextFireTime::test_zerodep",
            "value": 33318.818807667136,
            "unit": "iter/sec",
            "range": "stddev: 0.000003036306179586041",
            "extra": "mean: 30.013068763706766 usec\nrounds: 12972"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestNextFireTime::test_croniter",
            "value": 2714.3858555617,
            "unit": "iter/sec",
            "range": "stddev: 0.000016395934364982404",
            "extra": "mean: 368.4074605498803 usec\nrounds: 1635"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestNextFireTime::test_apscheduler",
            "value": 13492.370476815993,
            "unit": "iter/sec",
            "range": "stddev: 0.000005474227705941674",
            "extra": "mean: 74.11596069929335 usec\nrounds: 6463"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestBatchNextFireTime::test_zerodep",
            "value": 2564.9145347780336,
            "unit": "iter/sec",
            "range": "stddev: 0.000010839367126281704",
            "extra": "mean: 389.8765383566823 usec\nrounds: 2216"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestBatchNextFireTime::test_croniter",
            "value": 437.7261217673241,
            "unit": "iter/sec",
            "range": "stddev: 0.00002706048783993393",
            "extra": "mean: 2.284533525124086 msec\nrounds: 398"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestBatchNextFireTime::test_apscheduler",
            "value": 1821.9611764858396,
            "unit": "iter/sec",
            "range": "stddev: 0.000013581429481620443",
            "extra": "mean: 548.8591156090268 usec\nrounds: 1730"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestJobAddOverhead::test_zerodep",
            "value": 3476.917915464006,
            "unit": "iter/sec",
            "range": "stddev: 0.000010272557362873842",
            "extra": "mean: 287.6110464248756 usec\nrounds: 2434"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestJobAddOverhead::test_schedule",
            "value": 2521.43378958121,
            "unit": "iter/sec",
            "range": "stddev: 0.004506758132841901",
            "extra": "mean: 396.59974580022265 usec\nrounds: 1369"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestIndexingPerformance::test_index_1k_ours",
            "value": 6.3358368484513035,
            "unit": "iter/sec",
            "range": "stddev: 0.09042274077245094",
            "extra": "mean: 157.83234699997593 msec\nrounds: 5"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestIndexingPerformance::test_index_1k_rank_bm25",
            "value": 124.83709732419827,
            "unit": "iter/sec",
            "range": "stddev: 0.00003790500611503546",
            "extra": "mean: 8.010439376069675 msec\nrounds: 117"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestIndexingPerformance::test_index_1k_bm25s",
            "value": 31.60102072675312,
            "unit": "iter/sec",
            "range": "stddev: 0.001168137955285283",
            "extra": "mean: 31.644547454551358 msec\nrounds: 22"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestSearchPerformance::test_search_ours",
            "value": 558047.6303636562,
            "unit": "iter/sec",
            "range": "stddev: 5.933924513470374e-7",
            "extra": "mean: 1.7919617351449766 usec\nrounds: 58487"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestSearchPerformance::test_search_rank_bm25",
            "value": 15237.909873384668,
            "unit": "iter/sec",
            "range": "stddev: 0.0000043726394508623024",
            "extra": "mean: 65.62579830890405 usec\nrounds: 5796"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestSearchPerformance::test_search_bm25s",
            "value": 66069.60559697774,
            "unit": "iter/sec",
            "range": "stddev: 0.0000025864725498171416",
            "extra": "mean: 15.135552739635902 usec\nrounds: 4617"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestLargeSearchPerformance::test_search_1k_ours",
            "value": 559223.6792772239,
            "unit": "iter/sec",
            "range": "stddev: 5.776698361333496e-7",
            "extra": "mean: 1.7881932347579832 usec\nrounds: 71069"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestLargeSearchPerformance::test_search_1k_rank_bm25",
            "value": 4079.9942685511005,
            "unit": "iter/sec",
            "range": "stddev: 0.000008569417441356005",
            "extra": "mean: 245.09838352177957 usec\nrounds: 1687"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestLargeSearchPerformance::test_search_1k_bm25s",
            "value": 66850.40577315017,
            "unit": "iter/sec",
            "range": "stddev: 0.0000032418263928018773",
            "extra": "mean: 14.95877232807524 usec\nrounds: 8319"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestCalibrationPerformance::test_calibrate_corpus",
            "value": 1513.8364296381285,
            "unit": "iter/sec",
            "range": "stddev: 0.00004406379223731909",
            "extra": "mean: 660.5733488914933 usec\nrounds: 2164"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestCalibrationPerformance::test_search_raw",
            "value": 43754.47503787851,
            "unit": "iter/sec",
            "range": "stddev: 0.0000024791451573076618",
            "extra": "mean: 22.85480511728901 usec\nrounds: 22198"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestCalibrationPerformance::test_search_calibrated",
            "value": 23064.60171007386,
            "unit": "iter/sec",
            "range": "stddev: 0.000004204026841155469",
            "extra": "mean: 43.35648248212467 usec\nrounds: 14842"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestRRFPerformance::test_rrf_2_lists_1000_results",
            "value": 1900.052318501184,
            "unit": "iter/sec",
            "range": "stddev: 0.000026692172830538727",
            "extra": "mean: 526.3012972131361 usec\nrounds: 1329"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestRRFPerformance::test_rrf_10_lists_100_results",
            "value": 3813.101264361704,
            "unit": "iter/sec",
            "range": "stddev: 0.00001996449567531872",
            "extra": "mean: 262.2537222775266 usec\nrounds: 3003"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestRRFPerformance::test_rrf_overlapping_docs",
            "value": 2057.4809662639645,
            "unit": "iter/sec",
            "range": "stddev: 0.000013904349319759489",
            "extra": "mean: 486.03122769870856 usec\nrounds: 1704"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestMMRPerformance::test_mmr_100_candidates",
            "value": 410.4327110919315,
            "unit": "iter/sec",
            "range": "stddev: 0.000026805127844435205",
            "extra": "mean: 2.4364529750554245 msec\nrounds: 401"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestMMRPerformance::test_mmr_500_candidates",
            "value": 63.42293758659082,
            "unit": "iter/sec",
            "range": "stddev: 0.00019066258713610674",
            "extra": "mean: 15.767166234372354 msec\nrounds: 64"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_broad_query_ours",
            "value": 375.7648733966243,
            "unit": "iter/sec",
            "range": "stddev: 0.00004875672226898574",
            "extra": "mean: 2.66123863830265 msec\nrounds: 235"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_broad_query_rank_bm25",
            "value": 5186.589373136747,
            "unit": "iter/sec",
            "range": "stddev: 0.000011412226683182997",
            "extra": "mean: 192.80492980210997 usec\nrounds: 1567"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_broad_query_bm25s",
            "value": 40895.606045280925,
            "unit": "iter/sec",
            "range": "stddev: 0.0000037261458882124263",
            "extra": "mean: 24.45250472368029 usec\nrounds: 5716"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_selective_query_ours",
            "value": 99231.2886058561,
            "unit": "iter/sec",
            "range": "stddev: 0.000001579829797029395",
            "extra": "mean: 10.077466634258597 usec\nrounds: 18342"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_selective_query_rank_bm25",
            "value": 5174.869131061715,
            "unit": "iter/sec",
            "range": "stddev: 0.000008106710877844513",
            "extra": "mean: 193.24160180159618 usec\nrounds: 1886"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_selective_query_bm25s",
            "value": 33116.11719291349,
            "unit": "iter/sec",
            "range": "stddev: 0.00000410876403266032",
            "extra": "mean: 30.196776819414982 usec\nrounds: 5686"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_broad_query_ours",
            "value": 25.98260579360229,
            "unit": "iter/sec",
            "range": "stddev: 0.0012325918389422734",
            "extra": "mean: 38.487286761908635 msec\nrounds: 21"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_broad_query_rank_bm25",
            "value": 371.8298463351178,
            "unit": "iter/sec",
            "range": "stddev: 0.00009786222468043037",
            "extra": "mean: 2.6894021818214493 msec\nrounds: 209"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_broad_query_bm25s",
            "value": 16875.827979189104,
            "unit": "iter/sec",
            "range": "stddev: 0.000005634892654105654",
            "extra": "mean: 59.25635182067379 usec\nrounds: 3516"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_selective_query_ours",
            "value": 10587.73607426227,
            "unit": "iter/sec",
            "range": "stddev: 0.000008495752430300204",
            "extra": "mean: 94.44889757224873 usec\nrounds: 3251"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_selective_query_rank_bm25",
            "value": 392.5297770280172,
            "unit": "iter/sec",
            "range": "stddev: 0.0000844456090806974",
            "extra": "mean: 2.5475774285746073 msec\nrounds: 203"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_selective_query_bm25s",
            "value": 5721.976177718843,
            "unit": "iter/sec",
            "range": "stddev: 0.000008827585596507124",
            "extra": "mean: 174.76479610208128 usec\nrounds: 2462"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseSmall::test_zerodep",
            "value": 114997.23379057483,
            "unit": "iter/sec",
            "range": "stddev: 0.000001513508314209367",
            "extra": "mean: 8.695861344118349 usec\nrounds: 16696"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseSmall::test_python_frontmatter",
            "value": 98680.23495877534,
            "unit": "iter/sec",
            "range": "stddev: 0.0000019223561611332596",
            "extra": "mean: 10.133741578724047 usec\nrounds: 3800"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseMedium::test_zerodep",
            "value": 17945.928604842215,
            "unit": "iter/sec",
            "range": "stddev: 0.0000045665880017426976",
            "extra": "mean: 55.722945411149006 usec\nrounds: 7584"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseMedium::test_python_frontmatter",
            "value": 22135.64374228492,
            "unit": "iter/sec",
            "range": "stddev: 0.0000046127003415456105",
            "extra": "mean: 45.17600715129581 usec\nrounds: 5034"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseLarge::test_zerodep",
            "value": 3547.0624862796494,
            "unit": "iter/sec",
            "range": "stddev: 0.00001728506743233545",
            "extra": "mean: 281.9234236408544 usec\nrounds: 2868"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseLarge::test_python_frontmatter",
            "value": 4829.373781919851,
            "unit": "iter/sec",
            "range": "stddev: 0.000008782708447910907",
            "extra": "mean: 207.06618397271038 usec\nrounds: 2321"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeSmall::test_zerodep",
            "value": 73978.24257259925,
            "unit": "iter/sec",
            "range": "stddev: 0.0000021049198248909066",
            "extra": "mean: 13.517487915702251 usec\nrounds: 12578"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeSmall::test_python_frontmatter",
            "value": 42983.61702855578,
            "unit": "iter/sec",
            "range": "stddev: 0.0000033968427007028935",
            "extra": "mean: 23.264677780272866 usec\nrounds: 5459"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeMedium::test_zerodep",
            "value": 11474.192511208223,
            "unit": "iter/sec",
            "range": "stddev: 0.000005504394259565703",
            "extra": "mean: 87.15210233950492 usec\nrounds: 4231"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeMedium::test_python_frontmatter",
            "value": 10187.454003309686,
            "unit": "iter/sec",
            "range": "stddev: 0.0000069678293657371975",
            "extra": "mean: 98.15995239587059 usec\nrounds: 3025"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeLarge::test_zerodep",
            "value": 2326.86402164523,
            "unit": "iter/sec",
            "range": "stddev: 0.000011187845435603312",
            "extra": "mean: 429.7629731250652 usec\nrounds: 1600"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeLarge::test_python_frontmatter",
            "value": 2482.4377369691456,
            "unit": "iter/sec",
            "range": "stddev: 0.000020338895636292602",
            "extra": "mean: 402.82984145290936 usec\nrounds: 1375"
          },
          {
            "name": "config/test_config_benchmark.py::TestEnvLookup::test_zerodep",
            "value": 2116850.8903620113,
            "unit": "iter/sec",
            "range": "stddev: 2.9330849520030896e-7",
            "extra": "mean: 472.399829649308 nsec\nrounds: 105720"
          },
          {
            "name": "config/test_config_benchmark.py::TestEnvLookup::test_decouple",
            "value": 1067432.1515350577,
            "unit": "iter/sec",
            "range": "stddev: 5.353271808138305e-7",
            "extra": "mean: 936.8276930406447 nsec\nrounds: 6471"
          },
          {
            "name": "config/test_config_benchmark.py::TestDotenvLookup::test_zerodep",
            "value": 2551754.7502575233,
            "unit": "iter/sec",
            "range": "stddev: 6.680006850549407e-8",
            "extra": "mean: 391.88719052999903 nsec\nrounds: 130345"
          },
          {
            "name": "config/test_config_benchmark.py::TestDotenvLookup::test_decouple",
            "value": 1076445.2982293516,
            "unit": "iter/sec",
            "range": "stddev: 4.294848296839463e-7",
            "extra": "mean: 928.9835736612936 nsec\nrounds: 109458"
          },
          {
            "name": "config/test_config_benchmark.py::TestCastInt::test_zerodep",
            "value": 1550709.167156762,
            "unit": "iter/sec",
            "range": "stddev: 4.186658906478641e-7",
            "extra": "mean: 644.8662464758032 nsec\nrounds: 152138"
          },
          {
            "name": "config/test_config_benchmark.py::TestCastInt::test_decouple",
            "value": 767166.075159425,
            "unit": "iter/sec",
            "range": "stddev: 5.995744906856277e-7",
            "extra": "mean: 1.3034987239134495 usec\nrounds: 76794"
          },
          {
            "name": "config/test_config_benchmark.py::TestCastBool::test_zerodep",
            "value": 1528517.7364189697,
            "unit": "iter/sec",
            "range": "stddev: 5.07905381931303e-7",
            "extra": "mean: 654.2285877184601 nsec\nrounds: 94047"
          },
          {
            "name": "config/test_config_benchmark.py::TestCastBool::test_decouple",
            "value": 727825.4299470262,
            "unit": "iter/sec",
            "range": "stddev: 6.713382286169788e-7",
            "extra": "mean: 1.3739558400326624 usec\nrounds: 66485"
          },
          {
            "name": "config/test_config_benchmark.py::TestCsvCast::test_zerodep",
            "value": 660036.3104846344,
            "unit": "iter/sec",
            "range": "stddev: 5.610028802801554e-7",
            "extra": "mean: 1.5150681623345024 usec\nrounds: 66283"
          },
          {
            "name": "config/test_config_benchmark.py::TestCsvCast::test_decouple",
            "value": 152786.76141647005,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014767382526363683",
            "extra": "mean: 6.5450696822755114 usec\nrounds: 18283"
          },
          {
            "name": "config/test_config_benchmark.py::TestNestedJsonLookup::test_zerodep",
            "value": 833543.912217801,
            "unit": "iter/sec",
            "range": "stddev: 4.856920742079157e-7",
            "extra": "mean: 1.1996968430125188 usec\nrounds: 74694"
          },
          {
            "name": "config/test_config_benchmark.py::TestConfigInit::test_zerodep_env_only",
            "value": 3143379.0723259803,
            "unit": "iter/sec",
            "range": "stddev: 6.025407980568969e-8",
            "extra": "mean: 318.128986988527 nsec\nrounds: 112842"
          },
          {
            "name": "config/test_config_benchmark.py::TestConfigInit::test_zerodep_with_dotenv",
            "value": 1021.9812973925647,
            "unit": "iter/sec",
            "range": "stddev: 0.00045597670809146965",
            "extra": "mean: 978.4914876146494 usec\nrounds: 525"
          },
          {
            "name": "config/test_config_benchmark.py::TestConfigInit::test_zerodep_with_json",
            "value": 40729.93080324283,
            "unit": "iter/sec",
            "range": "stddev: 0.000003798591813120555",
            "extra": "mean: 24.551969037972984 usec\nrounds: 10981"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestLRUGetSet::test_zerodep",
            "value": 1916.0078283372272,
            "unit": "iter/sec",
            "range": "stddev: 0.000014564065112419915",
            "extra": "mean: 521.9185356188403 usec\nrounds: 2246"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestLRUGetSet::test_cachetools",
            "value": 1749.47042470735,
            "unit": "iter/sec",
            "range": "stddev: 0.000015295685610928665",
            "extra": "mean: 571.6015463178117 usec\nrounds: 2105"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestEvictionPressure::test_zerodep_lru",
            "value": 1098.5067802412175,
            "unit": "iter/sec",
            "range": "stddev: 0.00003251695266339949",
            "extra": "mean: 910.3266524949561 usec\nrounds: 1082"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestEvictionPressure::test_cachetools_lru",
            "value": 1007.2854284370494,
            "unit": "iter/sec",
            "range": "stddev: 0.000029353070244209702",
            "extra": "mean: 992.767265135212 usec\nrounds: 958"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestEvictionPressure::test_zerodep_lfu",
            "value": 1009.6166024346271,
            "unit": "iter/sec",
            "range": "stddev: 0.000019696638105539398",
            "extra": "mean: 990.4749957444863 usec\nrounds: 1175"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestEvictionPressure::test_cachetools_lfu",
            "value": 903.1101168604179,
            "unit": "iter/sec",
            "range": "stddev: 0.00009784392894970613",
            "extra": "mean: 1.1072846835958512 msec\nrounds: 768"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestTTLExpiry::test_zerodep",
            "value": 359.37092498599617,
            "unit": "iter/sec",
            "range": "stddev: 0.0000549319578745651",
            "extra": "mean: 2.7826402484813366 msec\nrounds: 330"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestTTLExpiry::test_cachetools",
            "value": 359.04258581743136,
            "unit": "iter/sec",
            "range": "stddev: 0.00002755296429468289",
            "extra": "mean: 2.785184932097407 msec\nrounds: 324"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestDecoratorOverhead::test_zerodep_lru",
            "value": 7770.968613024569,
            "unit": "iter/sec",
            "range": "stddev: 0.0000061091768780597074",
            "extra": "mean: 128.68408686195764 usec\nrounds: 4179"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestDecoratorOverhead::test_cachetools_lru",
            "value": 6739.416615977206,
            "unit": "iter/sec",
            "range": "stddev: 0.000006791506371648666",
            "extra": "mean: 148.38079569517777 usec\nrounds: 3857"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestDecoratorOverhead::test_zerodep_ttl",
            "value": 5849.787507718562,
            "unit": "iter/sec",
            "range": "stddev: 0.000011484470810409702",
            "extra": "mean: 170.94638030535978 usec\nrounds: 2427"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestDecoratorOverhead::test_cachetools_ttl",
            "value": 5979.66822494275,
            "unit": "iter/sec",
            "range": "stddev: 0.000006972516535919775",
            "extra": "mean: 167.2333585045304 usec\nrounds: 2940"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestKeyFunction::test_zerodep_hashkey",
            "value": 2699.479144519873,
            "unit": "iter/sec",
            "range": "stddev: 0.000013543084009742177",
            "extra": "mean: 370.44183209567234 usec\nrounds: 2561"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestKeyFunction::test_cachetools_hashkey",
            "value": 2619.115189708827,
            "unit": "iter/sec",
            "range": "stddev: 0.000010787946913047293",
            "extra": "mean: 381.8083312751022 usec\nrounds: 2590"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestKeyFunction::test_zerodep_typedkey",
            "value": 1339.2266128338774,
            "unit": "iter/sec",
            "range": "stddev: 0.000015440702148699136",
            "extra": "mean: 746.6996178368535 usec\nrounds: 942"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestKeyFunction::test_cachetools_typedkey",
            "value": 1068.0775913017892,
            "unit": "iter/sec",
            "range": "stddev: 0.00003895486334319846",
            "extra": "mean: 936.261567646209 usec\nrounds: 1057"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestMixedWorkload::test_zerodep",
            "value": 2255.7212337881147,
            "unit": "iter/sec",
            "range": "stddev: 0.000017485658898539695",
            "extra": "mean: 443.3171905380629 usec\nrounds: 2346"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestMixedWorkload::test_cachetools",
            "value": 2090.917165789035,
            "unit": "iter/sec",
            "range": "stddev: 0.00001385267019379364",
            "extra": "mean: 478.25902257712676 usec\nrounds: 2126"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestThreadedContention::test_zerodep",
            "value": 136.19214027997486,
            "unit": "iter/sec",
            "range": "stddev: 0.005465594829958585",
            "extra": "mean: 7.34256762500586 msec\nrounds: 136"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestThreadedContention::test_cachetools",
            "value": 131.32931318505968,
            "unit": "iter/sec",
            "range": "stddev: 0.0012227723414975926",
            "extra": "mean: 7.6144462781958895 msec\nrounds: 133"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestSimpleCommand::test_zerodep",
            "value": 674.0631470422622,
            "unit": "iter/sec",
            "range": "stddev: 0.00010975928254827478",
            "extra": "mean: 1.4835405323491186 msec\nrounds: 340"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestSimpleCommand::test_sh",
            "value": 17.251233313960284,
            "unit": "iter/sec",
            "range": "stddev: 0.001759334382163724",
            "extra": "mean: 57.96687006666161 msec\nrounds: 15"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestSimpleCommand::test_subprocess",
            "value": 712.1202521639526,
            "unit": "iter/sec",
            "range": "stddev: 0.00007994832006342085",
            "extra": "mean: 1.404257212122888 msec\nrounds: 462"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestOutputCapture::test_zerodep",
            "value": 128.31432131027358,
            "unit": "iter/sec",
            "range": "stddev: 0.00022605993072033118",
            "extra": "mean: 7.793362344815164 msec\nrounds: 116"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestOutputCapture::test_sh",
            "value": 15.002021312342789,
            "unit": "iter/sec",
            "range": "stddev: 0.0019168360121111802",
            "extra": "mean: 66.65768426667 msec\nrounds: 15"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestOutputCapture::test_subprocess",
            "value": 128.89014234180286,
            "unit": "iter/sec",
            "range": "stddev: 0.00020686315302945792",
            "extra": "mean: 7.758545237292911 msec\nrounds: 118"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStdinInput::test_zerodep",
            "value": 128.2743954793638,
            "unit": "iter/sec",
            "range": "stddev: 0.00024409043429291194",
            "extra": "mean: 7.795788054685282 msec\nrounds: 128"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStdinInput::test_sh",
            "value": 15.664990730577335,
            "unit": "iter/sec",
            "range": "stddev: 0.002573920898808339",
            "extra": "mean: 63.83661613332757 msec\nrounds: 15"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStdinInput::test_subprocess",
            "value": 128.74852772250037,
            "unit": "iter/sec",
            "range": "stddev: 0.00020337392741193522",
            "extra": "mean: 7.76707910909367 msec\nrounds: 110"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStreamingLines::test_zerodep",
            "value": 127.86554667799676,
            "unit": "iter/sec",
            "range": "stddev: 0.00022232736253342703",
            "extra": "mean: 7.820715008698125 msec\nrounds: 115"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStreamingLines::test_sh",
            "value": 15.1139648112752,
            "unit": "iter/sec",
            "range": "stddev: 0.0035434074548133334",
            "extra": "mean: 66.16397566666213 msec\nrounds: 15"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStreamingLines::test_subprocess",
            "value": 129.8599303375905,
            "unit": "iter/sec",
            "range": "stddev: 0.00018460960883641582",
            "extra": "mean: 7.7006047777813285 msec\nrounds: 117"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestEnvPassing::test_zerodep",
            "value": 126.44972476858064,
            "unit": "iter/sec",
            "range": "stddev: 0.00018912060433330945",
            "extra": "mean: 7.908281349209177 msec\nrounds: 126"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestEnvPassing::test_sh",
            "value": 16.150231227404937,
            "unit": "iter/sec",
            "range": "stddev: 0.002545069286692663",
            "extra": "mean: 61.91861812499155 msec\nrounds: 16"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestEnvPassing::test_subprocess",
            "value": 126.81605831022034,
            "unit": "iter/sec",
            "range": "stddev: 0.00028080078870991974",
            "extra": "mean: 7.885436697249943 msec\nrounds: 109"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseSmall::test_zerodep",
            "value": 115207.48787345005,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015201003567888071",
            "extra": "mean: 8.679991365651965 usec\nrounds: 9960"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseSmall::test_xmltodict",
            "value": 101785.22329852318,
            "unit": "iter/sec",
            "range": "stddev: 0.000001727409756496353",
            "extra": "mean: 9.824608794806359 usec\nrounds: 17579"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseMedium::test_zerodep",
            "value": 4607.521967222142,
            "unit": "iter/sec",
            "range": "stddev: 0.000008259340493181019",
            "extra": "mean: 217.03640419166493 usec\nrounds: 3580"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseMedium::test_xmltodict",
            "value": 3858.8568509196953,
            "unit": "iter/sec",
            "range": "stddev: 0.000024396064541201642",
            "extra": "mean: 259.144103716018 usec\nrounds: 3471"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseLarge::test_zerodep",
            "value": 327.56503159037067,
            "unit": "iter/sec",
            "range": "stddev: 0.0000821687319608263",
            "extra": "mean: 3.0528289150550365 msec\nrounds: 259"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseLarge::test_xmltodict",
            "value": 303.0679939791834,
            "unit": "iter/sec",
            "range": "stddev: 0.000042670512999289115",
            "extra": "mean: 3.2995895966127198 msec\nrounds: 295"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseSmall::test_zerodep",
            "value": 111880.85723060626,
            "unit": "iter/sec",
            "range": "stddev: 0.000002029993866684646",
            "extra": "mean: 8.938079531682734 usec\nrounds: 8701"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseSmall::test_xmltodict",
            "value": 87873.97099111654,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017525303321692178",
            "extra": "mean: 11.379934111559534 usec\nrounds: 10290"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseMedium::test_zerodep",
            "value": 6243.292075633217,
            "unit": "iter/sec",
            "range": "stddev: 0.00000900736641185791",
            "extra": "mean: 160.17190736644758 usec\nrounds: 4588"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseMedium::test_xmltodict",
            "value": 3658.7088371450695,
            "unit": "iter/sec",
            "range": "stddev: 0.000009917548060817781",
            "extra": "mean: 273.3204648173947 usec\nrounds: 2885"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseLarge::test_zerodep",
            "value": 424.2317095937977,
            "unit": "iter/sec",
            "range": "stddev: 0.000042122324827801776",
            "extra": "mean: 2.3572023905461976 msec\nrounds: 402"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseLarge::test_xmltodict",
            "value": 260.181168883961,
            "unit": "iter/sec",
            "range": "stddev: 0.00004804926101544821",
            "extra": "mean: 3.8434756992193897 msec\nrounds: 256"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestExtractTags::test_extract_all",
            "value": 2239.135900378306,
            "unit": "iter/sec",
            "range": "stddev: 0.000014080233907011928",
            "extra": "mean: 446.6008516191662 usec\nrounds: 957"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestExtractTags::test_extract_filtered",
            "value": 3803.2637156710125,
            "unit": "iter/sec",
            "range": "stddev: 0.000010107866763247481",
            "extra": "mean: 262.93206960106085 usec\nrounds: 3362"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestExtractTags::test_extract_first_only",
            "value": 178548.25610983733,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010667540090896856",
            "extra": "mean: 5.60072678270703 usec\nrounds: 45096"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchSuccess::test_zerodep",
            "value": 235389.98029776043,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014067092781862848",
            "extra": "mean: 4.248269186033465 usec\nrounds: 10112"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchSuccess::test_jsonrpcserver",
            "value": 12738.743458386747,
            "unit": "iter/sec",
            "range": "stddev: 0.000005839652817088401",
            "extra": "mean: 78.5006781294143 usec\nrounds: 1454"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchError::test_zerodep",
            "value": 179910.71870948188,
            "unit": "iter/sec",
            "range": "stddev: 0.000001200961622327022",
            "extra": "mean: 5.558312518415262 usec\nrounds: 17439"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchError::test_jsonrpcserver",
            "value": 13323.855658142755,
            "unit": "iter/sec",
            "range": "stddev: 0.000005554632270408434",
            "extra": "mean: 75.05334984538496 usec\nrounds: 3896"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchNotFound::test_zerodep",
            "value": 217313.72455460293,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012188272800112684",
            "extra": "mean: 4.601642174462556 usec\nrounds: 27941"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchNotFound::test_jsonrpcserver",
            "value": 17022.873694673923,
            "unit": "iter/sec",
            "range": "stddev: 0.000005181393008451811",
            "extra": "mean: 58.744488030412725 usec\nrounds: 4303"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchBatch::test_zerodep",
            "value": 12114.299124130474,
            "unit": "iter/sec",
            "range": "stddev: 0.000005169089353727",
            "extra": "mean: 82.54707843626709 usec\nrounds: 8389"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchBatch::test_jsonrpcserver",
            "value": 649.7409807582577,
            "unit": "iter/sec",
            "range": "stddev: 0.00006348576340385943",
            "extra": "mean: 1.539074846153285 msec\nrounds: 546"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestSerializeToDict::test_request_to_dict",
            "value": 3111365.0322261197,
            "unit": "iter/sec",
            "range": "stddev: 3.313524142783475e-7",
            "extra": "mean: 321.402339372735 nsec\nrounds: 181588"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestSerializeToDict::test_response_to_dict",
            "value": 5789996.268271726,
            "unit": "iter/sec",
            "range": "stddev: 3.834268416409175e-8",
            "extra": "mean: 172.71168299016765 nsec\nrounds: 197512"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDeserializeFromDict::test_request_from_dict",
            "value": 1687683.109143624,
            "unit": "iter/sec",
            "range": "stddev: 3.21144040127169e-7",
            "extra": "mean: 592.5282978671434 nsec\nrounds: 193088"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDeserializeFromDict::test_response_from_dict",
            "value": 1822009.554640273,
            "unit": "iter/sec",
            "range": "stddev: 3.7169684110613784e-7",
            "extra": "mean: 548.8445422545735 nsec\nrounds: 167814"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestJsonRoundTrip::test_json_round_trip",
            "value": 261602.4695830124,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011833271742141878",
            "extra": "mean: 3.822593882978147 usec\nrounds: 20499"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestIdGeneration::test_next_id",
            "value": 16386113.650533201,
            "unit": "iter/sec",
            "range": "stddev: 7.850006211219487e-9",
            "extra": "mean: 61.02728330383942 nsec\nrounds: 96656"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeSmall::test_zerodep",
            "value": 438717.1620602728,
            "unit": "iter/sec",
            "range": "stddev: 6.018633086503314e-7",
            "extra": "mean: 2.279372877285835 usec\nrounds: 26435"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeSmall::test_a2a_protocol",
            "value": 327964.1105729308,
            "unit": "iter/sec",
            "range": "stddev: 0.000039572640622155794",
            "extra": "mean: 3.0491141187768034 usec\nrounds: 20873"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeMedium::test_zerodep",
            "value": 19841.80510862216,
            "unit": "iter/sec",
            "range": "stddev: 0.0000034342010908393915",
            "extra": "mean: 50.39864037196166 usec\nrounds: 6896"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeMedium::test_a2a_protocol",
            "value": 15869.704291837623,
            "unit": "iter/sec",
            "range": "stddev: 0.00009117215553304716",
            "extra": "mean: 63.013146408426586 usec\nrounds: 6557"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeLarge::test_zerodep",
            "value": 1080.1413923299863,
            "unit": "iter/sec",
            "range": "stddev: 0.00001548607765803546",
            "extra": "mean: 925.8047206605866 usec\nrounds: 852"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeLarge::test_a2a_protocol",
            "value": 872.3353226693376,
            "unit": "iter/sec",
            "range": "stddev: 0.000023296719182015934",
            "extra": "mean: 1.146348169119198 msec\nrounds: 680"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeSmall::test_zerodep",
            "value": 931557.9461103446,
            "unit": "iter/sec",
            "range": "stddev: 4.4129443744835847e-7",
            "extra": "mean: 1.0734705277062264 usec\nrounds: 74918"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeSmall::test_a2a_protocol",
            "value": 1560178.744230748,
            "unit": "iter/sec",
            "range": "stddev: 3.2483442654930965e-7",
            "extra": "mean: 640.9522009563423 nsec\nrounds: 64583"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeMedium::test_zerodep",
            "value": 42528.371265563,
            "unit": "iter/sec",
            "range": "stddev: 0.0000024947486633306677",
            "extra": "mean: 23.513714968194463 usec\nrounds: 12981"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeMedium::test_a2a_protocol",
            "value": 47399.57587186798,
            "unit": "iter/sec",
            "range": "stddev: 0.0000022210085545453883",
            "extra": "mean: 21.097235188416693 usec\nrounds: 14516"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeLarge::test_zerodep",
            "value": 2423.601667098539,
            "unit": "iter/sec",
            "range": "stddev: 0.000039427679853381925",
            "extra": "mean: 412.60905765804705 usec\nrounds: 555"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeLarge::test_a2a_protocol",
            "value": 2885.22280659976,
            "unit": "iter/sec",
            "range": "stddev: 0.000018030092169480204",
            "extra": "mean: 346.59368341071087 usec\nrounds: 2170"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripSmall::test_zerodep",
            "value": 153928.2967675929,
            "unit": "iter/sec",
            "range": "stddev: 0.000001422648529969364",
            "extra": "mean: 6.496531313601424 usec\nrounds: 16734"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripSmall::test_a2a_protocol",
            "value": 145160.093425239,
            "unit": "iter/sec",
            "range": "stddev: 0.000001343154876281261",
            "extra": "mean: 6.888945690263174 usec\nrounds: 18413"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripMedium::test_zerodep",
            "value": 9626.051578596784,
            "unit": "iter/sec",
            "range": "stddev: 0.000006114711112931004",
            "extra": "mean: 103.88475397570775 usec\nrounds: 3898"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripMedium::test_a2a_protocol",
            "value": 9413.258308501005,
            "unit": "iter/sec",
            "range": "stddev: 0.000010081506036579428",
            "extra": "mean: 106.23314130208364 usec\nrounds: 5053"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripLarge::test_zerodep",
            "value": 506.1582066535211,
            "unit": "iter/sec",
            "range": "stddev: 0.00014115957870059756",
            "extra": "mean: 1.9756668702687394 msec\nrounds: 370"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripLarge::test_a2a_protocol",
            "value": 516.4925126348909,
            "unit": "iter/sec",
            "range": "stddev: 0.00003506280493902631",
            "extra": "mean: 1.9361364889850807 msec\nrounds: 454"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeSmall::test_zerodep",
            "value": 422562.91369564895,
            "unit": "iter/sec",
            "range": "stddev: 6.5630576798508e-7",
            "extra": "mean: 2.3665115124614324 usec\nrounds: 42259"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeSmall::test_acp_ref",
            "value": 1351908.0454886146,
            "unit": "iter/sec",
            "range": "stddev: 4.1400340605291933e-7",
            "extra": "mean: 739.6952798210281 nsec\nrounds: 17160"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeMedium::test_zerodep",
            "value": 26962.372408742493,
            "unit": "iter/sec",
            "range": "stddev: 0.000006220835581638266",
            "extra": "mean: 37.08872442084333 usec\nrounds: 7428"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeMedium::test_acp_ref",
            "value": 111382.94371343897,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013433799633507362",
            "extra": "mean: 8.978035295715966 usec\nrounds: 8783"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeLarge::test_zerodep",
            "value": 3151.419593831093,
            "unit": "iter/sec",
            "range": "stddev: 0.00001290435563731105",
            "extra": "mean: 317.31731374568494 usec\nrounds: 2059"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeLarge::test_acp_ref",
            "value": 21476.933331693075,
            "unit": "iter/sec",
            "range": "stddev: 0.000003491580738472652",
            "extra": "mean: 46.561582352370586 usec\nrounds: 6879"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeSmall::test_zerodep",
            "value": 1015412.6521496051,
            "unit": "iter/sec",
            "range": "stddev: 4.427757323798862e-7",
            "extra": "mean: 984.8212919969268 nsec\nrounds: 16804"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeSmall::test_acp_ref",
            "value": 1066438.7770426446,
            "unit": "iter/sec",
            "range": "stddev: 3.984878797885656e-7",
            "extra": "mean: 937.7003364160418 nsec\nrounds: 28215"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeMedium::test_zerodep",
            "value": 280533.6993450896,
            "unit": "iter/sec",
            "range": "stddev: 8.295621191612436e-7",
            "extra": "mean: 3.564634132492873 usec\nrounds: 40706"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeMedium::test_acp_ref",
            "value": 43801.93309715755,
            "unit": "iter/sec",
            "range": "stddev: 0.000002616829702532548",
            "extra": "mean: 22.830042632636534 usec\nrounds: 5606"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeLarge::test_zerodep",
            "value": 10538.965703251482,
            "unit": "iter/sec",
            "range": "stddev: 0.0000053574843833305594",
            "extra": "mean: 94.88597156089804 usec\nrounds: 6646"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeLarge::test_acp_ref",
            "value": 10028.333195134019,
            "unit": "iter/sec",
            "range": "stddev: 0.000005761415857344486",
            "extra": "mean: 99.71746855052875 usec\nrounds: 3434"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripSmall::test_zerodep",
            "value": 170819.38918263858,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013633029209765444",
            "extra": "mean: 5.854136376350163 usec\nrounds: 18273"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripSmall::test_acp_ref",
            "value": 263437.2938926162,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010205329745261542",
            "extra": "mean: 3.795969755169235 usec\nrounds: 18945"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripMedium::test_zerodep",
            "value": 18920.088397944728,
            "unit": "iter/sec",
            "range": "stddev: 0.000004667935637942667",
            "extra": "mean: 52.853875677907986 usec\nrounds: 7368"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripMedium::test_acp_ref",
            "value": 25619.75205089953,
            "unit": "iter/sec",
            "range": "stddev: 0.000003455754677300731",
            "extra": "mean: 39.03238399861443 usec\nrounds: 4612"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripLarge::test_zerodep",
            "value": 1725.1606922484418,
            "unit": "iter/sec",
            "range": "stddev: 0.000022459687182528907",
            "extra": "mean: 579.6561471016806 usec\nrounds: 1312"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripLarge::test_acp_ref",
            "value": 3287.4611844878164,
            "unit": "iter/sec",
            "range": "stddev: 0.000014901621803495161",
            "extra": "mean: 304.18610103096904 usec\nrounds: 584"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_parse_zerodep",
            "value": 671068.4942064411,
            "unit": "iter/sec",
            "range": "stddev: 4.93042891254477e-7",
            "extra": "mean: 1.4901608533753776 usec\nrounds: 28038"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_parse_reference",
            "value": 331279.26594636164,
            "unit": "iter/sec",
            "range": "stddev: 6.954956737908671e-7",
            "extra": "mean: 3.018601231028786 usec\nrounds: 16092"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_list_parse_zerodep",
            "value": 13967.556051460579,
            "unit": "iter/sec",
            "range": "stddev: 0.0000042896956201725995",
            "extra": "mean: 71.59448627345445 usec\nrounds: 1639"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_list_parse_reference",
            "value": 7259.601268743786,
            "unit": "iter/sec",
            "range": "stddev: 0.00000889505816745269",
            "extra": "mean: 137.748612214489 usec\nrounds: 2620"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_call_result_parse_zerodep",
            "value": 168368.49004611195,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011277042396915158",
            "extra": "mean: 5.939353614955653 usec\nrounds: 22960"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_call_result_parse_reference",
            "value": 124135.33616992913,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013063701944060568",
            "extra": "mean: 8.055723944961956 usec\nrounds: 11744"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_initialize_parse_zerodep",
            "value": 256534.30215724165,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011683646347165032",
            "extra": "mean: 3.8981141765090506 usec\nrounds: 18051"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_initialize_parse_reference",
            "value": 313990.21779265034,
            "unit": "iter/sec",
            "range": "stddev: 6.889868214814099e-7",
            "extra": "mean: 3.184812593940012 usec\nrounds: 20725"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_round_trip_zerodep",
            "value": 502356.2527773137,
            "unit": "iter/sec",
            "range": "stddev: 5.555053853221777e-7",
            "extra": "mean: 1.9906191959817878 usec\nrounds: 48563"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_round_trip_reference",
            "value": 148714.11599357252,
            "unit": "iter/sec",
            "range": "stddev: 0.000001232523414957161",
            "extra": "mean: 6.7243112284191 usec\nrounds: 10616"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_json_serialize_zerodep",
            "value": 230397.30313030924,
            "unit": "iter/sec",
            "range": "stddev: 9.05648776559421e-7",
            "extra": "mean: 4.340328582033858 usec\nrounds: 26450"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_round_trip_zerodep",
            "value": 5766.82229264199,
            "unit": "iter/sec",
            "range": "stddev: 0.00005970296006527244",
            "extra": "mean: 173.40572489565372 usec\nrounds: 3097"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_transport_ping_zerodep",
            "value": 7313.795052301227,
            "unit": "iter/sec",
            "range": "stddev: 0.000020389353390577032",
            "extra": "mean: 136.72792207724743 usec\nrounds: 77"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_throughput_zerodep",
            "value": 2542.5123530419733,
            "unit": "iter/sec",
            "range": "stddev: 0.00006675869947375635",
            "extra": "mean: 393.3117566974871 usec\nrounds: 1344"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_round_trip_sdk",
            "value": 3576.132894784402,
            "unit": "iter/sec",
            "range": "stddev: 0.000024430864073343",
            "extra": "mean: 279.6316662220373 usec\nrounds: 1498"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_start_initialize_shutdown_zerodep",
            "value": 67.32546066205458,
            "unit": "iter/sec",
            "range": "stddev: 0.0008123557347060829",
            "extra": "mean: 14.853221799990024 msec\nrounds: 5"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_start_initialize_shutdown_sdk",
            "value": 41.97550282791765,
            "unit": "iter/sec",
            "range": "stddev: 0.000727476658818393",
            "extra": "mean: 23.823419199993623 msec\nrounds: 5"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_tools_list_encode_parse_zerodep",
            "value": 3251.550900615314,
            "unit": "iter/sec",
            "range": "stddev: 0.00001025507761619381",
            "extra": "mean: 307.54554689910066 usec\nrounds: 2015"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_tools_list_encode_parse_sdk",
            "value": 1740.7164293237975,
            "unit": "iter/sec",
            "range": "stddev: 0.000035497384736518986",
            "extra": "mean: 574.4761083161961 usec\nrounds: 1034"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteSmall::test_zerodep_json",
            "value": 5072.742662520929,
            "unit": "iter/sec",
            "range": "stddev: 0.00001928987179304681",
            "extra": "mean: 197.13201842236643 usec\nrounds: 2171"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteSmall::test_zerodep_sqlite",
            "value": 156.5427714082848,
            "unit": "iter/sec",
            "range": "stddev: 0.0010885581167494555",
            "extra": "mean: 6.388030510791611 msec\nrounds: 139"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteSmall::test_zerodep_sqlite_batched",
            "value": 228.616243837903,
            "unit": "iter/sec",
            "range": "stddev: 0.0005375030447743919",
            "extra": "mean: 4.374142375941735 msec\nrounds: 133"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteSmall::test_shelve",
            "value": 3148.9212038785226,
            "unit": "iter/sec",
            "range": "stddev: 0.000023208869869870523",
            "extra": "mean: 317.5690769169775 usec\nrounds: 13"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteLarge::test_zerodep_json",
            "value": 116.50045779348052,
            "unit": "iter/sec",
            "range": "stddev: 0.00008063409940993345",
            "extra": "mean: 8.58365725714737 msec\nrounds: 105"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteLarge::test_zerodep_sqlite",
            "value": 10.057036612541333,
            "unit": "iter/sec",
            "range": "stddev: 0.001548801307605564",
            "extra": "mean: 99.43286859997897 msec\nrounds: 10"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteLarge::test_zerodep_sqlite_batched",
            "value": 59.75602882431858,
            "unit": "iter/sec",
            "range": "stddev: 0.0011015976904401208",
            "extra": "mean: 16.734713127272535 msec\nrounds: 55"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteLarge::test_shelve",
            "value": 155.50076418950025,
            "unit": "iter/sec",
            "range": "stddev: 0.00022852545978220895",
            "extra": "mean: 6.430836563486949 msec\nrounds: 126"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestReadSmall::test_zerodep_json",
            "value": 2084.327791498949,
            "unit": "iter/sec",
            "range": "stddev: 0.00019100748542834898",
            "extra": "mean: 479.77098615609196 usec\nrounds: 3973"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestReadSmall::test_zerodep_sqlite",
            "value": 2715.17628769595,
            "unit": "iter/sec",
            "range": "stddev: 0.0002774619165717354",
            "extra": "mean: 368.30021112499554 usec\nrounds: 1672"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestReadSmall::test_shelve",
            "value": 11290.73746717934,
            "unit": "iter/sec",
            "range": "stddev: 0.0000067870707322324715",
            "extra": "mean: 88.56817394850121 usec\nrounds: 6019"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestIterateSmall::test_zerodep_json",
            "value": 2014.6347158075187,
            "unit": "iter/sec",
            "range": "stddev: 0.0005447291273973417",
            "extra": "mean: 496.3678984352127 usec\nrounds: 3072"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestIterateSmall::test_zerodep_sqlite",
            "value": 2560.7820467818487,
            "unit": "iter/sec",
            "range": "stddev: 0.00026142042168162034",
            "extra": "mean: 390.5057055740868 usec\nrounds: 1722"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestIterateSmall::test_shelve",
            "value": 9858.597569943955,
            "unit": "iter/sec",
            "range": "stddev: 0.000006470089121948633",
            "extra": "mean: 101.4343057321575 usec\nrounds: 5809"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_encode_small",
            "value": 859542.064941519,
            "unit": "iter/sec",
            "range": "stddev: 4.879375620192547e-7",
            "extra": "mean: 1.1634101933894734 usec\nrounds: 30098"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_encode_medium",
            "value": 97272.80816437396,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015151596652908663",
            "extra": "mean: 10.280365282661272 usec\nrounds: 21816"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_encode_large",
            "value": 13959.249176245714,
            "unit": "iter/sec",
            "range": "stddev: 0.000006796299810086845",
            "extra": "mean: 71.63709074709318 usec\nrounds: 8419"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_decode_small",
            "value": 350386.58018769877,
            "unit": "iter/sec",
            "range": "stddev: 7.20384346575427e-7",
            "extra": "mean: 2.8539905822429317 usec\nrounds: 17733"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_decode_medium",
            "value": 38060.023090152084,
            "unit": "iter/sec",
            "range": "stddev: 0.0000029358526508704645",
            "extra": "mean: 26.27428779092746 usec\nrounds: 11491"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_decode_large",
            "value": 4406.801313051301,
            "unit": "iter/sec",
            "range": "stddev: 0.00002329272177300898",
            "extra": "mean: 226.92196197690447 usec\nrounds: 789"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_roundtrip_small",
            "value": 245130.18725730805,
            "unit": "iter/sec",
            "range": "stddev: 0.000001012865805914476",
            "extra": "mean: 4.079464921023051 usec\nrounds: 27381"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_roundtrip_medium",
            "value": 26660.905965350936,
            "unit": "iter/sec",
            "range": "stddev: 0.000003509139669440837",
            "extra": "mean: 37.50810273662946 usec\nrounds: 11038"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_roundtrip_large",
            "value": 3338.806916282419,
            "unit": "iter/sec",
            "range": "stddev: 0.000010563725666682484",
            "extra": "mean: 299.5081851314259 usec\nrounds: 2744"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_to_dict_large",
            "value": 16041.250417066794,
            "unit": "iter/sec",
            "range": "stddev: 0.000004234345183047193",
            "extra": "mean: 62.33927991898114 usec\nrounds: 9292"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_from_dict_large",
            "value": 10184.796880805003,
            "unit": "iter/sec",
            "range": "stddev: 0.0000064444785063131155",
            "extra": "mean: 98.18556145038804 usec\nrounds: 7388"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_zerodep_small",
            "value": 853710.3644499843,
            "unit": "iter/sec",
            "range": "stddev: 6.371917574925683e-7",
            "extra": "mean: 1.1713574552234294 usec\nrounds: 51531"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_google_small",
            "value": 9072819.556605086,
            "unit": "iter/sec",
            "range": "stddev: 1.1167537578939958e-8",
            "extra": "mean: 110.21931977827023 nsec\nrounds: 45044"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_zerodep_medium",
            "value": 96935.49614177442,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015212725002460217",
            "extra": "mean: 10.31613846116221 usec\nrounds: 24534"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_google_medium",
            "value": 4569662.563756522,
            "unit": "iter/sec",
            "range": "stddev: 4.484998623486578e-8",
            "extra": "mean: 218.8345388850645 nsec\nrounds: 197161"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_zerodep_large",
            "value": 14165.676488810139,
            "unit": "iter/sec",
            "range": "stddev: 0.000005124886656944453",
            "extra": "mean: 70.59316939716417 usec\nrounds: 8790"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_google_large",
            "value": 640725.5021438159,
            "unit": "iter/sec",
            "range": "stddev: 6.0629760465128e-7",
            "extra": "mean: 1.5607307601368772 usec\nrounds: 105341"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_zerodep_small",
            "value": 357911.66052618704,
            "unit": "iter/sec",
            "range": "stddev: 7.852262594809463e-7",
            "extra": "mean: 2.79398552852355 usec\nrounds: 42152"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_google_small",
            "value": 2269737.2435044483,
            "unit": "iter/sec",
            "range": "stddev: 0.000014577190319954845",
            "extra": "mean: 440.5796322291524 nsec\nrounds: 123901"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_zerodep_medium",
            "value": 37981.22905236156,
            "unit": "iter/sec",
            "range": "stddev: 0.000002809022050202593",
            "extra": "mean: 26.32879516935545 usec\nrounds: 14988"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_google_medium",
            "value": 1337184.6914451583,
            "unit": "iter/sec",
            "range": "stddev: 7.142534358601326e-7",
            "extra": "mean: 747.8398506935141 nsec\nrounds: 104921"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_zerodep_large",
            "value": 4566.163673007192,
            "unit": "iter/sec",
            "range": "stddev: 0.000009257596283310905",
            "extra": "mean: 219.00222410148916 usec\nrounds: 3369"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_google_large",
            "value": 331143.5297565349,
            "unit": "iter/sec",
            "range": "stddev: 0.000001211553230169651",
            "extra": "mean: 3.019838559839068 usec\nrounds: 80135"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_zerodep_small",
            "value": 248509.93765735955,
            "unit": "iter/sec",
            "range": "stddev: 0.000001219156194112163",
            "extra": "mean: 4.023983947791978 usec\nrounds: 26787"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_google_small",
            "value": 1828682.1095253143,
            "unit": "iter/sec",
            "range": "stddev: 7.122181547186098e-7",
            "extra": "mean: 546.8419003998339 nsec\nrounds: 80639"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_zerodep_medium",
            "value": 26774.241614011848,
            "unit": "iter/sec",
            "range": "stddev: 0.0000035349767574800804",
            "extra": "mean: 37.34933054001675 usec\nrounds: 10023"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_google_medium",
            "value": 953031.8997402536,
            "unit": "iter/sec",
            "range": "stddev: 8.58022046916698e-7",
            "extra": "mean: 1.0492828207246236 usec\nrounds: 66003"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_zerodep_large",
            "value": 3374.5722819814137,
            "unit": "iter/sec",
            "range": "stddev: 0.00001256026383672065",
            "extra": "mean: 296.3338510600342 usec\nrounds: 141"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_google_large",
            "value": 215536.92995664122,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013351050143900639",
            "extra": "mean: 4.639576151526174 usec\nrounds: 74168"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[10items]",
            "value": 302054.7932153148,
            "unit": "iter/sec",
            "range": "stddev: 8.457694342783962e-7",
            "extra": "mean: 3.310657610677829 usec\nrounds: 26356"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[50items]",
            "value": 161247.07080367653,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012697568902253584",
            "extra": "mean: 6.201663044270317 usec\nrounds: 40213"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[100items]",
            "value": 103792.10026301113,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015579184531467583",
            "extra": "mean: 9.634644616170029 usec\nrounds: 32894"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[500items]",
            "value": 20048.831730446964,
            "unit": "iter/sec",
            "range": "stddev: 0.0000034790115091615137",
            "extra": "mean: 49.878218015135495 usec\nrounds: 9192"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[1Kitems]",
            "value": 9938.875485867771,
            "unit": "iter/sec",
            "range": "stddev: 0.000005800867738980443",
            "extra": "mean: 100.6150043253801 usec\nrounds: 6474"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[5Kitems]",
            "value": 1980.3509916307928,
            "unit": "iter/sec",
            "range": "stddev: 0.000012731194077503552",
            "extra": "mean: 504.9609913728037 usec\nrounds: 1739"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[10Kitems]",
            "value": 991.4579500387385,
            "unit": "iter/sec",
            "range": "stddev: 0.000017941095659183557",
            "extra": "mean: 1.0086156452332928 msec\nrounds: 902"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[50Kitems]",
            "value": 145.22721920269095,
            "unit": "iter/sec",
            "range": "stddev: 0.000059824245746861976",
            "extra": "mean: 6.885761536233221 msec\nrounds: 138"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[10items]",
            "value": 153814.7670006338,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013931898029496973",
            "extra": "mean: 6.501326364820874 usec\nrounds: 27745"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[50items]",
            "value": 71456.14240426588,
            "unit": "iter/sec",
            "range": "stddev: 0.000001923607371773321",
            "extra": "mean: 13.99459817383454 usec\nrounds: 27930"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[100items]",
            "value": 41505.603427377166,
            "unit": "iter/sec",
            "range": "stddev: 0.0000025847940468943347",
            "extra": "mean: 24.093132430894816 usec\nrounds: 22827"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[500items]",
            "value": 6534.752441990203,
            "unit": "iter/sec",
            "range": "stddev: 0.000014290446039744887",
            "extra": "mean: 153.0279852032839 usec\nrounds: 5204"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[1Kitems]",
            "value": 3209.5995970484064,
            "unit": "iter/sec",
            "range": "stddev: 0.000022052033169175836",
            "extra": "mean: 311.56534320343707 usec\nrounds: 2972"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[5Kitems]",
            "value": 628.1368772677163,
            "unit": "iter/sec",
            "range": "stddev: 0.00003242334384375652",
            "extra": "mean: 1.5920096975516265 msec\nrounds: 572"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[10Kitems]",
            "value": 311.5393477288132,
            "unit": "iter/sec",
            "range": "stddev: 0.00008287815532551027",
            "extra": "mean: 3.209867412544221 msec\nrounds: 303"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[50Kitems]",
            "value": 50.96507548483349,
            "unit": "iter/sec",
            "range": "stddev: 0.0003039116974144325",
            "extra": "mean: 19.621279679995496 msec\nrounds: 50"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[10items]",
            "value": 98120.89324713984,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017114274026964647",
            "extra": "mean: 10.191509340230647 usec\nrounds: 19217"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[50items]",
            "value": 45828.2801404719,
            "unit": "iter/sec",
            "range": "stddev: 0.000003809745420136222",
            "extra": "mean: 21.820587570269286 usec\nrounds: 20275"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[100items]",
            "value": 28245.160554004196,
            "unit": "iter/sec",
            "range": "stddev: 0.000003775449538596624",
            "extra": "mean: 35.40429512121269 usec\nrounds: 15885"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[500items]",
            "value": 5047.70685751644,
            "unit": "iter/sec",
            "range": "stddev: 0.000014852738770814617",
            "extra": "mean: 198.10976117024703 usec\nrounds: 4141"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[1Kitems]",
            "value": 2458.543240383007,
            "unit": "iter/sec",
            "range": "stddev: 0.000011333489650383346",
            "extra": "mean: 406.7449307274391 usec\nrounds: 2021"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[5Kitems]",
            "value": 484.87139033432373,
            "unit": "iter/sec",
            "range": "stddev: 0.000035513575443986593",
            "extra": "mean: 2.062402566813624 msec\nrounds: 464"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[10Kitems]",
            "value": 240.87006745240805,
            "unit": "iter/sec",
            "range": "stddev: 0.00024281775020175994",
            "extra": "mean: 4.151615892238596 msec\nrounds: 232"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[50Kitems]",
            "value": 38.26536267535292,
            "unit": "iter/sec",
            "range": "stddev: 0.00019695865533527653",
            "extra": "mean: 26.13329471052183 msec\nrounds: 38"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[10items]",
            "value": 4881896.203589366,
            "unit": "iter/sec",
            "range": "stddev: 2.5223574006313365e-7",
            "extra": "mean: 204.8384394704582 nsec\nrounds: 191792"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[50items]",
            "value": 6014908.624712704,
            "unit": "iter/sec",
            "range": "stddev: 1.973927731429085e-8",
            "extra": "mean: 166.25356466620707 nsec\nrounds: 60028"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[100items]",
            "value": 5033192.735428377,
            "unit": "iter/sec",
            "range": "stddev: 4.107029537355288e-8",
            "extra": "mean: 198.6810465176612 nsec\nrounds: 196156"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[500items]",
            "value": 401704.3301511732,
            "unit": "iter/sec",
            "range": "stddev: 6.550997831610174e-7",
            "extra": "mean: 2.4893931305735997 usec\nrounds: 177305"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[1Kitems]",
            "value": 184833.51479514648,
            "unit": "iter/sec",
            "range": "stddev: 9.95024521180551e-7",
            "extra": "mean: 5.410274219522979 usec\nrounds: 118653"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[5Kitems]",
            "value": 34634.56991749795,
            "unit": "iter/sec",
            "range": "stddev: 0.0000023729079724238823",
            "extra": "mean: 28.872886320865895 usec\nrounds: 26003"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[10Kitems]",
            "value": 17264.321649350743,
            "unit": "iter/sec",
            "range": "stddev: 0.0000033837352589297445",
            "extra": "mean: 57.92292453249137 usec\nrounds: 14801"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[50Kitems]",
            "value": 3186.852812113949,
            "unit": "iter/sec",
            "range": "stddev: 0.000007420594279427244",
            "extra": "mean: 313.7892017474964 usec\nrounds: 2290"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[10items]",
            "value": 2203807.2230804116,
            "unit": "iter/sec",
            "range": "stddev: 6.459649784065895e-7",
            "extra": "mean: 453.76019713840117 nsec\nrounds: 153989"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[50items]",
            "value": 1934552.8050950682,
            "unit": "iter/sec",
            "range": "stddev: 1.1472274285939086e-7",
            "extra": "mean: 516.9153291480498 nsec\nrounds: 93818"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[100items]",
            "value": 1570077.8458121158,
            "unit": "iter/sec",
            "range": "stddev: 1.3494194556322318e-7",
            "extra": "mean: 636.9110949927164 nsec\nrounds: 77846"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[500items]",
            "value": 560470.0978264717,
            "unit": "iter/sec",
            "range": "stddev: 9.24380693225523e-7",
            "extra": "mean: 1.7842165066040903 usec\nrounds: 92533"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[1Kitems]",
            "value": 335591.9304515662,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011251651237824038",
            "extra": "mean: 2.9798094330051943 usec\nrounds: 140549"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[5Kitems]",
            "value": 78801.82258504319,
            "unit": "iter/sec",
            "range": "stddev: 0.00003388616136145764",
            "extra": "mean: 12.690061818313866 usec\nrounds: 44647"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[10Kitems]",
            "value": 40936.49663115272,
            "unit": "iter/sec",
            "range": "stddev: 0.0000033828008586029854",
            "extra": "mean: 24.42807964272641 usec\nrounds: 22011"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[50Kitems]",
            "value": 5296.9660069798365,
            "unit": "iter/sec",
            "range": "stddev: 0.000012263875249210477",
            "extra": "mean: 188.7873168682403 usec\nrounds: 5122"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParseSimple::test_zerodep",
            "value": 120269.84100959153,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017341416908470758",
            "extra": "mean: 8.314636417622353 usec\nrounds: 27097"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParseSimple::test_packaging",
            "value": 279455.07655989425,
            "unit": "iter/sec",
            "range": "stddev: 9.460521787815477e-7",
            "extra": "mean: 3.578392678744825 usec\nrounds: 58432"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParsePrerelease::test_zerodep",
            "value": 87701.11140979604,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018799275450713416",
            "extra": "mean: 11.402364051321499 usec\nrounds: 23689"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParsePrerelease::test_packaging",
            "value": 84497.42526741934,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018327374291766443",
            "extra": "mean: 11.8346801317931 usec\nrounds: 14878"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParseComplex::test_zerodep",
            "value": 77682.56168279174,
            "unit": "iter/sec",
            "range": "stddev: 0.000002060320207670443",
            "extra": "mean: 12.872901952994173 usec\nrounds: 12596"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParseComplex::test_packaging",
            "value": 78698.94919014967,
            "unit": "iter/sec",
            "range": "stddev: 0.0000021899211939710823",
            "extra": "mean: 12.706649965348772 usec\nrounds: 21775"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestSort::test_zerodep",
            "value": 988787.1746088199,
            "unit": "iter/sec",
            "range": "stddev: 4.057840897032436e-7",
            "extra": "mean: 1.0113399785910615 usec\nrounds: 91744"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestSort::test_packaging",
            "value": 924162.331793627,
            "unit": "iter/sec",
            "range": "stddev: 5.38634771435621e-7",
            "extra": "mean: 1.082060981709984 usec\nrounds: 37011"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestCompare::test_zerodep",
            "value": 533298.0936932955,
            "unit": "iter/sec",
            "range": "stddev: 6.884548507685581e-7",
            "extra": "mean: 1.8751238975459545 usec\nrounds: 69162"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestCompare::test_packaging",
            "value": 492017.358451305,
            "unit": "iter/sec",
            "range": "stddev: 6.951429290133908e-7",
            "extra": "mean: 2.0324486175602483 usec\nrounds: 52022"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestPropertyAccess::test_zerodep",
            "value": 1437459.8182297503,
            "unit": "iter/sec",
            "range": "stddev: 4.550935464012392e-7",
            "extra": "mean: 695.6716196989162 nsec\nrounds: 27861"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestPropertyAccess::test_packaging",
            "value": 191718.84386439534,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011456252359825166",
            "extra": "mean: 5.215971366420872 usec\nrounds: 33876"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSmall::test_zerodep",
            "value": 6004.110528719823,
            "unit": "iter/sec",
            "range": "stddev: 0.00022972685204358947",
            "extra": "mean: 166.5525634840731 usec\nrounds: 2032"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSmall::test_readability_lxml",
            "value": 2458.2739763113923,
            "unit": "iter/sec",
            "range": "stddev: 0.000021255747772181817",
            "extra": "mean: 406.7894830422794 usec\nrounds: 737"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSmall::test_mozilla_js",
            "value": 85.0857548123181,
            "unit": "iter/sec",
            "range": "stddev: 0.0029534404742874994",
            "extra": "mean: 11.752848666686885 msec\nrounds: 9"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestMedium::test_zerodep",
            "value": 620.1809299480373,
            "unit": "iter/sec",
            "range": "stddev: 0.00007670062857031186",
            "extra": "mean: 1.6124326816753078 msec\nrounds: 311"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestMedium::test_readability_lxml",
            "value": 385.7736257899827,
            "unit": "iter/sec",
            "range": "stddev: 0.00008115975309934227",
            "extra": "mean: 2.5921937974692066 msec\nrounds: 316"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestMedium::test_mozilla_js",
            "value": 53.846276078625706,
            "unit": "iter/sec",
            "range": "stddev: 0.004618923181662036",
            "extra": "mean: 18.571386413794183 msec\nrounds: 29"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestLarge::test_zerodep",
            "value": 52.44479461938273,
            "unit": "iter/sec",
            "range": "stddev: 0.0005006162634899384",
            "extra": "mean: 19.067669294111724 msec\nrounds: 51"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestLarge::test_readability_lxml",
            "value": 45.78391094591655,
            "unit": "iter/sec",
            "range": "stddev: 0.00038453883356936747",
            "extra": "mean: 21.841733904761355 msec\nrounds: 42"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestLarge::test_mozilla_js",
            "value": 1.9968056229842055,
            "unit": "iter/sec",
            "range": "stddev: 0.032548660367756506",
            "extra": "mean: 500.7998717999953 msec\nrounds: 5"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestIsProbablyReadable::test_zerodep",
            "value": 1132.5001619431353,
            "unit": "iter/sec",
            "range": "stddev: 0.00010916656258283589",
            "extra": "mean: 883.0020812396243 usec\nrounds: 677"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticSmall::test_zerodep",
            "value": 4010.062677490839,
            "unit": "iter/sec",
            "range": "stddev: 0.00002735638208043129",
            "extra": "mean: 249.37266083474688 usec\nrounds: 2058"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticSmall::test_readability_lxml",
            "value": 2019.5224508365502,
            "unit": "iter/sec",
            "range": "stddev: 0.000020536648243535312",
            "extra": "mean: 495.1665675148936 usec\nrounds: 1059"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticSmall::test_mozilla_js",
            "value": 150.49944298746013,
            "unit": "iter/sec",
            "range": "stddev: 0.002358403033725579",
            "extra": "mean: 6.6445428644099485 msec\nrounds: 118"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticMedium::test_zerodep",
            "value": 1615.6371995399197,
            "unit": "iter/sec",
            "range": "stddev: 0.00004882498419827008",
            "extra": "mean: 618.9508388917803 usec\nrounds: 1049"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticMedium::test_readability_lxml",
            "value": 573.812570688809,
            "unit": "iter/sec",
            "range": "stddev: 0.0001784106861098053",
            "extra": "mean: 1.7427293354685351 msec\nrounds: 468"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticMedium::test_mozilla_js",
            "value": 100.2735370171572,
            "unit": "iter/sec",
            "range": "stddev: 0.0018901089540023606",
            "extra": "mean: 9.972720916675115 msec\nrounds: 96"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticLarge::test_zerodep",
            "value": 330.6341546920457,
            "unit": "iter/sec",
            "range": "stddev: 0.00018982973042359292",
            "extra": "mean: 3.0244909239077407 msec\nrounds: 184"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticLarge::test_readability_lxml",
            "value": 107.50347268628595,
            "unit": "iter/sec",
            "range": "stddev: 0.0005205629433354225",
            "extra": "mean: 9.302025088232973 msec\nrounds: 102"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticLarge::test_mozilla_js",
            "value": 29.116627921785486,
            "unit": "iter/sec",
            "range": "stddev: 0.0017129210386268305",
            "extra": "mean: 34.34463642858126 msec\nrounds: 28"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfTiny::test_zerodep",
            "value": 87068.81633585069,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018244691065977342",
            "extra": "mean: 11.485168193199026 usec\nrounds: 15179"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfTiny::test_allof_merge_js",
            "value": 9961.930951266502,
            "unit": "iter/sec",
            "range": "stddev: 0.0000543677200703342",
            "extra": "mean: 100.38214527805634 usec\nrounds: 1122"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfSmall::test_zerodep",
            "value": 46161.79644034776,
            "unit": "iter/sec",
            "range": "stddev: 0.0000027603995992620807",
            "extra": "mean: 21.662935091623712 usec\nrounds: 8381"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfSmall::test_allof_merge_js",
            "value": 8698.499536446676,
            "unit": "iter/sec",
            "range": "stddev: 0.000039224616735635105",
            "extra": "mean: 114.96235595691007 usec\nrounds: 1444"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfMedium::test_zerodep",
            "value": 16980.950727896907,
            "unit": "iter/sec",
            "range": "stddev: 0.000004971107403361023",
            "extra": "mean: 58.889517791083655 usec\nrounds: 6661"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfMedium::test_allof_merge_js",
            "value": 4200.052272658204,
            "unit": "iter/sec",
            "range": "stddev: 0.0001471863811994487",
            "extra": "mean: 238.09227482949925 usec\nrounds: 735"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfLarge::test_zerodep",
            "value": 5333.410981646717,
            "unit": "iter/sec",
            "range": "stddev: 0.000012769958592117745",
            "extra": "mean: 187.49727021622567 usec\nrounds: 3401"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfLarge::test_allof_merge_js",
            "value": 1827.252861699804,
            "unit": "iter/sec",
            "range": "stddev: 0.00015389716348812688",
            "extra": "mean: 547.2696313468891 usec\nrounds: 670"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfXlarge::test_zerodep",
            "value": 938.3815193673164,
            "unit": "iter/sec",
            "range": "stddev: 0.000024060753508984337",
            "extra": "mean: 1.0656646357168549 msec\nrounds: 560"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfXlarge::test_allof_merge_js",
            "value": 496.3763641707035,
            "unit": "iter/sec",
            "range": "stddev: 0.00014939462795962688",
            "extra": "mean: 2.014600356063893 msec\nrounds: 264"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchValidateMedium::test_ours",
            "value": 61879.92782800895,
            "unit": "iter/sec",
            "range": "stddev: 0.0000020999005465046572",
            "extra": "mean: 16.160329126100986 usec\nrounds: 12597"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchValidateMedium::test_jsonschema_ref",
            "value": 462.2198169090622,
            "unit": "iter/sec",
            "range": "stddev: 0.0001052173216373614",
            "extra": "mean: 2.163472796746708 msec\nrounds: 369"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchValidateLarge::test_ours",
            "value": 19968.54632961264,
            "unit": "iter/sec",
            "range": "stddev: 0.000004093226271427744",
            "extra": "mean: 50.07875803743589 usec\nrounds: 6563"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchValidateLarge::test_jsonschema_ref",
            "value": 160.04704822532952,
            "unit": "iter/sec",
            "range": "stddev: 0.0001025275434033124",
            "extra": "mean: 6.248162718953145 msec\nrounds: 153"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchResolveOnceVsEveryTime::test_resolve_every_time",
            "value": 2694.4658366053245,
            "unit": "iter/sec",
            "range": "stddev: 0.000014645404787384653",
            "extra": "mean: 371.1310740758434 usec\nrounds: 1944"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchResolveOnceVsEveryTime::test_resolve_once",
            "value": 9188.914855660896,
            "unit": "iter/sec",
            "range": "stddev: 0.000006062297383016577",
            "extra": "mean: 108.82677832017812 usec\nrounds: 6559"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeSmallRGBA::test_zerodep",
            "value": 1089.1112593909206,
            "unit": "iter/sec",
            "range": "stddev: 0.000019843810823647433",
            "extra": "mean: 918.1798382648659 usec\nrounds: 946"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeSmallRGBA::test_pillow",
            "value": 30812.229024499757,
            "unit": "iter/sec",
            "range": "stddev: 0.000003464633291696127",
            "extra": "mean: 32.454646471856 usec\nrounds: 3103"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumRGBA::test_zerodep",
            "value": 58.49697155126927,
            "unit": "iter/sec",
            "range": "stddev: 0.0005275380464435733",
            "extra": "mean: 17.094902068965347 msec\nrounds: 58"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumRGBA::test_pillow",
            "value": 856.5783381005238,
            "unit": "iter/sec",
            "range": "stddev: 0.000015552095757631164",
            "extra": "mean: 1.1674355461959454 msec\nrounds: 736"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeLargeRGBA::test_zerodep",
            "value": 3.0162423431620002,
            "unit": "iter/sec",
            "range": "stddev: 0.01603131870584721",
            "extra": "mean: 331.5383467999709 msec\nrounds: 5"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeLargeRGBA::test_pillow",
            "value": 45.853623811686596,
            "unit": "iter/sec",
            "range": "stddev: 0.00018509904187607567",
            "extra": "mean: 21.80852715385894 msec\nrounds: 26"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumRGB::test_zerodep",
            "value": 66.85358049695812,
            "unit": "iter/sec",
            "range": "stddev: 0.00013067609528099035",
            "extra": "mean: 14.958061970151332 msec\nrounds: 67"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumRGB::test_pillow",
            "value": 1055.1502854128696,
            "unit": "iter/sec",
            "range": "stddev: 0.000016788545625828443",
            "extra": "mean: 947.7322935175156 usec\nrounds: 879"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumGray::test_zerodep",
            "value": 268.9242932665818,
            "unit": "iter/sec",
            "range": "stddev: 0.000044583257596503213",
            "extra": "mean: 3.7185186501864695 msec\nrounds: 263"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumGray::test_pillow",
            "value": 4120.168868317975,
            "unit": "iter/sec",
            "range": "stddev: 0.000008474998659315612",
            "extra": "mean: 242.70849859807856 usec\nrounds: 2497"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeSmallRGBA::test_zerodep",
            "value": 118.90174284635627,
            "unit": "iter/sec",
            "range": "stddev: 0.0003774228423474851",
            "extra": "mean: 8.410305652896868 msec\nrounds: 121"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeSmallRGBA::test_pillow",
            "value": 2541.6044834878053,
            "unit": "iter/sec",
            "range": "stddev: 0.000010453711660931435",
            "extra": "mean: 393.45224896192946 usec\nrounds: 1683"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeMediumRGBA::test_zerodep",
            "value": 6.837774029948177,
            "unit": "iter/sec",
            "range": "stddev: 0.0005204965504496072",
            "extra": "mean: 146.2464240000015 msec\nrounds: 7"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeMediumRGBA::test_pillow",
            "value": 118.54227818866713,
            "unit": "iter/sec",
            "range": "stddev: 0.00004783776596076486",
            "extra": "mean: 8.435808854697733 msec\nrounds: 117"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeLargeRGBA::test_zerodep",
            "value": 0.4157328103506812,
            "unit": "iter/sec",
            "range": "stddev: 0.04884136989180824",
            "extra": "mean: 2.4053910952000024 sec\nrounds: 5"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeLargeRGBA::test_pillow",
            "value": 7.009140739593224,
            "unit": "iter/sec",
            "range": "stddev: 0.001465522137089752",
            "extra": "mean: 142.6708404285851 msec\nrounds: 7"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeBmpMediumRGB::test_zerodep",
            "value": 2758.022707019908,
            "unit": "iter/sec",
            "range": "stddev: 0.000023069190257107143",
            "extra": "mean: 362.5785956927518 usec\nrounds: 2367"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeBmpMediumRGB::test_pillow",
            "value": 17275.76140942234,
            "unit": "iter/sec",
            "range": "stddev: 0.000004374994012336543",
            "extra": "mean: 57.88456880717234 usec\nrounds: 4578"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeBmpMediumRGB::test_zerodep",
            "value": 2969.0136598491717,
            "unit": "iter/sec",
            "range": "stddev: 0.000009814415100767722",
            "extra": "mean: 336.8121923867473 usec\nrounds: 2443"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeBmpMediumRGB::test_pillow",
            "value": 24128.084961109158,
            "unit": "iter/sec",
            "range": "stddev: 0.000003875334147694119",
            "extra": "mean: 41.44547740161929 usec\nrounds: 4049"
          },
          {
            "name": "png/test_png_benchmark.py::TestMatrixRoundTrip::test_zerodep_encode",
            "value": 19.259053431410074,
            "unit": "iter/sec",
            "range": "stddev: 0.0013646740326532828",
            "extra": "mean: 51.923631842106786 msec\nrounds: 19"
          },
          {
            "name": "png/test_png_benchmark.py::TestMatrixRoundTrip::test_zerodep_decode",
            "value": 97.38995514064204,
            "unit": "iter/sec",
            "range": "stddev: 0.00008538783318273452",
            "extra": "mean: 10.267999390243968 msec\nrounds: 82"
          },
          {
            "name": "png/test_png_benchmark.py::TestMatrixRoundTrip::test_pillow_encode",
            "value": 508.6334707319336,
            "unit": "iter/sec",
            "range": "stddev: 0.000031762023776905085",
            "extra": "mean: 1.9660522901903807 msec\nrounds: 479"
          },
          {
            "name": "png/test_png_benchmark.py::TestMatrixRoundTrip::test_pillow_decode",
            "value": 5223.278948334391,
            "unit": "iter/sec",
            "range": "stddev: 0.000010095551955907682",
            "extra": "mean: 191.45062132262376 usec\nrounds: 2448"
          },
          {
            "name": "llmstxt/test_llmstxt_benchmark.py::TestParseSmall::test_zerodep",
            "value": 141904.97934729457,
            "unit": "iter/sec",
            "range": "stddev: 0.00000124641103084372",
            "extra": "mean: 7.046969067608444 usec\nrounds: 19817"
          },
          {
            "name": "llmstxt/test_llmstxt_benchmark.py::TestParseMedium::test_zerodep",
            "value": 34458.49195660214,
            "unit": "iter/sec",
            "range": "stddev: 0.0000027272420029763554",
            "extra": "mean: 29.020422636586193 usec\nrounds: 17644"
          },
          {
            "name": "llmstxt/test_llmstxt_benchmark.py::TestParseLarge::test_zerodep",
            "value": 1400.4983497310573,
            "unit": "iter/sec",
            "range": "stddev: 0.000014547355226676487",
            "extra": "mean: 714.0315446940966 usec\nrounds: 839"
          },
          {
            "name": "llmstxt/test_llmstxt_benchmark.py::TestCandidateUrls::test_zerodep",
            "value": 121701.15206239029,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017873632980119329",
            "extra": "mean: 8.216849085268711 usec\nrounds: 19289"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateDefault::test_zerodep",
            "value": 260033.53297737034,
            "unit": "iter/sec",
            "range": "stddev: 0.000015841040550572075",
            "extra": "mean: 3.845657860161542 usec\nrounds: 16163"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateDefault::test_ua_generator",
            "value": 111219.4147308747,
            "unit": "iter/sec",
            "range": "stddev: 0.0000031330220332442454",
            "extra": "mean: 8.991235949404777 usec\nrounds: 8879"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateChromeDesktop::test_zerodep",
            "value": 321261.9224461211,
            "unit": "iter/sec",
            "range": "stddev: 0.000004785828938800708",
            "extra": "mean: 3.1127249453838095 usec\nrounds: 51248"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateChromeDesktop::test_ua_generator",
            "value": 137548.57518084708,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016211462897708156",
            "extra": "mean: 7.270158914297826 usec\nrounds: 23434"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateEdgeMobile::test_zerodep",
            "value": 318166.1024809498,
            "unit": "iter/sec",
            "range": "stddev: 0.000004837638358427249",
            "extra": "mean: 3.1430123831619525 usec\nrounds: 46030"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateEdgeMobile::test_ua_generator",
            "value": 120523.33990979756,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018396072540887235",
            "extra": "mean: 8.297148093874789 usec\nrounds: 21824"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestHeadersGet::test_zerodep",
            "value": 213822.89272587263,
            "unit": "iter/sec",
            "range": "stddev: 0.000005377448232918552",
            "extra": "mean: 4.676767708320315 usec\nrounds: 24805"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestHeadersGet::test_ua_generator",
            "value": 111114.18204389361,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014512882363929937",
            "extra": "mean: 8.999751261319355 usec\nrounds: 13874"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetJSON::test_zerodep",
            "value": 3582.929261800449,
            "unit": "iter/sec",
            "range": "stddev: 0.00004068080135585868",
            "extra": "mean: 279.10124005559976 usec\nrounds: 729"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetJSON::test_flask",
            "value": 1723.108565134505,
            "unit": "iter/sec",
            "range": "stddev: 0.00006035984634043948",
            "extra": "mean: 580.3464855517914 usec\nrounds: 519"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetJSON::test_microdot",
            "value": 1922.247173276572,
            "unit": "iter/sec",
            "range": "stddev: 0.00009744806360021549",
            "extra": "mean: 520.2244611942631 usec\nrounds: 1121"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetJSON::test_bottle",
            "value": 2365.0350184142276,
            "unit": "iter/sec",
            "range": "stddev: 0.00005757586065734707",
            "extra": "mean: 422.8267202024378 usec\nrounds: 990"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestPostJSON::test_zerodep",
            "value": 3163.515848004477,
            "unit": "iter/sec",
            "range": "stddev: 0.00004107556951708355",
            "extra": "mean: 316.10399569541994 usec\nrounds: 1394"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestPostJSON::test_flask",
            "value": 1391.289373702046,
            "unit": "iter/sec",
            "range": "stddev: 0.00006478357340653641",
            "extra": "mean: 718.7577357391336 usec\nrounds: 859"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestPostJSON::test_microdot",
            "value": 1704.5578960311377,
            "unit": "iter/sec",
            "range": "stddev: 0.00010576216734699985",
            "extra": "mean: 586.6623846150267 usec\nrounds: 1014"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestPostJSON::test_bottle",
            "value": 1666.0102480355433,
            "unit": "iter/sec",
            "range": "stddev: 0.00011328694376222808",
            "extra": "mean: 600.2364038151256 usec\nrounds: 1258"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetText::test_zerodep",
            "value": 3667.448309774895,
            "unit": "iter/sec",
            "range": "stddev: 0.00004233097631962967",
            "extra": "mean: 272.6691463747935 usec\nrounds: 1421"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetText::test_flask",
            "value": 1779.5371402769033,
            "unit": "iter/sec",
            "range": "stddev: 0.00005770258658074442",
            "extra": "mean: 561.9438770715377 usec\nrounds: 1025"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetText::test_microdot",
            "value": 2233.021095558165,
            "unit": "iter/sec",
            "range": "stddev: 0.00007231101018784645",
            "extra": "mean: 447.82380336180404 usec\nrounds: 1190"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetText::test_bottle",
            "value": 2440.2350470372503,
            "unit": "iter/sec",
            "range": "stddev: 0.000055334257072025636",
            "extra": "mean: 409.7965895597331 usec\nrounds: 1245"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestSyncVsAsyncHandler::test_async_handler",
            "value": 3896.4376276138323,
            "unit": "iter/sec",
            "range": "stddev: 0.000032898923268175565",
            "extra": "mean: 256.64468305948407 usec\nrounds: 1464"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestSyncVsAsyncHandler::test_sync_handler",
            "value": 2720.649690945314,
            "unit": "iter/sec",
            "range": "stddev: 0.000046590741450555486",
            "extra": "mean: 367.5592647330282 usec\nrounds: 1103"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentGet::test_zerodep",
            "value": 203.42625402451728,
            "unit": "iter/sec",
            "range": "stddev: 0.002106749471629793",
            "extra": "mean: 4.915786336406107 msec\nrounds: 217"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentGet::test_flask",
            "value": 165.06774794677358,
            "unit": "iter/sec",
            "range": "stddev: 0.0008616038297601197",
            "extra": "mean: 6.058118635764341 msec\nrounds: 151"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentGet::test_microdot",
            "value": 190.27799848008027,
            "unit": "iter/sec",
            "range": "stddev: 0.0004910571759818269",
            "extra": "mean: 5.255468356761633 msec\nrounds: 185"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentGet::test_bottle",
            "value": 0.976585449758059,
            "unit": "iter/sec",
            "range": "stddev: 0.00016307437675124444",
            "extra": "mean: 1.0239759360000107 sec\nrounds: 5"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentPost::test_zerodep",
            "value": 157.7876540684677,
            "unit": "iter/sec",
            "range": "stddev: 0.002202250660033846",
            "extra": "mean: 6.337631457313364 msec\nrounds: 164"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentPost::test_flask",
            "value": 141.43010784945207,
            "unit": "iter/sec",
            "range": "stddev: 0.0005352010588695789",
            "extra": "mean: 7.070630258335579 msec\nrounds: 120"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentPost::test_microdot",
            "value": 169.4110666840067,
            "unit": "iter/sec",
            "range": "stddev: 0.0007254306129035519",
            "extra": "mean: 5.902802098904471 msec\nrounds: 182"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentPost::test_bottle",
            "value": 0.9766489885627203,
            "unit": "iter/sec",
            "range": "stddev: 0.0005137764062778591",
            "extra": "mean: 1.023909318200026 sec\nrounds: 5"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestLargePayload::test_zerodep",
            "value": 1699.2710461451052,
            "unit": "iter/sec",
            "range": "stddev: 0.000045663270346034424",
            "extra": "mean: 588.4876354884984 usec\nrounds: 727"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestLargePayload::test_flask",
            "value": 1107.9553327353442,
            "unit": "iter/sec",
            "range": "stddev: 0.0000659840908524428",
            "extra": "mean: 902.5634612283316 usec\nrounds: 748"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestLargePayload::test_microdot",
            "value": 1443.5711230858733,
            "unit": "iter/sec",
            "range": "stddev: 0.00008517197066882622",
            "extra": "mean: 692.7265196759643 usec\nrounds: 991"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestLargePayload::test_bottle",
            "value": 1530.361944175498,
            "unit": "iter/sec",
            "range": "stddev: 0.000056428395226287017",
            "extra": "mean: 653.4401902804522 usec\nrounds: 967"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestJsonRpcRoundtrip::test_zerodep",
            "value": 14820.874639988808,
            "unit": "iter/sec",
            "range": "stddev: 0.000008749432046409647",
            "extra": "mean: 67.47240121051014 usec\nrounds: 8417"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestJsonRpcRoundtrip::test_websockets",
            "value": 9084.41214410941,
            "unit": "iter/sec",
            "range": "stddev: 0.000013473780529015383",
            "extra": "mean: 110.07866927838894 usec\nrounds: 4339"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestLargePayload::test_zerodep",
            "value": 275.9183469681,
            "unit": "iter/sec",
            "range": "stddev: 0.0001071401575281338",
            "extra": "mean: 3.6242606227110143 msec\nrounds: 273"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestLargePayload::test_websockets",
            "value": 534.8798618926575,
            "unit": "iter/sec",
            "range": "stddev: 0.00004113484280894073",
            "extra": "mean: 1.8695787058827151 msec\nrounds: 476"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestBurstMessages::test_zerodep",
            "value": 278.69592851037936,
            "unit": "iter/sec",
            "range": "stddev: 0.00032506918826367336",
            "extra": "mean: 3.588139967975016 msec\nrounds: 281"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestBurstMessages::test_websockets",
            "value": 195.11365647674023,
            "unit": "iter/sec",
            "range": "stddev: 0.0012066765153084353",
            "extra": "mean: 5.125217875865144 msec\nrounds: 145"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestConnectionSetup::test_zerodep",
            "value": 3317.018054163121,
            "unit": "iter/sec",
            "range": "stddev: 0.000043017475366471553",
            "extra": "mean: 301.4755975611651 usec\nrounds: 1722"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestConnectionSetup::test_websockets",
            "value": 899.4568558838281,
            "unit": "iter/sec",
            "range": "stddev: 0.0004974218496281511",
            "extra": "mean: 1.1117820643185556 msec\nrounds: 653"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestConcurrentMessages::test_zerodep",
            "value": 93.94123119523795,
            "unit": "iter/sec",
            "range": "stddev: 0.0014152988681137653",
            "extra": "mean: 10.644953097556293 msec\nrounds: 82"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestConcurrentMessages::test_websockets",
            "value": 64.65944323858267,
            "unit": "iter/sec",
            "range": "stddev: 0.0016393294059297982",
            "extra": "mean: 15.46564507693277 msec\nrounds: 65"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestFullRenderPipeline::test_get_rendered_text",
            "value": 1532.8293838379425,
            "unit": "iter/sec",
            "range": "stddev: 0.000052960797022941665",
            "extra": "mean: 652.3883287624427 usec\nrounds: 949"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestFullRenderPipeline::test_get_rendered_text_fresh_client",
            "value": 1023.8332749928293,
            "unit": "iter/sec",
            "range": "stddev: 0.00008492082707187798",
            "extra": "mean: 976.7215272496431 usec\nrounds: 734"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestRenderHtml::test_get_rendered_html",
            "value": 1470.5047492816782,
            "unit": "iter/sec",
            "range": "stddev: 0.00005758257927039424",
            "extra": "mean: 680.0386061238405 usec\nrounds: 1437"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestMultiTarget::test_multi_target_pipeline",
            "value": 269.5383691820546,
            "unit": "iter/sec",
            "range": "stddev: 0.00046739347264082896",
            "extra": "mean: 3.7100469333350046 msec\nrounds: 360"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestJsEvalThroughput::test_evaluate_burst",
            "value": 1050.3333124905378,
            "unit": "iter/sec",
            "range": "stddev: 0.00006130737572429396",
            "extra": "mean: 952.078724065994 usec\nrounds: 964"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestCommandThroughput::test_send_command_burst",
            "value": 280.0116808701831,
            "unit": "iter/sec",
            "range": "stddev: 0.00024376676370767102",
            "extra": "mean: 3.5712795869527043 msec\nrounds: 276"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseSmall::test_zerodep",
            "value": 78173.23909715179,
            "unit": "iter/sec",
            "range": "stddev: 0.0000020196930542958723",
            "extra": "mean: 12.792101383405956 usec\nrounds: 4478"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseSmall::test_python_multipart",
            "value": 43462.619561219064,
            "unit": "iter/sec",
            "range": "stddev: 0.000002979920507944261",
            "extra": "mean: 23.008277229849313 usec\nrounds: 6078"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseMedium::test_zerodep",
            "value": 29808.591550308,
            "unit": "iter/sec",
            "range": "stddev: 0.0000035158607752974045",
            "extra": "mean: 33.54737503488881 usec\nrounds: 10623"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseMedium::test_python_multipart",
            "value": 19622.976556881295,
            "unit": "iter/sec",
            "range": "stddev: 0.000004308631525096446",
            "extra": "mean: 50.96066833190629 usec\nrounds: 9214"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseLarge::test_zerodep",
            "value": 4781.955814058447,
            "unit": "iter/sec",
            "range": "stddev: 0.000013295853150667563",
            "extra": "mean: 209.11945632372957 usec\nrounds: 2095"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseLarge::test_python_multipart",
            "value": 5071.041486279488,
            "unit": "iter/sec",
            "range": "stddev: 0.000008426959923151037",
            "extra": "mean: 197.1981500655555 usec\nrounds: 3092"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestEncodeSmall::test_zerodep",
            "value": 503355.47523106926,
            "unit": "iter/sec",
            "range": "stddev: 6.876609752852418e-7",
            "extra": "mean: 1.9866675723373073 usec\nrounds: 48955"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestEncodeMedium::test_zerodep",
            "value": 225527.55697124498,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011863971126363048",
            "extra": "mean: 4.434047942653416 usec\nrounds: 33102"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestEncodeLarge::test_zerodep",
            "value": 39788.65314834953,
            "unit": "iter/sec",
            "range": "stddev: 0.00000386137413445539",
            "extra": "mean: 25.13279341905749 usec\nrounds: 2522"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestRoundTrip::test_small",
            "value": 63350.59386912524,
            "unit": "iter/sec",
            "range": "stddev: 0.0000028050540412076604",
            "extra": "mean: 15.78517167598903 usec\nrounds: 13042"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestRoundTrip::test_medium",
            "value": 24363.894736180344,
            "unit": "iter/sec",
            "range": "stddev: 0.000003996005876835123",
            "extra": "mean: 41.04434085060308 usec\nrounds: 10820"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseFormWithFile::test_zerodep",
            "value": 30605.20801384389,
            "unit": "iter/sec",
            "range": "stddev: 0.0000035591202951936423",
            "extra": "mean: 32.67417753042758 usec\nrounds: 14544"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseFormWithFile::test_python_multipart",
            "value": 19911.26421844261,
            "unit": "iter/sec",
            "range": "stddev: 0.000004293785048105605",
            "extra": "mean: 50.22282809515229 usec\nrounds: 8877"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseMixedCharsets::test_zerodep",
            "value": 43699.65088202761,
            "unit": "iter/sec",
            "range": "stddev: 0.0000032566925399991366",
            "extra": "mean: 22.883478009918633 usec\nrounds: 11596"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseMixedCharsets::test_python_multipart",
            "value": 26126.385098409482,
            "unit": "iter/sec",
            "range": "stddev: 0.000003817916925601629",
            "extra": "mean: 38.2754826675535 usec\nrounds: 10357"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseLargeBinary::test_zerodep",
            "value": 24046.5111422612,
            "unit": "iter/sec",
            "range": "stddev: 0.0000038091646550210866",
            "extra": "mean: 41.58607434084367 usec\nrounds: 9591"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseLargeBinary::test_python_multipart",
            "value": 17317.82147794774,
            "unit": "iter/sec",
            "range": "stddev: 0.000004457931972266051",
            "extra": "mean: 57.7439836340492 usec\nrounds: 8188"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[100B]",
            "value": 147625.33343299522,
            "unit": "iter/sec",
            "range": "stddev: 0.000001615977780052312",
            "extra": "mean: 6.773905106564139 usec\nrounds: 20465"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[500B]",
            "value": 149942.74196873212,
            "unit": "iter/sec",
            "range": "stddev: 0.000001435186012517018",
            "extra": "mean: 6.669212439829414 usec\nrounds: 28361"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[1KB]",
            "value": 83981.64516481892,
            "unit": "iter/sec",
            "range": "stddev: 0.000002027098260279453",
            "extra": "mean: 11.907363782138837 usec\nrounds: 25004"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[5KB]",
            "value": 34503.92578473477,
            "unit": "iter/sec",
            "range": "stddev: 0.0000032905172590848927",
            "extra": "mean: 28.982209335797382 usec\nrounds: 15917"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[10KB]",
            "value": 33509.19953209751,
            "unit": "iter/sec",
            "range": "stddev: 0.0000030462867718416318",
            "extra": "mean: 29.842551119197235 usec\nrounds: 14779"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[50KB]",
            "value": 13997.817231404717,
            "unit": "iter/sec",
            "range": "stddev: 0.000005129952246364738",
            "extra": "mean: 71.43970973963398 usec\nrounds: 7259"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[100KB]",
            "value": 10445.876287222636,
            "unit": "iter/sec",
            "range": "stddev: 0.000005717145055803654",
            "extra": "mean: 95.73155688462411 usec\nrounds: 5933"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[500KB]",
            "value": 3004.9432158557465,
            "unit": "iter/sec",
            "range": "stddev: 0.000014600229272651417",
            "extra": "mean: 332.78499065255056 usec\nrounds: 321"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[100B]",
            "value": 61066.10473388296,
            "unit": "iter/sec",
            "range": "stddev: 0.0000025994709782393654",
            "extra": "mean: 16.37569653996848 usec\nrounds: 10288"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[500B]",
            "value": 60295.8049608648,
            "unit": "iter/sec",
            "range": "stddev: 0.0000025902449029218275",
            "extra": "mean: 16.584901729880766 usec\nrounds: 20515"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[1KB]",
            "value": 37354.45673117721,
            "unit": "iter/sec",
            "range": "stddev: 0.000002936563085778939",
            "extra": "mean: 26.770567356836118 usec\nrounds: 16034"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[5KB]",
            "value": 20386.620062443293,
            "unit": "iter/sec",
            "range": "stddev: 0.000004188442831160405",
            "extra": "mean: 49.051779889802496 usec\nrounds: 11994"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[10KB]",
            "value": 20105.718215640223,
            "unit": "iter/sec",
            "range": "stddev: 0.0000046262648854882015",
            "extra": "mean: 49.737094157725764 usec\nrounds: 13095"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[50KB]",
            "value": 10743.451510027186,
            "unit": "iter/sec",
            "range": "stddev: 0.000005709006208794921",
            "extra": "mean: 93.07995657323625 usec\nrounds: 6724"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[100KB]",
            "value": 9242.201783334995,
            "unit": "iter/sec",
            "range": "stddev: 0.00000614561469159855",
            "extra": "mean: 108.19932559827274 usec\nrounds: 5430"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[500KB]",
            "value": 3481.622777446573,
            "unit": "iter/sec",
            "range": "stddev: 0.00001115620071852152",
            "extra": "mean: 287.2223856294396 usec\nrounds: 1823"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[100B]",
            "value": 675752.3717187848,
            "unit": "iter/sec",
            "range": "stddev: 4.938107642943332e-7",
            "extra": "mean: 1.4798320240541476 usec\nrounds: 91001"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[500B]",
            "value": 655785.0082137728,
            "unit": "iter/sec",
            "range": "stddev: 6.626891861800986e-7",
            "extra": "mean: 1.5248899982081017 usec\nrounds: 102271"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[1KB]",
            "value": 483640.3108368933,
            "unit": "iter/sec",
            "range": "stddev: 7.657832616546955e-7",
            "extra": "mean: 2.0676522977780647 usec\nrounds: 97201"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[5KB]",
            "value": 291082.2428049005,
            "unit": "iter/sec",
            "range": "stddev: 9.290310567043595e-7",
            "extra": "mean: 3.435455183950385 usec\nrounds: 66204"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[10KB]",
            "value": 278246.7101784489,
            "unit": "iter/sec",
            "range": "stddev: 9.94155415368652e-7",
            "extra": "mean: 3.5939328783390345 usec\nrounds: 51399"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[50KB]",
            "value": 131562.451653186,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017796725208665297",
            "extra": "mean: 7.600952911976107 usec\nrounds: 17860"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[100KB]",
            "value": 107958.77931798382,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016552736570249033",
            "extra": "mean: 9.262794617699235 usec\nrounds: 10069"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[500KB]",
            "value": 34054.65926482743,
            "unit": "iter/sec",
            "range": "stddev: 0.0000036320441954064878",
            "extra": "mean: 29.364557496331408 usec\nrounds: 2574"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[100B]",
            "value": 123917.66296115259,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016018651195394919",
            "extra": "mean: 8.069874593370065 usec\nrounds: 20573"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[500B]",
            "value": 118931.65644761975,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018627380379456454",
            "extra": "mean: 8.40819029911034 usec\nrounds: 24225"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[1KB]",
            "value": 69231.68374251058,
            "unit": "iter/sec",
            "range": "stddev: 0.0000025529735811526118",
            "extra": "mean: 14.444253641428723 usec\nrounds: 15928"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[5KB]",
            "value": 29684.263864013705,
            "unit": "iter/sec",
            "range": "stddev: 0.000003883760959729213",
            "extra": "mean: 33.687882730765715 usec\nrounds: 14309"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[10KB]",
            "value": 28719.811511575135,
            "unit": "iter/sec",
            "range": "stddev: 0.000003698687981710506",
            "extra": "mean: 34.81917002125739 usec\nrounds: 15104"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[50KB]",
            "value": 12368.820928611223,
            "unit": "iter/sec",
            "range": "stddev: 0.000005569687013021326",
            "extra": "mean: 80.84844996719346 usec\nrounds: 7365"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[100KB]",
            "value": 9362.287012731935,
            "unit": "iter/sec",
            "range": "stddev: 0.000006640298387642893",
            "extra": "mean: 106.81150862391665 usec\nrounds: 5914"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[500KB]",
            "value": 2653.6485951206714,
            "unit": "iter/sec",
            "range": "stddev: 0.000013839454050052792",
            "extra": "mean: 376.839647057536 usec\nrounds: 1275"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectSmall::test_zerodep",
            "value": 538.4962921699265,
            "unit": "iter/sec",
            "range": "stddev: 0.0002491877974770908",
            "extra": "mean: 1.857023000047775 msec\nrounds: 5"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectSmall::test_boto3",
            "value": 440.08351235410765,
            "unit": "iter/sec",
            "range": "stddev: 0.0000881920077363087",
            "extra": "mean: 2.2722959891198165 msec\nrounds: 184"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectSmall::test_minio",
            "value": 644.6581187669901,
            "unit": "iter/sec",
            "range": "stddev: 0.0000632628749835567",
            "extra": "mean: 1.5512098132148822 msec\nrounds: 439"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectMedium::test_zerodep",
            "value": 441.08172315206457,
            "unit": "iter/sec",
            "range": "stddev: 0.00009713134090357234",
            "extra": "mean: 2.2671535625048924 msec\nrounds: 352"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectMedium::test_boto3",
            "value": 326.3592735330869,
            "unit": "iter/sec",
            "range": "stddev: 0.0005506909898271736",
            "extra": "mean: 3.064107813374631 msec\nrounds: 284"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectMedium::test_minio",
            "value": 424.1672093229239,
            "unit": "iter/sec",
            "range": "stddev: 0.00022216656830389167",
            "extra": "mean: 2.357560834549771 msec\nrounds: 411"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectLarge::test_zerodep",
            "value": 121.36264868253001,
            "unit": "iter/sec",
            "range": "stddev: 0.0001972043744483228",
            "extra": "mean: 8.239767431377333 msec\nrounds: 102"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectLarge::test_boto3",
            "value": 105.98961630327233,
            "unit": "iter/sec",
            "range": "stddev: 0.0004360303153876618",
            "extra": "mean: 9.434886500000719 msec\nrounds: 104"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectLarge::test_minio",
            "value": 121.05574062332525,
            "unit": "iter/sec",
            "range": "stddev: 0.00016990118953231213",
            "extra": "mean: 8.260657403365785 msec\nrounds: 119"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectSmall::test_zerodep",
            "value": 894.2574673265781,
            "unit": "iter/sec",
            "range": "stddev: 0.00006093080512503264",
            "extra": "mean: 1.1182461836069917 msec\nrounds: 561"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectSmall::test_boto3",
            "value": 598.6365849866281,
            "unit": "iter/sec",
            "range": "stddev: 0.00007593481297650935",
            "extra": "mean: 1.6704625562140296 msec\nrounds: 338"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectSmall::test_minio",
            "value": 1002.5594784395051,
            "unit": "iter/sec",
            "range": "stddev: 0.00009251051806168564",
            "extra": "mean: 997.4470557662186 usec\nrounds: 789"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectMedium::test_zerodep",
            "value": 812.6828565077519,
            "unit": "iter/sec",
            "range": "stddev: 0.00010373198876901713",
            "extra": "mean: 1.2304923033533457 msec\nrounds: 656"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectMedium::test_boto3",
            "value": 555.4080154561797,
            "unit": "iter/sec",
            "range": "stddev: 0.00006127674827230084",
            "extra": "mean: 1.8004781569071497 msec\nrounds: 427"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectMedium::test_minio",
            "value": 855.6653599008578,
            "unit": "iter/sec",
            "range": "stddev: 0.00013411229323326341",
            "extra": "mean: 1.16868117708524 msec\nrounds: 768"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectLarge::test_zerodep",
            "value": 488.2484904384443,
            "unit": "iter/sec",
            "range": "stddev: 0.0002598910784745509",
            "extra": "mean: 2.048137412779312 msec\nrounds: 407"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectLarge::test_boto3",
            "value": 392.1129681366098,
            "unit": "iter/sec",
            "range": "stddev: 0.00022619707321500478",
            "extra": "mean: 2.5502854566432145 msec\nrounds: 346"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectLarge::test_minio",
            "value": 532.5283006651435,
            "unit": "iter/sec",
            "range": "stddev: 0.0001925986555947954",
            "extra": "mean: 1.877834471428036 msec\nrounds: 490"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestBucketExists::test_zerodep",
            "value": 1213.0442631199192,
            "unit": "iter/sec",
            "range": "stddev: 0.000045459660736478775",
            "extra": "mean: 824.3722264742634 usec\nrounds: 914"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestBucketExists::test_boto3",
            "value": 835.192212930138,
            "unit": "iter/sec",
            "range": "stddev: 0.00007477069762109021",
            "extra": "mean: 1.1973291710798648 msec\nrounds: 415"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestBucketExists::test_minio",
            "value": 1360.3766905940927,
            "unit": "iter/sec",
            "range": "stddev: 0.000060242056736386636",
            "extra": "mean: 735.0905134689481 usec\nrounds: 1225"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestMakeBucket::test_zerodep",
            "value": 547.8054156496019,
            "unit": "iter/sec",
            "range": "stddev: 0.00023984133569783498",
            "extra": "mean: 1.8254657063113808 msec\nrounds: 412"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestMakeBucket::test_boto3",
            "value": 413.44798811563885,
            "unit": "iter/sec",
            "range": "stddev: 0.00008394564349214727",
            "extra": "mean: 2.4186839185206197 msec\nrounds: 270"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestMakeBucket::test_minio",
            "value": 577.5999993315022,
            "unit": "iter/sec",
            "range": "stddev: 0.00015178601000795294",
            "extra": "mean: 1.7313019410619312 msec\nrounds: 509"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestStatObject::test_zerodep",
            "value": 1152.2737891394042,
            "unit": "iter/sec",
            "range": "stddev: 0.00004040747960902869",
            "extra": "mean: 867.8492988605316 usec\nrounds: 880"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestStatObject::test_boto3",
            "value": 712.112581541618,
            "unit": "iter/sec",
            "range": "stddev: 0.00007365994043759731",
            "extra": "mean: 1.4042723382799225 msec\nrounds: 337"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestStatObject::test_minio",
            "value": 1182.1915931546803,
            "unit": "iter/sec",
            "range": "stddev: 0.0000590174701111516",
            "extra": "mean: 845.8865769223569 usec\nrounds: 52"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsSmall::test_zerodep",
            "value": 783.5387212718756,
            "unit": "iter/sec",
            "range": "stddev: 0.00006233095514767968",
            "extra": "mean: 1.2762611123758563 msec\nrounds: 614"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsSmall::test_boto3",
            "value": 453.749700699089,
            "unit": "iter/sec",
            "range": "stddev: 0.00007889374751810792",
            "extra": "mean: 2.2038582030121603 msec\nrounds: 266"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsSmall::test_minio",
            "value": 634.1637389647491,
            "unit": "iter/sec",
            "range": "stddev: 0.00007586941436424417",
            "extra": "mean: 1.5768798159801225 msec\nrounds: 413"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsMedium::test_zerodep",
            "value": 57.61941501883771,
            "unit": "iter/sec",
            "range": "stddev: 0.2834747673899661",
            "extra": "mean: 17.35526123743302 msec\nrounds: 358"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsMedium::test_boto3",
            "value": 138.54294828071525,
            "unit": "iter/sec",
            "range": "stddev: 0.00025444518060038866",
            "extra": "mean: 7.21797834108311 msec\nrounds: 129"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsMedium::test_minio",
            "value": 191.83471847617335,
            "unit": "iter/sec",
            "range": "stddev: 0.00032644701343407574",
            "extra": "mean: 5.212820744563002 msec\nrounds: 184"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsLarge::test_zerodep",
            "value": 81.21254652041351,
            "unit": "iter/sec",
            "range": "stddev: 0.0008158189609684495",
            "extra": "mean: 12.313368350648146 msec\nrounds: 77"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsLarge::test_boto3",
            "value": 11.807957217269394,
            "unit": "iter/sec",
            "range": "stddev: 0.0007954203049530674",
            "extra": "mean: 84.6886537272915 msec\nrounds: 11"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsLarge::test_minio",
            "value": 16.53940211293045,
            "unit": "iter/sec",
            "range": "stddev: 0.0015691022868468834",
            "extra": "mean: 60.461677705882934 msec\nrounds: 17"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestCopyObject::test_zerodep",
            "value": 434.71543598907573,
            "unit": "iter/sec",
            "range": "stddev: 0.00008611988451554413",
            "extra": "mean: 2.3003553985258756 msec\nrounds: 271"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestCopyObject::test_boto3",
            "value": 353.00879911262103,
            "unit": "iter/sec",
            "range": "stddev: 0.00009273273425354656",
            "extra": "mean: 2.832790577780947 msec\nrounds: 225"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestCopyObject::test_minio",
            "value": 323.8500482141344,
            "unit": "iter/sec",
            "range": "stddev: 0.00021034129217851235",
            "extra": "mean: 3.0878488532408226 msec\nrounds: 293"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestRemoveObject::test_zerodep",
            "value": 413.4170675782023,
            "unit": "iter/sec",
            "range": "stddev: 0.00006700316584672051",
            "extra": "mean: 2.4188648181798618 msec\nrounds: 341"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestRemoveObject::test_boto3",
            "value": 283.69388540843886,
            "unit": "iter/sec",
            "range": "stddev: 0.00010185718526319367",
            "extra": "mean: 3.5249261666682847 msec\nrounds: 198"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestRemoveObject::test_minio",
            "value": 410.84336488029464,
            "unit": "iter/sec",
            "range": "stddev: 0.00016056945954211774",
            "extra": "mean: 2.434017646339171 msec\nrounds: 410"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_token_bucket_acquire",
            "value": 1465138.068267055,
            "unit": "iter/sec",
            "range": "stddev: 3.526240084953946e-7",
            "extra": "mean: 682.5295319660802 nsec\nrounds: 71414"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_fixed_window_acquire",
            "value": 1466870.6225743105,
            "unit": "iter/sec",
            "range": "stddev: 3.5673968316486937e-7",
            "extra": "mean: 681.7233807880291 nsec\nrounds: 140489"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_sliding_window_acquire",
            "value": 1100882.3514790938,
            "unit": "iter/sec",
            "range": "stddev: 4.0279530189999133e-7",
            "extra": "mean: 908.3622774553946 nsec\nrounds: 45893"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_gcra_acquire",
            "value": 1420949.092574394,
            "unit": "iter/sec",
            "range": "stddev: 3.268514871051528e-7",
            "extra": "mean: 703.7549798411549 nsec\nrounds: 164366"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_token_bucket_peek",
            "value": 1187691.903124696,
            "unit": "iter/sec",
            "range": "stddev: 5.78218987089176e-7",
            "extra": "mean: 841.9691987198887 nsec\nrounds: 76069"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_fixed_window_peek",
            "value": 1435251.449686921,
            "unit": "iter/sec",
            "range": "stddev: 4.251961543028364e-7",
            "extra": "mean: 696.7420239973528 nsec\nrounds: 83690"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_composite_two_buckets_acquire",
            "value": 223028.76348474366,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010788745365503928",
            "extra": "mean: 4.483726602682821 usec\nrounds: 37290"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_composite_mixed_acquire",
            "value": 226676.9767049154,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016371653784524765",
            "extra": "mean: 4.411564043849872 usec\nrounds: 49911"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestLimitsBenchmarks::test_fixed_window_hit",
            "value": 447455.70912077924,
            "unit": "iter/sec",
            "range": "stddev: 0.0000029031674778050846",
            "extra": "mean: 2.2348580644214677 usec\nrounds: 21700"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestLimitsBenchmarks::test_moving_window_hit",
            "value": 390841.694324143,
            "unit": "iter/sec",
            "range": "stddev: 0.000036716455686536396",
            "extra": "mean: 2.558580659438688 usec\nrounds: 39512"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestLimitsBenchmarks::test_sliding_window_hit",
            "value": 302043.6294222975,
            "unit": "iter/sec",
            "range": "stddev: 0.0000024185369597271847",
            "extra": "mean: 3.310779975438137 usec\nrounds: 25329"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestLimitsBenchmarks::test_fixed_window_test",
            "value": 795681.7050985652,
            "unit": "iter/sec",
            "range": "stddev: 6.098311564112506e-7",
            "extra": "mean: 1.2567839546796227 usec\nrounds: 75586"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestProfilerOverhead::test_zerodep",
            "value": 6482.693619697004,
            "unit": "iter/sec",
            "range": "stddev: 0.00001036046236526231",
            "extra": "mean: 154.25686584379093 usec\nrounds: 3153"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestProfilerOverhead::test_raw_cprofile",
            "value": 7209.164241423917,
            "unit": "iter/sec",
            "range": "stddev: 0.000009060230704720635",
            "extra": "mean: 138.71233426116052 usec\nrounds: 5391"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestProfilerOverhead::test_pyinstrument",
            "value": 4676.94793597545,
            "unit": "iter/sec",
            "range": "stddev: 0.000017526936052063837",
            "extra": "mean: 213.8146529936589 usec\nrounds: 1804"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestOutputGeneration::test_zerodep_text",
            "value": 56969.491317158405,
            "unit": "iter/sec",
            "range": "stddev: 0.000002474453598468063",
            "extra": "mean: 17.553254854126003 usec\nrounds: 9425"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestOutputGeneration::test_zerodep_html",
            "value": 62621.64524094145,
            "unit": "iter/sec",
            "range": "stddev: 0.000002010750950388035",
            "extra": "mean: 15.968919311404633 usec\nrounds: 11439"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestOutputGeneration::test_pyinstrument_text",
            "value": 7398.068477926632,
            "unit": "iter/sec",
            "range": "stddev: 0.0000436008406698037",
            "extra": "mean: 135.17041684375678 usec\nrounds: 938"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestOutputGeneration::test_pyinstrument_html",
            "value": 14139.067020381355,
            "unit": "iter/sec",
            "range": "stddev: 0.000006978073849297531",
            "extra": "mean: 70.72602446529943 usec\nrounds: 2902"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingProfilerOverhead::test_zerodep_tracing",
            "value": 7034.544360906279,
            "unit": "iter/sec",
            "range": "stddev: 0.0000072085909272463304",
            "extra": "mean: 142.1556178616759 usec\nrounds: 3818"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingProfilerOverhead::test_yappi",
            "value": 5983.672901933199,
            "unit": "iter/sec",
            "range": "stddev: 0.000012503675399484035",
            "extra": "mean: 167.12143467550192 usec\nrounds: 3651"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingOutputGeneration::test_zerodep_tracing_text",
            "value": 147089.271548851,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015054523575193266",
            "extra": "mean: 6.798592375025 usec\nrounds: 12092"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingOutputGeneration::test_zerodep_tracing_html_table",
            "value": 106265.5385082593,
            "unit": "iter/sec",
            "range": "stddev: 0.000028633571031592523",
            "extra": "mean: 9.410388485654517 usec\nrounds: 22199"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingOutputGeneration::test_zerodep_tracing_html_flamegraph",
            "value": 103337.34810456177,
            "unit": "iter/sec",
            "range": "stddev: 0.00000882070523894937",
            "extra": "mean: 9.677043376303322 usec\nrounds: 13141"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestMultiThreadOverhead::test_zerodep_tracing_multithread",
            "value": 1214.9659711079537,
            "unit": "iter/sec",
            "range": "stddev: 0.0000484525631074743",
            "extra": "mean: 823.068319426328 usec\nrounds: 767"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestMultiThreadOverhead::test_yappi_multithread",
            "value": 1212.0793748049143,
            "unit": "iter/sec",
            "range": "stddev: 0.00044545964804692167",
            "extra": "mean: 825.028476506294 usec\nrounds: 894"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestFlatSearchPerformance::test_our_flat",
            "value": 704.1946487438702,
            "unit": "iter/sec",
            "range": "stddev: 0.00006724118737016222",
            "extra": "mean: 1.4200619129721905 msec\nrounds: 609"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestFlatSearchPerformance::test_faiss_flat",
            "value": 163021.4572336353,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015254483210804674",
            "extra": "mean: 6.134161827340577 usec\nrounds: 16085"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestIVFSearchPerformance::test_our_ivf",
            "value": 361.7095219971829,
            "unit": "iter/sec",
            "range": "stddev: 0.00007557788987098053",
            "extra": "mean: 2.764649364159643 msec\nrounds: 346"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestBuildPerformance::test_ivf_build_500",
            "value": 4.992704246162061,
            "unit": "iter/sec",
            "range": "stddev: 0.0026725280488231113",
            "extra": "mean: 200.29225659995973 msec\nrounds: 5"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestHNSWSearchPerformance::test_our_ivf",
            "value": 350.14044508400275,
            "unit": "iter/sec",
            "range": "stddev: 0.0001480141420465486",
            "extra": "mean: 2.8559968265308178 msec\nrounds: 294"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestHNSWSearchPerformance::test_hnswlib_hnsw",
            "value": 67586.8038420443,
            "unit": "iter/sec",
            "range": "stddev: 0.000002327075193473437",
            "extra": "mean: 14.79578768567129 usec\nrounds: 14017"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestHNSWBuildPerformance::test_our_ivf_build",
            "value": 0.1519204130278497,
            "unit": "iter/sec",
            "range": "stddev: 0.05797227652832132",
            "extra": "mean: 6.582393900000011 sec\nrounds: 5"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestHNSWBuildPerformance::test_hnswlib_build",
            "value": 15.848374653440965,
            "unit": "iter/sec",
            "range": "stddev: 0.0024723152998150223",
            "extra": "mean: 63.097953062516865 msec\nrounds: 16"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestSpawnTeardown::test_ptyx",
            "value": 124.53549110924017,
            "unit": "iter/sec",
            "range": "stddev: 0.0002696581032175088",
            "extra": "mean: 8.029839454544078 msec\nrounds: 99"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestSpawnTeardown::test_ptyprocess",
            "value": 5.7212967711615565,
            "unit": "iter/sec",
            "range": "stddev: 0.0011580735079848082",
            "extra": "mean: 174.78554949999156 msec\nrounds: 6"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestEchoRoundTrip::test_ptyx",
            "value": 121.75762320736158,
            "unit": "iter/sec",
            "range": "stddev: 0.0002662022220195653",
            "extra": "mean: 8.213038113407746 msec\nrounds: 97"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestEchoRoundTrip::test_ptyprocess",
            "value": 5.731993485333076,
            "unit": "iter/sec",
            "range": "stddev: 0.0007172494785794826",
            "extra": "mean: 174.45937483334242 msec\nrounds: 6"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestBulkOutput::test_ptyx",
            "value": 114.54576231085542,
            "unit": "iter/sec",
            "range": "stddev: 0.0007283699476231175",
            "extra": "mean: 8.730135273675076 msec\nrounds: 95"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestBulkOutput::test_ptyprocess",
            "value": 5.581461038740586,
            "unit": "iter/sec",
            "range": "stddev: 0.006974358646509929",
            "extra": "mean: 179.1645579999681 msec\nrounds: 6"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestRsaVerify::test_pyjwt",
            "value": 19710.096647214144,
            "unit": "iter/sec",
            "range": "stddev: 0.000004887099720686958",
            "extra": "mean: 50.73541839488349 usec\nrounds: 2414"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestRsaVerify::test_zerodep",
            "value": 20617.33176361867,
            "unit": "iter/sec",
            "range": "stddev: 0.00000470296991497848",
            "extra": "mean: 48.50288153021815 usec\nrounds: 1646"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestRsaPssVerify::test_pyjwt",
            "value": 18391.93637829183,
            "unit": "iter/sec",
            "range": "stddev: 0.000005743233382181814",
            "extra": "mean: 54.37165393744561 usec\nrounds: 3745"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestRsaPssVerify::test_zerodep",
            "value": 15197.515710147814,
            "unit": "iter/sec",
            "range": "stddev: 0.000006543693861786963",
            "extra": "mean: 65.8002280815062 usec\nrounds: 4209"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestEcdsaVerify::test_pyjwt",
            "value": 11376.604628807567,
            "unit": "iter/sec",
            "range": "stddev: 0.000007591357729509518",
            "extra": "mean: 87.89968823104073 usec\nrounds: 3076"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestEcdsaVerify::test_zerodep",
            "value": 10617.040672108615,
            "unit": "iter/sec",
            "range": "stddev: 0.000007621591451601876",
            "extra": "mean: 94.18820468749259 usec\nrounds: 2389"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestHmacVerify::test_pyjwt",
            "value": 31342.198997303138,
            "unit": "iter/sec",
            "range": "stddev: 0.000004444957788735216",
            "extra": "mean: 31.905865956822165 usec\nrounds: 4036"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestHmacVerify::test_zerodep",
            "value": 69939.82164454454,
            "unit": "iter/sec",
            "range": "stddev: 0.0000025704505225021835",
            "extra": "mean: 14.298006149948511 usec\nrounds: 976"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestHmacSign::test_pyjwt",
            "value": 62978.85668511069,
            "unit": "iter/sec",
            "range": "stddev: 0.0000032026971335192307",
            "extra": "mean: 15.878344775293733 usec\nrounds: 6642"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestHmacSign::test_zerodep",
            "value": 103440.27516800458,
            "unit": "iter/sec",
            "range": "stddev: 0.000001714886933471821",
            "extra": "mean: 9.66741434490415 usec\nrounds: 16689"
          }
        ]
      }
    ]
  }
};
