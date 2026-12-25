window.BENCHMARK_DATA = {
  "lastUpdate": 1798191603632,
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
          "id": "9c98f9231c2f7674459f1dd37c3c40f928bbf7c8",
          "message": "release: v2026.12.25",
          "timestamp": "2026-12-25T09:18:44Z",
          "url": "https://github.com/Oaklight/zerodep/commit/9c98f9231c2f7674459f1dd37c3c40f928bbf7c8"
        },
        "date": 1798191601999,
        "tool": "pytest",
        "benches": [
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptSmall::test_pure_python",
            "value": 13195.023125290121,
            "unit": "iter/sec",
            "range": "stddev: 0.0000059360767548597265",
            "extra": "mean: 75.78614986156099 usec\nrounds: 8321"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptSmall::test_openssl",
            "value": 161119.61323366716,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015207998934320896",
            "extra": "mean: 6.206569019935076 usec\nrounds: 1898"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptSmall::test_pycryptodome",
            "value": 110456.66843456397,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014254455234812646",
            "extra": "mean: 9.053323933922682 usec\nrounds: 17377"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptMedium::test_pure_python",
            "value": 263.4363109501633,
            "unit": "iter/sec",
            "range": "stddev: 0.00020455027810469025",
            "extra": "mean: 3.7959839188196773 msec\nrounds: 271"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptMedium::test_openssl",
            "value": 143837.5943095205,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013063841732581203",
            "extra": "mean: 6.952285352104299 usec\nrounds: 10664"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptMedium::test_pycryptodome",
            "value": 104601.84882965895,
            "unit": "iter/sec",
            "range": "stddev: 0.000001558364413478903",
            "extra": "mean: 9.560060469184162 usec\nrounds: 18588"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptLarge::test_pure_python",
            "value": 4.3189646768602,
            "unit": "iter/sec",
            "range": "stddev: 0.0005512469801100578",
            "extra": "mean: 231.5369712000006 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptLarge::test_openssl",
            "value": 52229.54976598391,
            "unit": "iter/sec",
            "range": "stddev: 0.000002141948664521048",
            "extra": "mean: 19.146249670551068 usec\nrounds: 7598"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptLarge::test_pycryptodome",
            "value": 47488.28264151473,
            "unit": "iter/sec",
            "range": "stddev: 0.00000253981347332189",
            "extra": "mean: 21.057826149429754 usec\nrounds: 14570"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptSmall::test_pure_python",
            "value": 10156.458658729955,
            "unit": "iter/sec",
            "range": "stddev: 0.000005344647896084878",
            "extra": "mean: 98.45951562461714 usec\nrounds: 6080"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptSmall::test_openssl",
            "value": 155339.34447685958,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015020986095238695",
            "extra": "mean: 6.437519118982551 usec\nrounds: 10487"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptSmall::test_pycryptodome",
            "value": 104577.48306721382,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014825620287295727",
            "extra": "mean: 9.562287890953371 usec\nrounds: 7416"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptMedium::test_pure_python",
            "value": 193.5389381536584,
            "unit": "iter/sec",
            "range": "stddev: 0.00005367488566060956",
            "extra": "mean: 5.166918913268293 msec\nrounds: 196"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptMedium::test_openssl",
            "value": 141546.0669372538,
            "unit": "iter/sec",
            "range": "stddev: 0.000001409040875210305",
            "extra": "mean: 7.064837770754108 usec\nrounds: 11268"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptMedium::test_pycryptodome",
            "value": 96561.5352855161,
            "unit": "iter/sec",
            "range": "stddev: 0.000002612794360166353",
            "extra": "mean: 10.356090518270753 usec\nrounds: 17444"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptLarge::test_pure_python",
            "value": 3.0109668185489586,
            "unit": "iter/sec",
            "range": "stddev: 0.020067225667293635",
            "extra": "mean: 332.119236199992 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptLarge::test_openssl",
            "value": 55951.54072514379,
            "unit": "iter/sec",
            "range": "stddev: 0.0000022165320101308295",
            "extra": "mean: 17.87260881541042 usec\nrounds: 9461"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptLarge::test_pycryptodome",
            "value": 47163.51957056964,
            "unit": "iter/sec",
            "range": "stddev: 0.000002568080068308664",
            "extra": "mean: 21.202828141435123 usec\nrounds: 14477"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptSmall::test_pure_python",
            "value": 12821.47627567545,
            "unit": "iter/sec",
            "range": "stddev: 0.000005060694806906295",
            "extra": "mean: 77.99413877925839 usec\nrounds: 7357"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptSmall::test_openssl",
            "value": 157342.08629241335,
            "unit": "iter/sec",
            "range": "stddev: 0.000001134221948975944",
            "extra": "mean: 6.355578622121127 usec\nrounds: 13584"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptSmall::test_pycryptodome",
            "value": 95222.9376581626,
            "unit": "iter/sec",
            "range": "stddev: 0.000001539355474104818",
            "extra": "mean: 10.501671389196835 usec\nrounds: 11999"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptMedium::test_pure_python",
            "value": 260.9605883841862,
            "unit": "iter/sec",
            "range": "stddev: 0.00004476059707590677",
            "extra": "mean: 3.831996264998452 msec\nrounds: 200"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptMedium::test_openssl",
            "value": 126981.28146375655,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012964256667803515",
            "extra": "mean: 7.875176470678661 usec\nrounds: 8942"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptMedium::test_pycryptodome",
            "value": 77585.62682797824,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016122436145716526",
            "extra": "mean: 12.88898525260595 usec\nrounds: 16342"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptLarge::test_pure_python",
            "value": 4.143813909353184,
            "unit": "iter/sec",
            "range": "stddev: 0.0034610352330857706",
            "extra": "mean: 241.32357819999015 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptLarge::test_openssl",
            "value": 14736.208525002576,
            "unit": "iter/sec",
            "range": "stddev: 0.000003535993500443567",
            "extra": "mean: 67.86006036107074 usec\nrounds: 6312"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptLarge::test_pycryptodome",
            "value": 7495.9265639452815,
            "unit": "iter/sec",
            "range": "stddev: 0.0000060544932645528",
            "extra": "mean: 133.40578932695368 usec\nrounds: 5022"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptSmall::test_pure_python",
            "value": 9884.459668629113,
            "unit": "iter/sec",
            "range": "stddev: 0.000007946179561822915",
            "extra": "mean: 101.16890892617613 usec\nrounds: 7181"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptSmall::test_openssl",
            "value": 154873.7924502179,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013216091829994752",
            "extra": "mean: 6.456870359918619 usec\nrounds: 10560"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptSmall::test_pycryptodome",
            "value": 89162.79882751554,
            "unit": "iter/sec",
            "range": "stddev: 0.000001333400658683742",
            "extra": "mean: 11.215439770284569 usec\nrounds: 8534"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptMedium::test_pure_python",
            "value": 189.40739932441528,
            "unit": "iter/sec",
            "range": "stddev: 0.00014683954147008747",
            "extra": "mean: 5.27962478534014 msec\nrounds: 191"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptMedium::test_openssl",
            "value": 141486.0288205551,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011272636242606794",
            "extra": "mean: 7.067835660779533 usec\nrounds: 10740"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptMedium::test_pycryptodome",
            "value": 73133.82105867364,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016442016137128668",
            "extra": "mean: 13.673564235044172 usec\nrounds: 15490"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptLarge::test_pure_python",
            "value": 3.056509096566374,
            "unit": "iter/sec",
            "range": "stddev: 0.005080684796069995",
            "extra": "mean: 327.1706277999897 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptLarge::test_openssl",
            "value": 56135.08160576093,
            "unit": "iter/sec",
            "range": "stddev: 0.000002807335611943849",
            "extra": "mean: 17.81417201854346 usec\nrounds: 9249"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptLarge::test_pycryptodome",
            "value": 7485.230342633568,
            "unit": "iter/sec",
            "range": "stddev: 0.0000066498517009145035",
            "extra": "mean: 133.59642311931376 usec\nrounds: 5450"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptSmall::test_pure_python",
            "value": 12612.737342523385,
            "unit": "iter/sec",
            "range": "stddev: 0.0000048271488515135715",
            "extra": "mean: 79.2849302132485 usec\nrounds: 7265"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptSmall::test_openssl",
            "value": 141603.1029012013,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011611832229152338",
            "extra": "mean: 7.061992142204085 usec\nrounds: 9799"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptSmall::test_pycryptodome",
            "value": 80198.6929796325,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017106701610781192",
            "extra": "mean: 12.469031138125443 usec\nrounds: 13970"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptMedium::test_pure_python",
            "value": 259.251614886898,
            "unit": "iter/sec",
            "range": "stddev: 0.00020973244876796112",
            "extra": "mean: 3.857256590036145 msec\nrounds: 261"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptMedium::test_openssl",
            "value": 130268.87679778913,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014248470036965838",
            "extra": "mean: 7.676430660811314 usec\nrounds: 18734"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptMedium::test_pycryptodome",
            "value": 71664.46259916511,
            "unit": "iter/sec",
            "range": "stddev: 0.000001939907748338468",
            "extra": "mean: 13.95391751687607 usec\nrounds: 13724"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptLarge::test_pure_python",
            "value": 4.116652691536603,
            "unit": "iter/sec",
            "range": "stddev: 0.0041438201325408024",
            "extra": "mean: 242.91580439999052 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptLarge::test_openssl",
            "value": 50893.23797408246,
            "unit": "iter/sec",
            "range": "stddev: 0.000002167359898642146",
            "extra": "mean: 19.64897577374136 usec\nrounds: 8792"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptLarge::test_pycryptodome",
            "value": 11189.288592693993,
            "unit": "iter/sec",
            "range": "stddev: 0.000004547180563645249",
            "extra": "mean: 89.37118671270545 usec\nrounds: 6909"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptSmall::test_pure_python",
            "value": 3942.4861573781013,
            "unit": "iter/sec",
            "range": "stddev: 0.0000238132858664097",
            "extra": "mean: 253.6470541890341 usec\nrounds: 3211"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptSmall::test_openssl",
            "value": 115530.18927052092,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011533969447974366",
            "extra": "mean: 8.655746228013523 usec\nrounds: 7357"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptSmall::test_pycryptodome",
            "value": 16999.83579662042,
            "unit": "iter/sec",
            "range": "stddev: 0.000009389243030270475",
            "extra": "mean: 58.82409759503682 usec\nrounds: 6486"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptMedium::test_pure_python",
            "value": 175.32474553702605,
            "unit": "iter/sec",
            "range": "stddev: 0.0003682502835265834",
            "extra": "mean: 5.7037014195398585 msec\nrounds: 174"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptMedium::test_openssl",
            "value": 105014.89813375643,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013845799109463304",
            "extra": "mean: 9.52245841086576 usec\nrounds: 9125"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptMedium::test_pycryptodome",
            "value": 16651.60464507575,
            "unit": "iter/sec",
            "range": "stddev: 0.000006992939472703628",
            "extra": "mean: 60.054272324782964 usec\nrounds: 6327"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptLarge::test_pure_python",
            "value": 2.846805582261405,
            "unit": "iter/sec",
            "range": "stddev: 0.0021989503068108847",
            "extra": "mean: 351.27091440000413 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptLarge::test_openssl",
            "value": 34630.19362918026,
            "unit": "iter/sec",
            "range": "stddev: 0.000002912064294370088",
            "extra": "mean: 28.87653504649697 usec\nrounds: 5878"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptLarge::test_pycryptodome",
            "value": 6688.025611714371,
            "unit": "iter/sec",
            "range": "stddev: 0.000012486525248126377",
            "extra": "mean: 149.52095850955715 usec\nrounds: 3784"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptSmall::test_pure_python",
            "value": 3910.6451425104365,
            "unit": "iter/sec",
            "range": "stddev: 0.000018753309869683835",
            "extra": "mean: 255.71228366633403 usec\nrounds: 3349"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptSmall::test_openssl",
            "value": 115549.68230390582,
            "unit": "iter/sec",
            "range": "stddev: 0.000001267662637560062",
            "extra": "mean: 8.65428601845838 usec\nrounds: 15485"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptSmall::test_pycryptodome",
            "value": 13489.823561579968,
            "unit": "iter/sec",
            "range": "stddev: 0.0000066001830895665",
            "extra": "mean: 74.12995399347366 usec\nrounds: 2304"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptMedium::test_pure_python",
            "value": 178.09502274066332,
            "unit": "iter/sec",
            "range": "stddev: 0.00007742742584735592",
            "extra": "mean: 5.61498005172312 msec\nrounds: 174"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptMedium::test_openssl",
            "value": 102842.35673728246,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017866427478790958",
            "extra": "mean: 9.723620030942751 usec\nrounds: 13459"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptMedium::test_pycryptodome",
            "value": 13344.429448493642,
            "unit": "iter/sec",
            "range": "stddev: 0.000006332285461037197",
            "extra": "mean: 74.93763625187309 usec\nrounds: 4877"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptLarge::test_pure_python",
            "value": 2.8400683241824916,
            "unit": "iter/sec",
            "range": "stddev: 0.0031098678797512385",
            "extra": "mean: 352.1042052000098 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptLarge::test_openssl",
            "value": 34605.77711245603,
            "unit": "iter/sec",
            "range": "stddev: 0.0000033604275079407012",
            "extra": "mean: 28.89690922849004 usec\nrounds: 7260"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptLarge::test_pycryptodome",
            "value": 6054.762554386624,
            "unit": "iter/sec",
            "range": "stddev: 0.000010075164900212743",
            "extra": "mean: 165.15924299550088 usec\nrounds: 3605"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestSingleInsertSelect::test_zerodep",
            "value": 601.4842868113553,
            "unit": "iter/sec",
            "range": "stddev: 0.0005231671485889979",
            "extra": "mean: 1.6625538221476963 msec\nrounds: 596"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestSingleInsertSelect::test_aiosqlite",
            "value": 584.8588093826903,
            "unit": "iter/sec",
            "range": "stddev: 0.00039419366555355393",
            "extra": "mean: 1.709814375636207 msec\nrounds: 591"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestBulkInsert::test_zerodep",
            "value": 448.0590622693426,
            "unit": "iter/sec",
            "range": "stddev: 0.0004819821179180347",
            "extra": "mean: 2.231848620436714 msec\nrounds: 411"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestBulkInsert::test_aiosqlite",
            "value": 429.60961793968823,
            "unit": "iter/sec",
            "range": "stddev: 0.0004733672530450158",
            "extra": "mean: 2.327694628429821 msec\nrounds: 401"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestBulkSelect::test_zerodep",
            "value": 963.5058020791814,
            "unit": "iter/sec",
            "range": "stddev: 0.00017832582686286828",
            "extra": "mean: 1.03787646928754 msec\nrounds: 814"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestBulkSelect::test_aiosqlite",
            "value": 893.0461632843721,
            "unit": "iter/sec",
            "range": "stddev: 0.00015789585812228787",
            "extra": "mean: 1.1197629429617408 msec\nrounds: 824"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestCursorIteration::test_zerodep",
            "value": 21.430741956748488,
            "unit": "iter/sec",
            "range": "stddev: 0.0043722009444238565",
            "extra": "mean: 46.661940217384895 msec\nrounds: 23"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestCursorIteration::test_aiosqlite",
            "value": 441.3940591241453,
            "unit": "iter/sec",
            "range": "stddev: 0.0003307475224058464",
            "extra": "mean: 2.2655492962100396 msec\nrounds: 422"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestExecuteInsert::test_zerodep",
            "value": 150.066811151119,
            "unit": "iter/sec",
            "range": "stddev: 0.0009490834907809371",
            "extra": "mean: 6.663698604170302 msec\nrounds: 144"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestExecuteInsert::test_aiosqlite",
            "value": 139.24868680031122,
            "unit": "iter/sec",
            "range": "stddev: 0.0008566875865038787",
            "extra": "mean: 7.181396270070714 msec\nrounds: 137"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeRowInsert::test_zerodep",
            "value": 84.64950810936153,
            "unit": "iter/sec",
            "range": "stddev: 0.0013727264099692772",
            "extra": "mean: 11.813417730768933 msec\nrounds: 156"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeRowInsert::test_aiosqlite",
            "value": 86.83963255294033,
            "unit": "iter/sec",
            "range": "stddev: 0.0008459312151832694",
            "extra": "mean: 11.515479402683638 msec\nrounds: 149"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeRowSelect::test_zerodep",
            "value": 555.8486694694934,
            "unit": "iter/sec",
            "range": "stddev: 0.00040783597045027196",
            "extra": "mean: 1.7990508117153692 msec\nrounds: 478"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeRowSelect::test_aiosqlite",
            "value": 547.4443333502444,
            "unit": "iter/sec",
            "range": "stddev: 0.0002654779451056778",
            "extra": "mean: 1.8266697435339405 msec\nrounds: 464"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeResultFetchall::test_zerodep",
            "value": 177.3393435912718,
            "unit": "iter/sec",
            "range": "stddev: 0.00015498488527482496",
            "extra": "mean: 5.638906628101545 msec\nrounds: 121"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeResultFetchall::test_aiosqlite",
            "value": 171.03319417691227,
            "unit": "iter/sec",
            "range": "stddev: 0.00040200369077275216",
            "extra": "mean: 5.84681824374762 msec\nrounds: 160"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeResultIteration::test_zerodep",
            "value": 2.1123826514456714,
            "unit": "iter/sec",
            "range": "stddev: 0.022028363290607072",
            "extra": "mean: 473.39907819997507 msec\nrounds: 5"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeResultIteration::test_aiosqlite",
            "value": 63.535243742874904,
            "unit": "iter/sec",
            "range": "stddev: 0.0009161292274908055",
            "extra": "mean: 15.739295878787654 msec\nrounds: 66"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestConcurrentTasks::test_zerodep",
            "value": 7.261789044539304,
            "unit": "iter/sec",
            "range": "stddev: 0.0008426820332869155",
            "extra": "mean: 137.70711237501132 msec\nrounds: 8"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestConcurrentTasks::test_aiosqlite",
            "value": 7.206330404546667,
            "unit": "iter/sec",
            "range": "stddev: 0.001901920844955336",
            "extra": "mean: 138.7668818750072 msec\nrounds: 8"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestMixedReadWrite::test_zerodep",
            "value": 34.55670671180105,
            "unit": "iter/sec",
            "range": "stddev: 0.002599954143251068",
            "extra": "mean: 28.937942736843667 msec\nrounds: 38"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestMixedReadWrite::test_aiosqlite",
            "value": 32.290409220108494,
            "unit": "iter/sec",
            "range": "stddev: 0.002373887773567539",
            "extra": "mean: 30.968947875001263 msec\nrounds: 32"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeShort::test_zerodep",
            "value": 420.0904372388369,
            "unit": "iter/sec",
            "range": "stddev: 0.0002548174589667679",
            "extra": "mean: 2.3804398085630862 msec\nrounds: 397"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeShort::test_qrcode",
            "value": 579.0223080594611,
            "unit": "iter/sec",
            "range": "stddev: 0.00003074058756480996",
            "extra": "mean: 1.727049175965959 msec\nrounds: 466"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeURL::test_zerodep",
            "value": 188.53460625282378,
            "unit": "iter/sec",
            "range": "stddev: 0.00008278793551196671",
            "extra": "mean: 5.304066027321297 msec\nrounds: 183"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeURL::test_qrcode",
            "value": 205.3338724117235,
            "unit": "iter/sec",
            "range": "stddev: 0.00006343350942889295",
            "extra": "mean: 4.870117084213258 msec\nrounds: 190"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeLong::test_zerodep",
            "value": 91.45088964922437,
            "unit": "iter/sec",
            "range": "stddev: 0.0001525553223292519",
            "extra": "mean: 10.934830747253223 msec\nrounds: 91"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeLong::test_qrcode",
            "value": 86.96385895072375,
            "unit": "iter/sec",
            "range": "stddev: 0.0004076491318987836",
            "extra": "mean: 11.499029735635686 msec\nrounds: 87"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeNumeric::test_zerodep",
            "value": 235.26040670235227,
            "unit": "iter/sec",
            "range": "stddev: 0.00009047719222235421",
            "extra": "mean: 4.250608991189853 msec\nrounds: 227"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeNumeric::test_qrcode",
            "value": 228.36345058163286,
            "unit": "iter/sec",
            "range": "stddev: 0.0004992360835195136",
            "extra": "mean: 4.378984454180557 msec\nrounds: 251"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeBinary::test_zerodep",
            "value": 29.260536728049356,
            "unit": "iter/sec",
            "range": "stddev: 0.0002773820247724953",
            "extra": "mean: 34.17572306667201 msec\nrounds: 30"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeBinary::test_qrcode",
            "value": 22.854550404109695,
            "unit": "iter/sec",
            "range": "stddev: 0.0017676980828700564",
            "extra": "mean: 43.75496268000006 msec\nrounds: 25"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeHighEcc::test_zerodep",
            "value": 153.14330207620404,
            "unit": "iter/sec",
            "range": "stddev: 0.0003406772270632194",
            "extra": "mean: 6.529831774832703 msec\nrounds: 151"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeHighEcc::test_qrcode",
            "value": 164.9224514300344,
            "unit": "iter/sec",
            "range": "stddev: 0.00028149976184670925",
            "extra": "mean: 6.063455832296025 msec\nrounds: 161"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeLargeData::test_zerodep",
            "value": 27.943772377606543,
            "unit": "iter/sec",
            "range": "stddev: 0.001246607364751307",
            "extra": "mean: 35.78614893103609 msec\nrounds: 29"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeLargeData::test_qrcode",
            "value": 20.898048874021075,
            "unit": "iter/sec",
            "range": "stddev: 0.00030571011787894695",
            "extra": "mean: 47.851357130431765 msec\nrounds: 23"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncGet::test_zerodep",
            "value": 1507.2865718381945,
            "unit": "iter/sec",
            "range": "stddev: 0.00007830184495544713",
            "extra": "mean: 663.4438458377965 usec\nrounds: 733"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncGet::test_httpx",
            "value": 145.9753557978409,
            "unit": "iter/sec",
            "range": "stddev: 0.000558465643544212",
            "extra": "mean: 6.8504714000141576 msec\nrounds: 5"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncPostJSON::test_zerodep",
            "value": 1261.5009260394056,
            "unit": "iter/sec",
            "range": "stddev: 0.0002765361874481264",
            "extra": "mean: 792.7065128200808 usec\nrounds: 1092"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncPostJSON::test_httpx",
            "value": 146.0829679697425,
            "unit": "iter/sec",
            "range": "stddev: 0.002186115295597101",
            "extra": "mean: 6.84542499305686 msec\nrounds: 144"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncClientGet::test_zerodep",
            "value": 1511.2247757612718,
            "unit": "iter/sec",
            "range": "stddev: 0.00019169605133246962",
            "extra": "mean: 661.7149321789375 usec\nrounds: 1327"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncClientGet::test_httpx",
            "value": 992.8518177424661,
            "unit": "iter/sec",
            "range": "stddev: 0.0002747409544794689",
            "extra": "mean: 1.0071996466439346 msec\nrounds: 849"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncGet::test_zerodep",
            "value": 863.7820604554515,
            "unit": "iter/sec",
            "range": "stddev: 0.00021519467289310702",
            "extra": "mean: 1.1576994311189146 msec\nrounds: 617"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncGet::test_httpx",
            "value": 55.92707482804118,
            "unit": "iter/sec",
            "range": "stddev: 0.0021279819841176456",
            "extra": "mean: 17.880427379309527 msec\nrounds: 58"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncPostJSON::test_zerodep",
            "value": 796.5885348686207,
            "unit": "iter/sec",
            "range": "stddev: 0.00023841356146809967",
            "extra": "mean: 1.2553532422669471 msec\nrounds: 582"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncPostJSON::test_httpx",
            "value": 55.806619003893275,
            "unit": "iter/sec",
            "range": "stddev: 0.0019418966007288317",
            "extra": "mean: 17.919021396552193 msec\nrounds: 58"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncStreaming::test_zerodep",
            "value": 1464.0848566459924,
            "unit": "iter/sec",
            "range": "stddev: 0.000048987155743637676",
            "extra": "mean: 683.020519924546 usec\nrounds: 1079"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncStreaming::test_httpx",
            "value": 151.87558120223122,
            "unit": "iter/sec",
            "range": "stddev: 0.002182217969466304",
            "extra": "mean: 6.5843369426744225 msec\nrounds: 157"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncStreaming::test_zerodep",
            "value": 812.5180868077146,
            "unit": "iter/sec",
            "range": "stddev: 0.0002881258520871557",
            "extra": "mean: 1.2307418336112113 msec\nrounds: 601"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncStreaming::test_httpx",
            "value": 56.39183516076386,
            "unit": "iter/sec",
            "range": "stddev: 0.0019646343820156347",
            "extra": "mean: 17.73306361016917 msec\nrounds: 59"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncFileUpload::test_zerodep",
            "value": 966.8836126474076,
            "unit": "iter/sec",
            "range": "stddev: 0.00027480768873635366",
            "extra": "mean: 1.0342506449787858 msec\nrounds: 707"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncFileUpload::test_httpx",
            "value": 137.7664411082575,
            "unit": "iter/sec",
            "range": "stddev: 0.002110865179009557",
            "extra": "mean: 7.258661775360775 msec\nrounds: 138"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncFileUpload::test_zerodep",
            "value": 645.0909593639927,
            "unit": "iter/sec",
            "range": "stddev: 0.00034602276031025445",
            "extra": "mean: 1.5501689885499537 msec\nrounds: 524"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncFileUpload::test_httpx",
            "value": 53.886125071143574,
            "unit": "iter/sec",
            "range": "stddev: 0.0017150903628700945",
            "extra": "mean: 18.55765280356942 msec\nrounds: 56"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncGzipDecompression::test_zerodep",
            "value": 1403.7063755568972,
            "unit": "iter/sec",
            "range": "stddev: 0.000051462483725836055",
            "extra": "mean: 712.3996994052737 usec\nrounds: 1008"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncGzipDecompression::test_httpx",
            "value": 133.87232355350346,
            "unit": "iter/sec",
            "range": "stddev: 0.0024793512909744484",
            "extra": "mean: 7.469803865773193 msec\nrounds: 149"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncClientGet::test_zerodep",
            "value": 772.2132740507524,
            "unit": "iter/sec",
            "range": "stddev: 0.00007148582089830731",
            "extra": "mean: 1.2949790344244676 msec\nrounds: 581"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncClientGet::test_httpx",
            "value": 52.37488168213569,
            "unit": "iter/sec",
            "range": "stddev: 0.0030656810188040024",
            "extra": "mean: 19.09312189131084 msec\nrounds: 46"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5Get::test_zerodep",
            "value": 770.5953239401616,
            "unit": "iter/sec",
            "range": "stddev: 0.00032023345348473946",
            "extra": "mean: 1.2976979861321507 msec\nrounds: 649"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5Get::test_httpx",
            "value": 75.34992169269313,
            "unit": "iter/sec",
            "range": "stddev: 0.002086448335721653",
            "extra": "mean: 13.27141392499911 msec\nrounds: 80"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5PostJSON::test_zerodep",
            "value": 23.59965797449043,
            "unit": "iter/sec",
            "range": "stddev: 0.0010672111189449736",
            "extra": "mean: 42.37349545832103 msec\nrounds: 24"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5PostJSON::test_httpx",
            "value": 75.25261695702513,
            "unit": "iter/sec",
            "range": "stddev: 0.002544617669962334",
            "extra": "mean: 13.288574410257052 msec\nrounds: 78"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncSocks5Get::test_zerodep",
            "value": 504.8046123283638,
            "unit": "iter/sec",
            "range": "stddev: 0.00039007057190514836",
            "extra": "mean: 1.9809644673957987 msec\nrounds: 368"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncSocks5Get::test_httpx",
            "value": 38.68026326270826,
            "unit": "iter/sec",
            "range": "stddev: 0.0023086257364070295",
            "extra": "mean: 25.852978124999026 msec\nrounds: 40"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5Streaming::test_zerodep",
            "value": 763.169375420293,
            "unit": "iter/sec",
            "range": "stddev: 0.00032092411031891995",
            "extra": "mean: 1.3103251155083098 msec\nrounds: 606"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5Streaming::test_httpx",
            "value": 72.5358566254711,
            "unit": "iter/sec",
            "range": "stddev: 0.0023325167159137005",
            "extra": "mean: 13.786285108113663 msec\nrounds: 74"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncGet::test_zerodep[N=10]",
            "value": 104.8446353452276,
            "unit": "iter/sec",
            "range": "stddev: 0.0008687133667153644",
            "extra": "mean: 9.537922438351242 msec\nrounds: 73"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncGet::test_zerodep[N=50]",
            "value": 23.419717070338557,
            "unit": "iter/sec",
            "range": "stddev: 0.002077527975947154",
            "extra": "mean: 42.69906408333668 msec\nrounds: 24"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncGet::test_httpx[N=10]",
            "value": 11.07982644145956,
            "unit": "iter/sec",
            "range": "stddev: 0.007470259835323163",
            "extra": "mean: 90.25412133335446 msec\nrounds: 12"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncGet::test_httpx[N=50]",
            "value": 2.654205584794014,
            "unit": "iter/sec",
            "range": "stddev: 0.0016547366166011035",
            "extra": "mean: 376.76056660004633 msec\nrounds: 5"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConnectionPoolReuse::test_zerodep",
            "value": 14.961596723146842,
            "unit": "iter/sec",
            "range": "stddev: 0.003036975386539206",
            "extra": "mean: 66.83778600000068 msec\nrounds: 16"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConnectionPoolReuse::test_httpx",
            "value": 9.419968714004261,
            "unit": "iter/sec",
            "range": "stddev: 0.004028619107140088",
            "extra": "mean: 106.15746510000008 msec\nrounds: 10"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncPost::test_zerodep",
            "value": 81.76182189895974,
            "unit": "iter/sec",
            "range": "stddev: 0.017619562477573136",
            "extra": "mean: 12.230647223538975 msec\nrounds: 85"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncPost::test_httpx",
            "value": 10.873523147586157,
            "unit": "iter/sec",
            "range": "stddev: 0.005799307335264931",
            "extra": "mean: 91.96651227270277 msec\nrounds: 11"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseSmall::test_zerodep",
            "value": 36953.9153239853,
            "unit": "iter/sec",
            "range": "stddev: 0.0000038765403385822755",
            "extra": "mean: 27.060732028872195 usec\nrounds: 15274"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseSmall::test_python_dotenv",
            "value": 768.4974142887119,
            "unit": "iter/sec",
            "range": "stddev: 0.00009248790384570901",
            "extra": "mean: 1.3012405525470205 msec\nrounds: 628"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseMedium::test_zerodep",
            "value": 5200.9760040875935,
            "unit": "iter/sec",
            "range": "stddev: 0.000012083967179948322",
            "extra": "mean: 192.27160425544588 usec\nrounds: 3055"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseMedium::test_python_dotenv",
            "value": 149.58226829952687,
            "unit": "iter/sec",
            "range": "stddev: 0.00013687611477752523",
            "extra": "mean: 6.685284368048074 msec\nrounds: 144"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseLarge::test_zerodep",
            "value": 741.8253529688387,
            "unit": "iter/sec",
            "range": "stddev: 0.00005746127079694999",
            "extra": "mean: 1.348026184327521 msec\nrounds: 689"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseLarge::test_python_dotenv",
            "value": 14.691528743759394,
            "unit": "iter/sec",
            "range": "stddev: 0.00042793347879660216",
            "extra": "mean: 68.06643593334533 msec\nrounds: 15"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadSmall::test_zerodep",
            "value": 26097.00390735226,
            "unit": "iter/sec",
            "range": "stddev: 0.000003405068497894068",
            "extra": "mean: 38.318574942553916 usec\nrounds: 10895"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadSmall::test_pyyaml",
            "value": 3379.598345795295,
            "unit": "iter/sec",
            "range": "stddev: 0.000012932281206630973",
            "extra": "mean: 295.89314991947 usec\nrounds: 1194"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadMedium::test_zerodep",
            "value": 3853.652174072554,
            "unit": "iter/sec",
            "range": "stddev: 0.000013637208589720835",
            "extra": "mean: 259.4940993190873 usec\nrounds: 2648"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadMedium::test_pyyaml",
            "value": 532.727722308903,
            "unit": "iter/sec",
            "range": "stddev: 0.00012258684953633505",
            "extra": "mean: 1.8771315216446505 msec\nrounds: 462"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadLarge::test_zerodep",
            "value": 179.80449176932288,
            "unit": "iter/sec",
            "range": "stddev: 0.00008459235615360358",
            "extra": "mean: 5.561596321425235 msec\nrounds: 168"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadLarge::test_pyyaml",
            "value": 24.41868192106344,
            "unit": "iter/sec",
            "range": "stddev: 0.0004410315720754459",
            "extra": "mean: 40.95225136363338 msec\nrounds: 22"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpSmall::test_zerodep",
            "value": 49844.70574189234,
            "unit": "iter/sec",
            "range": "stddev: 0.0000020429022066301816",
            "extra": "mean: 20.06231123478261 usec\nrounds: 15069"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpSmall::test_pyyaml",
            "value": 5700.407995423422,
            "unit": "iter/sec",
            "range": "stddev: 0.000009515323666685131",
            "extra": "mean: 175.42603982080774 usec\nrounds: 2461"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpMedium::test_zerodep",
            "value": 7751.19409176586,
            "unit": "iter/sec",
            "range": "stddev: 0.000007514222450976049",
            "extra": "mean: 129.01238030696535 usec\nrounds: 5322"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpMedium::test_pyyaml",
            "value": 1014.1598046044791,
            "unit": "iter/sec",
            "range": "stddev: 0.00002744558379708318",
            "extra": "mean: 986.0378960591903 usec\nrounds: 837"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpLarge::test_zerodep",
            "value": 366.7256072068,
            "unit": "iter/sec",
            "range": "stddev: 0.00010201716549628547",
            "extra": "mean: 2.726834397021233 msec\nrounds: 335"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpLarge::test_pyyaml",
            "value": 47.63012689932254,
            "unit": "iter/sec",
            "range": "stddev: 0.00082804252259774",
            "extra": "mean: 20.995115173926262 msec\nrounds: 46"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadGithubActions::test_zerodep",
            "value": 1082.64018671955,
            "unit": "iter/sec",
            "range": "stddev: 0.000042968688311358505",
            "extra": "mean: 923.6679113400053 usec\nrounds: 970"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadGithubActions::test_pyyaml",
            "value": 154.3817891940008,
            "unit": "iter/sec",
            "range": "stddev: 0.00009819211493976101",
            "extra": "mean: 6.477447924530593 msec\nrounds: 106"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadDockerCompose::test_zerodep",
            "value": 858.2317808884512,
            "unit": "iter/sec",
            "range": "stddev: 0.000026628222031621736",
            "extra": "mean: 1.1651864010032216 msec\nrounds: 798"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadDockerCompose::test_pyyaml",
            "value": 134.937167919897,
            "unit": "iter/sec",
            "range": "stddev: 0.0001298184882077762",
            "extra": "mean: 7.41085658914697 msec\nrounds: 129"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadK8sDeployment::test_zerodep",
            "value": 439.9813656579655,
            "unit": "iter/sec",
            "range": "stddev: 0.00006466367244704449",
            "extra": "mean: 2.27282352857049 msec\nrounds: 420"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadK8sDeployment::test_pyyaml",
            "value": 52.18541427806212,
            "unit": "iter/sec",
            "range": "stddev: 0.02116168139483933",
            "extra": "mean: 19.16244249152935 msec\nrounds: 59"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpGithubActions::test_zerodep",
            "value": 2078.8579233163982,
            "unit": "iter/sec",
            "range": "stddev: 0.00002179601226075446",
            "extra": "mean: 481.03335431634594 usec\nrounds: 1668"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpGithubActions::test_pyyaml",
            "value": 288.29598716770784,
            "unit": "iter/sec",
            "range": "stddev: 0.0000764629531303259",
            "extra": "mean: 3.4686573678123342 msec\nrounds: 261"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpDockerCompose::test_zerodep",
            "value": 1880.415348078566,
            "unit": "iter/sec",
            "range": "stddev: 0.00004645999917861756",
            "extra": "mean: 531.7974037075445 usec\nrounds: 1672"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpDockerCompose::test_pyyaml",
            "value": 256.29679565295123,
            "unit": "iter/sec",
            "range": "stddev: 0.00007983016949451953",
            "extra": "mean: 3.901726502090527 msec\nrounds: 239"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpK8sDeployment::test_zerodep",
            "value": 1192.927348799136,
            "unit": "iter/sec",
            "range": "stddev: 0.000027113415644725428",
            "extra": "mean: 838.2740164408611 usec\nrounds: 1034"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpK8sDeployment::test_pyyaml",
            "value": 163.41220457891725,
            "unit": "iter/sec",
            "range": "stddev: 0.00010578925672042073",
            "extra": "mean: 6.119493966664322 msec\nrounds: 150"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[100B]",
            "value": 26805.696890788455,
            "unit": "iter/sec",
            "range": "stddev: 0.0000032033557348844013",
            "extra": "mean: 37.30550278450851 usec\nrounds: 15444"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[500B]",
            "value": 5713.247937351696,
            "unit": "iter/sec",
            "range": "stddev: 0.000008117338538712446",
            "extra": "mean: 175.0317876915976 usec\nrounds: 5200"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[1KB]",
            "value": 2854.086904046989,
            "unit": "iter/sec",
            "range": "stddev: 0.0000114068816267368",
            "extra": "mean: 350.3747550861318 usec\nrounds: 2507"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[5KB]",
            "value": 558.3860482447059,
            "unit": "iter/sec",
            "range": "stddev: 0.000024543581462259874",
            "extra": "mean: 1.7908756910089598 msec\nrounds: 534"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[10KB]",
            "value": 272.77723913276816,
            "unit": "iter/sec",
            "range": "stddev: 0.00005467581309072553",
            "extra": "mean: 3.665995019156538 msec\nrounds: 261"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[50KB]",
            "value": 52.684402210218444,
            "unit": "iter/sec",
            "range": "stddev: 0.00022494542094947802",
            "extra": "mean: 18.980949921569845 msec\nrounds: 51"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[100KB]",
            "value": 26.118994534680713,
            "unit": "iter/sec",
            "range": "stddev: 0.00032507242807327895",
            "extra": "mean: 38.28631299999712 msec\nrounds: 26"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[500KB]",
            "value": 4.53824215099271,
            "unit": "iter/sec",
            "range": "stddev: 0.06960276609072974",
            "extra": "mean: 220.34963466664217 msec\nrounds: 6"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[100B]",
            "value": 4109.622627735287,
            "unit": "iter/sec",
            "range": "stddev: 0.000012768720566783775",
            "extra": "mean: 243.3313446473492 usec\nrounds: 2681"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[500B]",
            "value": 945.65034428815,
            "unit": "iter/sec",
            "range": "stddev: 0.00004275932850959158",
            "extra": "mean: 1.0574733103415326 msec\nrounds: 841"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[1KB]",
            "value": 475.08521492466843,
            "unit": "iter/sec",
            "range": "stddev: 0.000052483694023065734",
            "extra": "mean: 2.104885541762364 msec\nrounds: 443"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[5KB]",
            "value": 92.78461891403546,
            "unit": "iter/sec",
            "range": "stddev: 0.00022013486899893095",
            "extra": "mean: 10.777648404489279 msec\nrounds: 89"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[10KB]",
            "value": 38.95744373401921,
            "unit": "iter/sec",
            "range": "stddev: 0.02443087825094367",
            "extra": "mean: 25.669035340908664 msec\nrounds: 44"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[50KB]",
            "value": 7.827856256240547,
            "unit": "iter/sec",
            "range": "stddev: 0.05626369373324666",
            "extra": "mean: 127.74889666666745 msec\nrounds: 9"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[100KB]",
            "value": 4.02205325585516,
            "unit": "iter/sec",
            "range": "stddev: 0.07544112468563859",
            "extra": "mean: 248.62922899994828 msec\nrounds: 5"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[500KB]",
            "value": 0.7365323308515669,
            "unit": "iter/sec",
            "range": "stddev: 0.08846003206707857",
            "extra": "mean: 1.3577136509999719 sec\nrounds: 5"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[100B]",
            "value": 46762.574365415494,
            "unit": "iter/sec",
            "range": "stddev: 0.000002810580731898385",
            "extra": "mean: 21.384622501441594 usec\nrounds: 22265"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[500B]",
            "value": 10079.042100973415,
            "unit": "iter/sec",
            "range": "stddev: 0.000007013227617743148",
            "extra": "mean: 99.21577764849518 usec\nrounds: 8572"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[1KB]",
            "value": 5066.104790051437,
            "unit": "iter/sec",
            "range": "stddev: 0.00001999849622406992",
            "extra": "mean: 197.39031098680587 usec\nrounds: 4669"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[5KB]",
            "value": 1015.8701356283052,
            "unit": "iter/sec",
            "range": "stddev: 0.0000757247025749558",
            "extra": "mean: 984.3777909481612 usec\nrounds: 928"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[10KB]",
            "value": 508.5978648059057,
            "unit": "iter/sec",
            "range": "stddev: 0.00004359000690773156",
            "extra": "mean: 1.966189929605045 msec\nrounds: 483"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[50KB]",
            "value": 100.40441710752847,
            "unit": "iter/sec",
            "range": "stddev: 0.00015936371936994378",
            "extra": "mean: 9.959721183671096 msec\nrounds: 98"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[100KB]",
            "value": 49.40374482044391,
            "unit": "iter/sec",
            "range": "stddev: 0.00013856278472449793",
            "extra": "mean: 20.241380560005382 msec\nrounds: 50"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[500KB]",
            "value": 9.878255860411343,
            "unit": "iter/sec",
            "range": "stddev: 0.001409426008427794",
            "extra": "mean: 101.23244570002043 msec\nrounds: 10"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[100B]",
            "value": 6535.846880174808,
            "unit": "iter/sec",
            "range": "stddev: 0.000008334586090840113",
            "extra": "mean: 153.0023604184029 usec\nrounds: 3815"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[500B]",
            "value": 1618.5462056190563,
            "unit": "iter/sec",
            "range": "stddev: 0.00006622386246936355",
            "extra": "mean: 617.838401232125 usec\nrounds: 1458"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[1KB]",
            "value": 847.2419724247776,
            "unit": "iter/sec",
            "range": "stddev: 0.00004009284107957306",
            "extra": "mean: 1.1803003540275916 msec\nrounds: 757"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[5KB]",
            "value": 169.05040237855127,
            "unit": "iter/sec",
            "range": "stddev: 0.0000764618917577476",
            "extra": "mean: 5.915395562092301 msec\nrounds: 153"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[10KB]",
            "value": 82.2706105204839,
            "unit": "iter/sec",
            "range": "stddev: 0.00021357788547567117",
            "extra": "mean: 12.155008862502825 msec\nrounds: 80"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[50KB]",
            "value": 16.246225008122924,
            "unit": "iter/sec",
            "range": "stddev: 0.0010765360545508243",
            "extra": "mean: 61.5527606874835 msec\nrounds: 16"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[100KB]",
            "value": 7.148637695830134,
            "unit": "iter/sec",
            "range": "stddev: 0.057792593819247534",
            "extra": "mean: 139.88679277777769 msec\nrounds: 9"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[500KB]",
            "value": 1.3954891735720196,
            "unit": "iter/sec",
            "range": "stddev: 0.09292868768712972",
            "extra": "mean: 716.594595599986 msec\nrounds: 5"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadSmall::test_zerodep",
            "value": 47093.92545865781,
            "unit": "iter/sec",
            "range": "stddev: 0.0000026378547739327107",
            "extra": "mean: 21.234161099564034 usec\nrounds: 13681"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadSmall::test_commentjson",
            "value": 792.2379497875572,
            "unit": "iter/sec",
            "range": "stddev: 0.00012227863010031112",
            "extra": "mean: 1.2622470310443414 msec\nrounds: 612"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadMedium::test_zerodep",
            "value": 9707.867644114342,
            "unit": "iter/sec",
            "range": "stddev: 0.0000060732067353142925",
            "extra": "mean: 103.00923299116849 usec\nrounds: 6541"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadMedium::test_commentjson",
            "value": 107.4189338451797,
            "unit": "iter/sec",
            "range": "stddev: 0.0005725732419341548",
            "extra": "mean: 9.309345794115549 msec\nrounds: 102"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadLarge::test_zerodep",
            "value": 507.8551797691976,
            "unit": "iter/sec",
            "range": "stddev: 0.0001478403351010856",
            "extra": "mean: 1.9690652765508172 msec\nrounds: 452"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadLarge::test_commentjson",
            "value": 4.477362370782953,
            "unit": "iter/sec",
            "range": "stddev: 0.06776524267660745",
            "extra": "mean: 223.34578200002397 msec\nrounds: 6"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadPlainJson::test_zerodep",
            "value": 15837.645431678045,
            "unit": "iter/sec",
            "range": "stddev: 0.000004499292287384261",
            "extra": "mean: 63.14069880613857 usec\nrounds: 12311"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadPlainJson::test_stdlib",
            "value": 16033.886721729863,
            "unit": "iter/sec",
            "range": "stddev: 0.000006474607647127884",
            "extra": "mean: 62.367909749839626 usec\nrounds: 13252"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadVscodeSettings::test_zerodep",
            "value": 1735.5621671065014,
            "unit": "iter/sec",
            "range": "stddev: 0.00001619456078668882",
            "extra": "mean: 576.1821840511667 usec\nrounds: 1467"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadVscodeSettings::test_commentjson",
            "value": 31.893029150606193,
            "unit": "iter/sec",
            "range": "stddev: 0.0005377353828157645",
            "extra": "mean: 31.354814096766123 msec\nrounds: 31"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadTsconfig::test_zerodep",
            "value": 3722.415218445101,
            "unit": "iter/sec",
            "range": "stddev: 0.000028141091111507533",
            "extra": "mean: 268.642787361511 usec\nrounds: 2864"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadTsconfig::test_commentjson",
            "value": 50.32262838937439,
            "unit": "iter/sec",
            "range": "stddev: 0.02295661898388119",
            "extra": "mean: 19.87177601818489 msec\nrounds: 55"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadEslintConfig::test_zerodep",
            "value": 1220.4792476768564,
            "unit": "iter/sec",
            "range": "stddev: 0.00002256904683387869",
            "extra": "mean: 819.3502690877116 usec\nrounds: 1074"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadEslintConfig::test_commentjson",
            "value": 18.274335915828615,
            "unit": "iter/sec",
            "range": "stddev: 0.0014925878590200893",
            "extra": "mean: 54.721550736836 msec\nrounds: 19"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlSmall::test_zerodep",
            "value": 106775.79541301088,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017482477769429223",
            "extra": "mean: 9.365418409031562 usec\nrounds: 34863"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlSmall::test_jsonlines",
            "value": 33243.84006459093,
            "unit": "iter/sec",
            "range": "stddev: 0.0000029976653977569246",
            "extra": "mean: 30.080760768222195 usec\nrounds: 4272"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlSmall::test_ndjson",
            "value": 92414.72363728746,
            "unit": "iter/sec",
            "range": "stddev: 0.000001536596461574989",
            "extra": "mean: 10.820786565621674 usec\nrounds: 21899"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlMedium::test_zerodep",
            "value": 9970.830376140919,
            "unit": "iter/sec",
            "range": "stddev: 0.000012171740197524817",
            "extra": "mean: 100.29254959475472 usec\nrounds: 5928"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlMedium::test_jsonlines",
            "value": 3431.201390502769,
            "unit": "iter/sec",
            "range": "stddev: 0.00005315387174014406",
            "extra": "mean: 291.4431087513261 usec\nrounds: 2731"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlMedium::test_ndjson",
            "value": 9796.260163514396,
            "unit": "iter/sec",
            "range": "stddev: 0.0000062748224858704955",
            "extra": "mean: 102.07977159737366 usec\nrounds: 6077"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlLarge::test_zerodep",
            "value": 490.94320087546305,
            "unit": "iter/sec",
            "range": "stddev: 0.008839396208555964",
            "extra": "mean: 2.036895506887097 msec\nrounds: 363"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlLarge::test_jsonlines",
            "value": 246.7406398962166,
            "unit": "iter/sec",
            "range": "stddev: 0.010399410185382908",
            "extra": "mean: 4.0528386423112845 msec\nrounds: 260"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlLarge::test_ndjson",
            "value": 546.8434129512591,
            "unit": "iter/sec",
            "range": "stddev: 0.006851765951974556",
            "extra": "mean: 1.8286770514489703 msec\nrounds: 622"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestRepair::test_fast_path",
            "value": 1820.0554411663397,
            "unit": "iter/sec",
            "range": "stddev: 0.00003731523976794947",
            "extra": "mean: 549.4338124992354 usec\nrounds: 1664"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestRepair::test_repair_damaged",
            "value": 221.77160193944536,
            "unit": "iter/sec",
            "range": "stddev: 0.0003440035802666141",
            "extra": "mean: 4.509143602042653 msec\nrounds: 196"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestSimpleLog::test_zerodep",
            "value": 86599.77147254608,
            "unit": "iter/sec",
            "range": "stddev: 0.000005155801903795096",
            "extra": "mean: 11.547374583049802 usec\nrounds: 13810"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestSimpleLog::test_structlog",
            "value": 76737.7446382817,
            "unit": "iter/sec",
            "range": "stddev: 0.000002189275391463128",
            "extra": "mean: 13.03139680106178 usec\nrounds: 13692"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestBoundLog::test_zerodep",
            "value": 83321.31508488726,
            "unit": "iter/sec",
            "range": "stddev: 0.0000021791882565383377",
            "extra": "mean: 12.001730877401611 usec\nrounds: 18185"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestBoundLog::test_structlog",
            "value": 45451.213086375516,
            "unit": "iter/sec",
            "range": "stddev: 0.00000806511659908142",
            "extra": "mean: 22.001612984445526 usec\nrounds: 15927"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestJSONRendering::test_zerodep",
            "value": 104595.44143088942,
            "unit": "iter/sec",
            "range": "stddev: 0.000001591326039513809",
            "extra": "mean: 9.560646107705772 usec\nrounds: 23558"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestJSONRendering::test_structlog",
            "value": 80739.64868794876,
            "unit": "iter/sec",
            "range": "stddev: 0.000004914515990792435",
            "extra": "mean: 12.385488619908504 usec\nrounds: 26055"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestBindAndLog::test_zerodep",
            "value": 86115.53173145364,
            "unit": "iter/sec",
            "range": "stddev: 0.0000021621438218745277",
            "extra": "mean: 11.612307093666248 usec\nrounds: 18369"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestBindAndLog::test_structlog",
            "value": 44741.490054643924,
            "unit": "iter/sec",
            "range": "stddev: 0.00001660687210872797",
            "extra": "mean: 22.350619051325165 usec\nrounds: 11747"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestDecoratorOverhead::test_zerodep",
            "value": 3892143.0764748743,
            "unit": "iter/sec",
            "range": "stddev: 3.915288793788687e-8",
            "extra": "mean: 256.9278621960894 nsec\nrounds: 196117"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestDecoratorOverhead::test_tenacity",
            "value": 51772.748295722005,
            "unit": "iter/sec",
            "range": "stddev: 0.000017896213931896706",
            "extra": "mean: 19.31518091888953 usec\nrounds: 10723"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestRetryWithFailures::test_zerodep",
            "value": 8034.44767998621,
            "unit": "iter/sec",
            "range": "stddev: 0.000008397207274914264",
            "extra": "mean: 124.46406272468457 usec\nrounds: 6138"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestRetryWithFailures::test_tenacity",
            "value": 5217.4400689516115,
            "unit": "iter/sec",
            "range": "stddev: 0.00002111337205098916",
            "extra": "mean: 191.66487526150715 usec\nrounds: 3367"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestBackoffCalculation::test_zerodep",
            "value": 277089.23393414065,
            "unit": "iter/sec",
            "range": "stddev: 7.501252820748883e-7",
            "extra": "mean: 3.6089457024435774 usec\nrounds: 95603"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestBackoffCalculation::test_tenacity",
            "value": 71272.02083991375,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018286620121998953",
            "extra": "mean: 14.030751313283657 usec\nrounds: 36166"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_small_ours",
            "value": 120778.31820750074,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015640321103251545",
            "extra": "mean: 8.279631765380028 usec\nrounds: 23743"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_small_ref",
            "value": 125003.60205145093,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014158267076640894",
            "extra": "mean: 7.999769475350035 usec\nrounds: 31437"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_medium_ours",
            "value": 5507.441541670197,
            "unit": "iter/sec",
            "range": "stddev: 0.000010581123044240306",
            "extra": "mean: 181.57251283265336 usec\nrounds: 4169"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_medium_ref",
            "value": 5483.73090046406,
            "unit": "iter/sec",
            "range": "stddev: 0.000015116302953325713",
            "extra": "mean: 182.3575988959223 usec\nrounds: 3620"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_large_ours",
            "value": 923.4699328652475,
            "unit": "iter/sec",
            "range": "stddev: 0.00007929732858987377",
            "extra": "mean: 1.0828722889735054 msec\nrounds: 789"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_large_ref",
            "value": 926.9977523518875,
            "unit": "iter/sec",
            "range": "stddev: 0.000037432306411916155",
            "extra": "mean: 1.078751267155609 msec\nrounds: 816"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_small_ours",
            "value": 82855.51493961495,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018430221122992071",
            "extra": "mean: 12.069202644251252 usec\nrounds: 22088"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_small_ref",
            "value": 85478.48994487018,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015519826463494933",
            "extra": "mean: 11.698849624565847 usec\nrounds: 14078"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_medium_ours",
            "value": 7444.711764833048,
            "unit": "iter/sec",
            "range": "stddev: 0.000013149405408552165",
            "extra": "mean: 134.32353482424253 usec\nrounds: 5054"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_medium_ref",
            "value": 7743.183002049882,
            "unit": "iter/sec",
            "range": "stddev: 0.000007500275101396984",
            "extra": "mean: 129.14585639203753 usec\nrounds: 4380"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_large_ours",
            "value": 790.8717991683898,
            "unit": "iter/sec",
            "range": "stddev: 0.0002487445051490594",
            "extra": "mean: 1.2644274344483022 msec\nrounds: 389"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_large_ref",
            "value": 970.7512518916664,
            "unit": "iter/sec",
            "range": "stddev: 0.00018839003914974484",
            "extra": "mean: 1.0301300132771787 msec\nrounds: 904"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestSmallTable::test_zerodep",
            "value": 18825.82299559486,
            "unit": "iter/sec",
            "range": "stddev: 0.000005534463222676958",
            "extra": "mean: 53.11852768582784 usec\nrounds: 7260"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestSmallTable::test_reference",
            "value": 5695.217324538245,
            "unit": "iter/sec",
            "range": "stddev: 0.0000313618393168977",
            "extra": "mean: 175.58592464793742 usec\nrounds: 1420"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestMediumTable::test_zerodep",
            "value": 2526.160281052213,
            "unit": "iter/sec",
            "range": "stddev: 0.000021858592621533477",
            "extra": "mean: 395.85770051909503 usec\nrounds: 1930"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestMediumTable::test_reference",
            "value": 567.2806989086375,
            "unit": "iter/sec",
            "range": "stddev: 0.00012977824618612416",
            "extra": "mean: 1.7627957410217714 msec\nrounds: 529"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestLargeTable::test_zerodep",
            "value": 167.0224190010562,
            "unit": "iter/sec",
            "range": "stddev: 0.00038749747572445944",
            "extra": "mean: 5.987220194635526 msec\nrounds: 149"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestLargeTable::test_reference",
            "value": 37.183779827855076,
            "unit": "iter/sec",
            "range": "stddev: 0.0002661972902911599",
            "extra": "mean: 26.89344667566262 msec\nrounds: 37"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSmall::test_zerodep",
            "value": 3704.3592994571122,
            "unit": "iter/sec",
            "range": "stddev: 0.00003914012958357724",
            "extra": "mean: 269.9522155279467 usec\nrounds: 1842"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSmall::test_beautifulsoup4",
            "value": 1046.2668878804955,
            "unit": "iter/sec",
            "range": "stddev: 0.006005629235166864",
            "extra": "mean: 955.7790766233443 usec\nrounds: 783"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestMedium::test_zerodep",
            "value": 459.73484629228875,
            "unit": "iter/sec",
            "range": "stddev: 0.0003586068571899782",
            "extra": "mean: 2.1751668555579173 msec\nrounds: 450"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestMedium::test_beautifulsoup4",
            "value": 171.2797726201555,
            "unit": "iter/sec",
            "range": "stddev: 0.0005797118436501012",
            "extra": "mean: 5.838401024840711 msec\nrounds: 161"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestLarge::test_zerodep",
            "value": 36.454994236234285,
            "unit": "iter/sec",
            "range": "stddev: 0.03800601795159471",
            "extra": "mean: 27.431083750002472 msec\nrounds: 48"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestLarge::test_beautifulsoup4",
            "value": 11.92172182391308,
            "unit": "iter/sec",
            "range": "stddev: 0.07081555078673632",
            "extra": "mean: 83.88050105263812 msec\nrounds: 19"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeSmall::test_zerodep",
            "value": 3607.3473479451286,
            "unit": "iter/sec",
            "range": "stddev: 0.000035212230971710305",
            "extra": "mean: 277.2120074795778 usec\nrounds: 2540"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeSmall::test_beautifulsoup4",
            "value": 1031.7718504214774,
            "unit": "iter/sec",
            "range": "stddev: 0.00008847581988224288",
            "extra": "mean: 969.2065155601031 usec\nrounds: 739"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeMedium::test_zerodep",
            "value": 455.2907902820968,
            "unit": "iter/sec",
            "range": "stddev: 0.00032206780766274814",
            "extra": "mean: 2.196398480585129 msec\nrounds: 412"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeMedium::test_beautifulsoup4",
            "value": 130.6028348304284,
            "unit": "iter/sec",
            "range": "stddev: 0.0005708007508027739",
            "extra": "mean: 7.6568016406257655 msec\nrounds: 128"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeLarge::test_zerodep",
            "value": 31.36681758449611,
            "unit": "iter/sec",
            "range": "stddev: 0.04574467744532956",
            "extra": "mean: 31.88082429166409 msec\nrounds: 48"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeLarge::test_beautifulsoup4",
            "value": 11.357141968212948,
            "unit": "iter/sec",
            "range": "stddev: 0.0540202951435737",
            "extra": "mean: 88.05032135715659 msec\nrounds: 14"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsSmall::test_zerodep",
            "value": 3428.536996990098,
            "unit": "iter/sec",
            "range": "stddev: 0.000038347067479891206",
            "extra": "mean: 291.66959577157746 usec\nrounds: 2318"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsSmall::test_beautifulsoup4",
            "value": 1144.4016230295254,
            "unit": "iter/sec",
            "range": "stddev: 0.00010538055167301474",
            "extra": "mean: 873.819103255676 usec\nrounds: 891"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsMedium::test_zerodep",
            "value": 429.9804497798117,
            "unit": "iter/sec",
            "range": "stddev: 0.00038225550999021967",
            "extra": "mean: 2.325687134175726 msec\nrounds: 395"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsMedium::test_beautifulsoup4",
            "value": 151.20258545779322,
            "unit": "iter/sec",
            "range": "stddev: 0.0009449922453589759",
            "extra": "mean: 6.613643523173356 msec\nrounds: 151"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsLarge::test_zerodep",
            "value": 32.27774847025255,
            "unit": "iter/sec",
            "range": "stddev: 0.04345270024424644",
            "extra": "mean: 30.981095255810942 msec\nrounds: 43"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsLarge::test_beautifulsoup4",
            "value": 11.788926709546791,
            "unit": "iter/sec",
            "range": "stddev: 0.06764993826299517",
            "extra": "mean: 84.82536405881547 msec\nrounds: 17"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectSmall::test_zerodep",
            "value": 2360.537568753652,
            "unit": "iter/sec",
            "range": "stddev: 0.00005741735745220769",
            "extra": "mean: 423.63231716239676 usec\nrounds: 1690"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectSmall::test_beautifulsoup4",
            "value": 797.9801526332573,
            "unit": "iter/sec",
            "range": "stddev: 0.00013928306508813486",
            "extra": "mean: 1.2531640000068884 msec\nrounds: 7"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectMedium::test_zerodep",
            "value": 324.89795987599746,
            "unit": "iter/sec",
            "range": "stddev: 0.0004204495607151871",
            "extra": "mean: 3.0778894406775166 msec\nrounds: 295"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectMedium::test_beautifulsoup4",
            "value": 116.97507769441093,
            "unit": "iter/sec",
            "range": "stddev: 0.0006803771076309376",
            "extra": "mean: 8.548829543096598 msec\nrounds: 116"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectLarge::test_zerodep",
            "value": 25.391391781246764,
            "unit": "iter/sec",
            "range": "stddev: 0.04811482761066633",
            "extra": "mean: 39.38342602939027 msec\nrounds: 34"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectLarge::test_beautifulsoup4",
            "value": 9.095047840129457,
            "unit": "iter/sec",
            "range": "stddev: 0.07501646340821827",
            "extra": "mean: 109.94994392308399 msec\nrounds: 13"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectSmall::test_zerodep",
            "value": 2033.581376369639,
            "unit": "iter/sec",
            "range": "stddev: 0.00005163360950386892",
            "extra": "mean: 491.74329172172384 usec\nrounds: 1546"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectSmall::test_beautifulsoup4",
            "value": 652.1504746996443,
            "unit": "iter/sec",
            "range": "stddev: 0.00009248349432600579",
            "extra": "mean: 1.5333884414644672 msec\nrounds: 410"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectMedium::test_zerodep",
            "value": 244.22337832659827,
            "unit": "iter/sec",
            "range": "stddev: 0.00039346430640712683",
            "extra": "mean: 4.0946121000042295 msec\nrounds: 230"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectMedium::test_beautifulsoup4",
            "value": 90.7993521476213,
            "unit": "iter/sec",
            "range": "stddev: 0.0006654418899386893",
            "extra": "mean: 11.013294438204834 msec\nrounds: 89"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectLarge::test_zerodep",
            "value": 8.620960728987082,
            "unit": "iter/sec",
            "range": "stddev: 0.05957204459204766",
            "extra": "mean: 115.99635254544243 msec\nrounds: 11"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectLarge::test_beautifulsoup4",
            "value": 8.08245983516035,
            "unit": "iter/sec",
            "range": "stddev: 0.060102480229897705",
            "extra": "mean: 123.72471009998662 msec\nrounds: 10"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseBlogPost::test_zerodep",
            "value": 326.26179209591027,
            "unit": "iter/sec",
            "range": "stddev: 0.0004362568559422185",
            "extra": "mean: 3.06502331632517 msec\nrounds: 294"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseBlogPost::test_beautifulsoup4",
            "value": 90.34413800544506,
            "unit": "iter/sec",
            "range": "stddev: 0.02122931796822552",
            "extra": "mean: 11.068786775515305 msec\nrounds: 98"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseDocsPage::test_zerodep",
            "value": 223.42251933930413,
            "unit": "iter/sec",
            "range": "stddev: 0.0005480768232577502",
            "extra": "mean: 4.475824563061766 msec\nrounds: 222"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseDocsPage::test_beautifulsoup4",
            "value": 61.14832708582971,
            "unit": "iter/sec",
            "range": "stddev: 0.026852460316167115",
            "extra": "mean: 16.353677159415476 msec\nrounds: 69"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseEcommerce::test_zerodep",
            "value": 127.28814633680452,
            "unit": "iter/sec",
            "range": "stddev: 0.018018143971149335",
            "extra": "mean: 7.85619108124962 msec\nrounds: 160"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseEcommerce::test_beautifulsoup4",
            "value": 45.466308752050885,
            "unit": "iter/sec",
            "range": "stddev: 0.028728595211612362",
            "extra": "mean: 21.994308037044956 msec\nrounds: 54"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSerializeBlogPost::test_zerodep",
            "value": 302.22546182104264,
            "unit": "iter/sec",
            "range": "stddev: 0.0005567789830025584",
            "extra": "mean: 3.3087880616495906 msec\nrounds: 292"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSerializeBlogPost::test_beautifulsoup4",
            "value": 84.04019062444931,
            "unit": "iter/sec",
            "range": "stddev: 0.0007319077624059776",
            "extra": "mean: 11.899068678564802 msec\nrounds: 84"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSerializeEcommerce::test_zerodep",
            "value": 116.32404095719681,
            "unit": "iter/sec",
            "range": "stddev: 0.02000215095250642",
            "extra": "mean: 8.596675216673097 msec\nrounds: 120"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSerializeEcommerce::test_beautifulsoup4",
            "value": 40.97738576912078,
            "unit": "iter/sec",
            "range": "stddev: 0.000661048480539692",
            "extra": "mean: 24.40370417074208 msec\nrounds: 41"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSelectEcommerce::test_zerodep",
            "value": 88.2214924003439,
            "unit": "iter/sec",
            "range": "stddev: 0.021736713432752755",
            "extra": "mean: 11.335106364581312 msec\nrounds: 96"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSelectEcommerce::test_beautifulsoup4",
            "value": 39.024276808546816,
            "unit": "iter/sec",
            "range": "stddev: 0.0007346225033092045",
            "extra": "mean: 25.62507448647933 msec\nrounds: 37"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSelectDocsPage::test_zerodep",
            "value": 127.00321016271594,
            "unit": "iter/sec",
            "range": "stddev: 0.016988904553068777",
            "extra": "mean: 7.873816722575788 msec\nrounds: 155"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSelectDocsPage::test_beautifulsoup4",
            "value": 51.56047971843596,
            "unit": "iter/sec",
            "range": "stddev: 0.0012917345494474612",
            "extra": "mean: 19.394699301884895 msec\nrounds: 53"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[5nodes]",
            "value": 3753.323172113328,
            "unit": "iter/sec",
            "range": "stddev: 0.00003639361057232952",
            "extra": "mean: 266.4305614368253 usec\nrounds: 2588"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[25nodes]",
            "value": 917.4714778853482,
            "unit": "iter/sec",
            "range": "stddev: 0.00014349087324827366",
            "extra": "mean: 1.0899521392260272 msec\nrounds: 905"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[50nodes]",
            "value": 458.17709112679205,
            "unit": "iter/sec",
            "range": "stddev: 0.0004271156625695678",
            "extra": "mean: 2.182562200001546 msec\nrounds: 445"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[250nodes]",
            "value": 101.5498559320145,
            "unit": "iter/sec",
            "range": "stddev: 0.0004248196295648747",
            "extra": "mean: 9.847379800021372 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[500nodes]",
            "value": 35.97068498813336,
            "unit": "iter/sec",
            "range": "stddev: 0.039690004369904636",
            "extra": "mean: 27.800415819990576 msec\nrounds: 50"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[2500nodes]",
            "value": 6.482562489155594,
            "unit": "iter/sec",
            "range": "stddev: 0.09811551434175979",
            "extra": "mean: 154.25998618183135 msec\nrounds: 11"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[5000nodes]",
            "value": 3.3069677375363375,
            "unit": "iter/sec",
            "range": "stddev: 0.11789997144549455",
            "extra": "mean: 302.39182216666904 msec\nrounds: 6"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[25000nodes]",
            "value": 0.6756925690856203,
            "unit": "iter/sec",
            "range": "stddev: 0.07592876963489463",
            "extra": "mean: 1.4799629976000006 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[5nodes]",
            "value": 1382.074320343076,
            "unit": "iter/sec",
            "range": "stddev: 0.00008681802871913267",
            "extra": "mean: 723.550090816945 usec\nrounds: 1002"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[25nodes]",
            "value": 320.2582721621302,
            "unit": "iter/sec",
            "range": "stddev: 0.000601782190641722",
            "extra": "mean: 3.1224798449351265 msec\nrounds: 316"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[50nodes]",
            "value": 167.41057874319853,
            "unit": "iter/sec",
            "range": "stddev: 0.0007533177528547023",
            "extra": "mean: 5.973338169590598 msec\nrounds: 171"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[250nodes]",
            "value": 22.70348108775544,
            "unit": "iter/sec",
            "range": "stddev: 0.067031749316307",
            "extra": "mean: 44.04610888236542 msec\nrounds: 34"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[500nodes]",
            "value": 12.751074654727727,
            "unit": "iter/sec",
            "range": "stddev: 0.06862271421195329",
            "extra": "mean: 78.42476238888845 msec\nrounds: 18"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[2500nodes]",
            "value": 2.4786441224549796,
            "unit": "iter/sec",
            "range": "stddev: 0.11782241411417857",
            "extra": "mean: 403.44638060003035 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[5000nodes]",
            "value": 1.22561112244175,
            "unit": "iter/sec",
            "range": "stddev: 0.1889943471719066",
            "extra": "mean: 815.9194883999817 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[25000nodes]",
            "value": 0.26045570502931925,
            "unit": "iter/sec",
            "range": "stddev: 0.1117428470978153",
            "extra": "mean: 3.839424442199993 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[5nodes]",
            "value": 3700.967164298704,
            "unit": "iter/sec",
            "range": "stddev: 0.00003387777403845972",
            "extra": "mean: 270.19964123067 usec\nrounds: 2503"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[25nodes]",
            "value": 897.5390596629564,
            "unit": "iter/sec",
            "range": "stddev: 0.00013790665906735603",
            "extra": "mean: 1.1141576394185226 msec\nrounds: 893"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[50nodes]",
            "value": 455.8390950586901,
            "unit": "iter/sec",
            "range": "stddev: 0.00033504837435695316",
            "extra": "mean: 2.193756548834953 msec\nrounds: 430"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[250nodes]",
            "value": 95.32281215804977,
            "unit": "iter/sec",
            "range": "stddev: 0.0004475212023601257",
            "extra": "mean: 10.490668260415484 msec\nrounds: 96"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[500nodes]",
            "value": 28.96992089294976,
            "unit": "iter/sec",
            "range": "stddev: 0.07017788669216606",
            "extra": "mean: 34.518561638301335 msec\nrounds: 47"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[2500nodes]",
            "value": 6.142499086932685,
            "unit": "iter/sec",
            "range": "stddev: 0.09738375308573916",
            "extra": "mean: 162.80018700000483 msec\nrounds: 10"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[5000nodes]",
            "value": 2.980516410126933,
            "unit": "iter/sec",
            "range": "stddev: 0.12074191232863075",
            "extra": "mean: 335.51232820000223 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[25000nodes]",
            "value": 0.6416869370105098,
            "unit": "iter/sec",
            "range": "stddev: 0.081989681857307",
            "extra": "mean: 1.5583923285999846 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[5nodes]",
            "value": 1028.1576455077375,
            "unit": "iter/sec",
            "range": "stddev: 0.00008848477000811986",
            "extra": "mean: 972.6134940193609 usec\nrounds: 836"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[25nodes]",
            "value": 187.1823947089497,
            "unit": "iter/sec",
            "range": "stddev: 0.01912424689258824",
            "extra": "mean: 5.342382768181282 msec\nrounds: 220"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[50nodes]",
            "value": 129.59496570842055,
            "unit": "iter/sec",
            "range": "stddev: 0.0006848618746783348",
            "extra": "mean: 7.716349123081902 msec\nrounds: 130"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[250nodes]",
            "value": 22.281593909703016,
            "unit": "iter/sec",
            "range": "stddev: 0.04030404365838476",
            "extra": "mean: 44.88009269231533 msec\nrounds: 26"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[500nodes]",
            "value": 9.587987559935938,
            "unit": "iter/sec",
            "range": "stddev: 0.07707640247656504",
            "extra": "mean: 104.29717328572353 msec\nrounds: 14"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[2500nodes]",
            "value": 2.1949591400716213,
            "unit": "iter/sec",
            "range": "stddev: 0.13188459952753187",
            "extra": "mean: 455.58934640002917 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[5000nodes]",
            "value": 0.9951325578762735,
            "unit": "iter/sec",
            "range": "stddev: 0.1985163214015278",
            "extra": "mean: 1.0048912500000142 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[25000nodes]",
            "value": 0.22089367957033648,
            "unit": "iter/sec",
            "range": "stddev: 0.07899092854898766",
            "extra": "mean: 4.527064794000057 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[5nodes]",
            "value": 2417.4712523112444,
            "unit": "iter/sec",
            "range": "stddev: 0.000050727990467409035",
            "extra": "mean: 413.65538433763845 usec\nrounds: 1673"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[25nodes]",
            "value": 628.0289889302418,
            "unit": "iter/sec",
            "range": "stddev: 0.00024692877916944965",
            "extra": "mean: 1.5922831869645986 msec\nrounds: 583"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[50nodes]",
            "value": 327.44630535220597,
            "unit": "iter/sec",
            "range": "stddev: 0.00042717293057877134",
            "extra": "mean: 3.0539358168185333 msec\nrounds: 333"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[250nodes]",
            "value": 48.26664189592568,
            "unit": "iter/sec",
            "range": "stddev: 0.05116076036431916",
            "extra": "mean: 20.71824267692451 msec\nrounds: 65"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[500nodes]",
            "value": 24.901205349699158,
            "unit": "iter/sec",
            "range": "stddev: 0.04950326740355365",
            "extra": "mean: 40.15869858332306 msec\nrounds: 36"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[2500nodes]",
            "value": 4.961050657956348,
            "unit": "iter/sec",
            "range": "stddev: 0.10332245930638743",
            "extra": "mean: 201.57020537499193 msec\nrounds: 8"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[5000nodes]",
            "value": 2.3151761612935124,
            "unit": "iter/sec",
            "range": "stddev: 0.12139571149398128",
            "extra": "mean: 431.93257459997767 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[25000nodes]",
            "value": 0.5043309452197926,
            "unit": "iter/sec",
            "range": "stddev: 0.14572729121794717",
            "extra": "mean: 1.9828249872000014 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[5nodes]",
            "value": 860.2993030975725,
            "unit": "iter/sec",
            "range": "stddev: 0.00010211614775514121",
            "extra": "mean: 1.1623861560731534 msec\nrounds: 692"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[25nodes]",
            "value": 213.40275883202975,
            "unit": "iter/sec",
            "range": "stddev: 0.0007137771027033648",
            "extra": "mean: 4.685975033655045 msec\nrounds: 208"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[50nodes]",
            "value": 114.59497349463835,
            "unit": "iter/sec",
            "range": "stddev: 0.0008296966694169776",
            "extra": "mean: 8.726386241075293 msec\nrounds: 112"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[250nodes]",
            "value": 17.574222288454408,
            "unit": "iter/sec",
            "range": "stddev: 0.07740196037506808",
            "extra": "mean: 56.90152221739916 msec\nrounds: 23"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[500nodes]",
            "value": 8.300269513006963,
            "unit": "iter/sec",
            "range": "stddev: 0.09327447263347517",
            "extra": "mean: 120.47801561539018 msec\nrounds: 13"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[2500nodes]",
            "value": 2.0037410582934396,
            "unit": "iter/sec",
            "range": "stddev: 0.1309434873085405",
            "extra": "mean: 499.06648160001623 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[5000nodes]",
            "value": 0.9438931599841529,
            "unit": "iter/sec",
            "range": "stddev: 0.004187681961526711",
            "extra": "mean: 1.0594419393999943 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[25000nodes]",
            "value": 0.20277845867967978,
            "unit": "iter/sec",
            "range": "stddev: 0.08573160147534671",
            "extra": "mean: 4.9314902899999655 sec\nrounds: 5"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkSimple::test_ours",
            "value": 163869.94291262756,
            "unit": "iter/sec",
            "range": "stddev: 8.561385034878032e-7",
            "extra": "mean: 6.102400368401797 usec\nrounds: 9214"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkSimple::test_pydantic",
            "value": 699746.1652643587,
            "unit": "iter/sec",
            "range": "stddev: 4.563350887924183e-7",
            "extra": "mean: 1.4290896465609177 usec\nrounds: 57827"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkNested::test_ours",
            "value": 84535.36178510524,
            "unit": "iter/sec",
            "range": "stddev: 0.000002644659360412133",
            "extra": "mean: 11.829369140716159 usec\nrounds: 9877"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkNested::test_pydantic",
            "value": 485701.1900297402,
            "unit": "iter/sec",
            "range": "stddev: 6.141826462746405e-7",
            "extra": "mean: 2.0588790402979424 usec\nrounds: 50488"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConstrained::test_ours",
            "value": 97692.33521375692,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012644680345950839",
            "extra": "mean: 10.236217588738539 usec\nrounds: 8369"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConstrained::test_pydantic",
            "value": 665688.4620799288,
            "unit": "iter/sec",
            "range": "stddev: 4.3233122946822607e-7",
            "extra": "mean: 1.5022041945499884 usec\nrounds: 57264"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkListOfDicts::test_ours",
            "value": 3961.4828646804417,
            "unit": "iter/sec",
            "range": "stddev: 0.00001999696973101333",
            "extra": "mean: 252.43072711881248 usec\nrounds: 2950"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkListOfDicts::test_pydantic",
            "value": 32321.259611643247,
            "unit": "iter/sec",
            "range": "stddev: 0.0000031738565454479555",
            "extra": "mean: 30.93938825452722 usec\nrounds: 613"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkJsonSchema::test_ours",
            "value": 104412.61099098825,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014214272045565505",
            "extra": "mean: 9.577387161463754 usec\nrounds: 16076"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkJsonSchema::test_pydantic",
            "value": 5592.216074469343,
            "unit": "iter/sec",
            "range": "stddev: 0.00003566021745546306",
            "extra": "mean: 178.81998597396688 usec\nrounds: 1426"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkDiscUnionFlat50::test_ours",
            "value": 2548.261515371309,
            "unit": "iter/sec",
            "range": "stddev: 0.000013918233527406413",
            "extra": "mean: 392.424401486238 usec\nrounds: 1345"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkDiscUnionFlat500::test_ours",
            "value": 257.3213553185969,
            "unit": "iter/sec",
            "range": "stddev: 0.00005928422027014802",
            "extra": "mean: 3.886191252031421 msec\nrounds: 246"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkDiscUnionFlat2000::test_ours",
            "value": 63.55111353736533,
            "unit": "iter/sec",
            "range": "stddev: 0.00017575572271802362",
            "extra": "mean: 15.73536550877339 msec\nrounds: 57"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConversationSmall::test_ours",
            "value": 1646.0594900241094,
            "unit": "iter/sec",
            "range": "stddev: 0.000048258116528891596",
            "extra": "mean: 607.511457550877 usec\nrounds: 1331"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConversationMedium::test_ours",
            "value": 111.39249549514878,
            "unit": "iter/sec",
            "range": "stddev: 0.00015536570815991238",
            "extra": "mean: 8.977265439246317 msec\nrounds: 107"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConversationLarge::test_ours",
            "value": 15.666391094849985,
            "unit": "iter/sec",
            "range": "stddev: 0.08852835073303897",
            "extra": "mean: 63.830909999989096 msec\nrounds: 22"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkTools10::test_ours",
            "value": 2334.977616475829,
            "unit": "iter/sec",
            "range": "stddev: 0.000015778747546324664",
            "extra": "mean: 428.26963005722314 usec\nrounds: 1730"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkTools50::test_ours",
            "value": 309.35717794773666,
            "unit": "iter/sec",
            "range": "stddev: 0.0000442096853613773",
            "extra": "mean: 3.232509446310445 msec\nrounds: 298"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkTools200::test_ours",
            "value": 61.273611921935284,
            "unit": "iter/sec",
            "range": "stddev: 0.00017293841808467062",
            "extra": "mean: 16.32023914754748 msec\nrounds: 61"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestSmallStream::test_zerodep",
            "value": 34314.85780825637,
            "unit": "iter/sec",
            "range": "stddev: 0.0000031289359307453957",
            "extra": "mean: 29.14189548992955 usec\nrounds: 9913"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestSmallStream::test_httpx_sse",
            "value": 48101.45883225948,
            "unit": "iter/sec",
            "range": "stddev: 0.000001812738996350354",
            "extra": "mean: 20.789390265422576 usec\nrounds: 21675"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestMediumStream::test_zerodep",
            "value": 2609.8112260516095,
            "unit": "iter/sec",
            "range": "stddev: 0.00003463939375671816",
            "extra": "mean: 383.16947602103113 usec\nrounds: 2252"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestMediumStream::test_httpx_sse",
            "value": 3297.401415762794,
            "unit": "iter/sec",
            "range": "stddev: 0.000010884451827988126",
            "extra": "mean: 303.26911222262214 usec\nrounds: 3101"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestLargeStream::test_zerodep",
            "value": 346.3144189708008,
            "unit": "iter/sec",
            "range": "stddev: 0.0002541464237323125",
            "extra": "mean: 2.8875494210488366 msec\nrounds: 285"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestLargeStream::test_httpx_sse",
            "value": 467.87026992192403,
            "unit": "iter/sec",
            "range": "stddev: 0.0002180248031300876",
            "extra": "mean: 2.137344610861629 msec\nrounds: 442"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderSmall::test_zerodep",
            "value": 18795.6353277462,
            "unit": "iter/sec",
            "range": "stddev: 0.000004067245165096708",
            "extra": "mean: 53.20384134734704 usec\nrounds: 3952"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderSmall::test_mistune",
            "value": 8339.2107787526,
            "unit": "iter/sec",
            "range": "stddev: 0.000024032768652369194",
            "extra": "mean: 119.91542443655352 usec\nrounds: 311"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderMedium::test_zerodep",
            "value": 2632.3919707252544,
            "unit": "iter/sec",
            "range": "stddev: 0.00002642302735979551",
            "extra": "mean: 379.88263568684584 usec\nrounds: 1345"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderMedium::test_mistune",
            "value": 1055.5925716608763,
            "unit": "iter/sec",
            "range": "stddev: 0.00011338970814973753",
            "extra": "mean: 947.335200006754 usec\nrounds: 140"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderLarge::test_zerodep",
            "value": 161.5557929399845,
            "unit": "iter/sec",
            "range": "stddev: 0.00009330730772907396",
            "extra": "mean: 6.189812087836953 msec\nrounds: 148"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderLarge::test_mistune",
            "value": 72.19460680273757,
            "unit": "iter/sec",
            "range": "stddev: 0.0007471929438000137",
            "extra": "mean: 13.851450188410483 msec\nrounds: 69"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderGFMMedium::test_zerodep",
            "value": 2844.563855432691,
            "unit": "iter/sec",
            "range": "stddev: 0.000026807423023251932",
            "extra": "mean: 351.54774187619296 usec\nrounds: 2185"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderGFMMedium::test_mistune",
            "value": 1284.95279081275,
            "unit": "iter/sec",
            "range": "stddev: 0.00002598359813211794",
            "extra": "mean: 778.2387081843578 usec\nrounds: 281"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderGFMLarge::test_zerodep",
            "value": 140.77868358349167,
            "unit": "iter/sec",
            "range": "stddev: 0.0007171811984553211",
            "extra": "mean: 7.103348138689829 msec\nrounds: 137"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderGFMLarge::test_mistune",
            "value": 62.430666452766886,
            "unit": "iter/sec",
            "range": "stddev: 0.021217353445211216",
            "extra": "mean: 16.01776910000743 msec\nrounds: 70"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseSmall::test_zerodep",
            "value": 98770.27589502641,
            "unit": "iter/sec",
            "range": "stddev: 0.000001343297507851228",
            "extra": "mean: 10.124503459550985 usec\nrounds: 23414"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseSmall::test_unidiff",
            "value": 47230.214958131684,
            "unit": "iter/sec",
            "range": "stddev: 0.0000021953947435976786",
            "extra": "mean: 21.172886909078713 usec\nrounds: 12680"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseMedium::test_zerodep",
            "value": 32702.059448808242,
            "unit": "iter/sec",
            "range": "stddev: 0.00000292628949647353",
            "extra": "mean: 30.579113880133413 usec\nrounds: 18379"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseMedium::test_unidiff",
            "value": 16583.522776542606,
            "unit": "iter/sec",
            "range": "stddev: 0.00000446240703832644",
            "extra": "mean: 60.30081867855605 usec\nrounds: 7881"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseLarge::test_zerodep",
            "value": 10497.013009503364,
            "unit": "iter/sec",
            "range": "stddev: 0.00001064829674588706",
            "extra": "mean: 95.26519583186762 usec\nrounds: 6143"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseLarge::test_unidiff",
            "value": 5406.8389218916645,
            "unit": "iter/sec",
            "range": "stddev: 0.000016024061136172467",
            "extra": "mean: 184.95095090610448 usec\nrounds: 4196"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestApplySmall::test_zerodep",
            "value": 396932.6828896657,
            "unit": "iter/sec",
            "range": "stddev: 5.391735047144534e-7",
            "extra": "mean: 2.5193188747270963 usec\nrounds: 54040"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestApplyMedium::test_zerodep",
            "value": 135230.23905043345,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010369900288274631",
            "extra": "mean: 7.39479577217234 usec\nrounds: 64521"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestApplyLarge::test_zerodep",
            "value": 16698.464113061356,
            "unit": "iter/sec",
            "range": "stddev: 0.000005557614930945601",
            "extra": "mean: 59.885747169873596 usec\nrounds: 6712"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestCronParsing::test_zerodep",
            "value": 22685.123064295974,
            "unit": "iter/sec",
            "range": "stddev: 0.000008030806347256201",
            "extra": "mean: 44.08175336610345 usec\nrounds: 12403"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestCronParsing::test_croniter",
            "value": 2777.3657232261007,
            "unit": "iter/sec",
            "range": "stddev: 0.000057358013623903555",
            "extra": "mean: 360.05341019274607 usec\nrounds: 1236"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestCronParsing::test_apscheduler",
            "value": 5683.489532141765,
            "unit": "iter/sec",
            "range": "stddev: 0.000010718905731454365",
            "extra": "mean: 175.94824347695422 usec\nrounds: 230"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestNextFireTime::test_zerodep",
            "value": 18709.26174112974,
            "unit": "iter/sec",
            "range": "stddev: 0.000004452606559643618",
            "extra": "mean: 53.44946336399995 usec\nrounds: 9690"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestNextFireTime::test_croniter",
            "value": 1492.0110650104739,
            "unit": "iter/sec",
            "range": "stddev: 0.000026111222398715815",
            "extra": "mean: 670.2363162387003 usec\nrounds: 1053"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestNextFireTime::test_apscheduler",
            "value": 7809.176502685944,
            "unit": "iter/sec",
            "range": "stddev: 0.000009013316402452554",
            "extra": "mean: 128.05447535422624 usec\nrounds: 4443"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestBatchNextFireTime::test_zerodep",
            "value": 1490.776770847636,
            "unit": "iter/sec",
            "range": "stddev: 0.000021099983629088363",
            "extra": "mean: 670.7912408853897 usec\nrounds: 1399"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestBatchNextFireTime::test_croniter",
            "value": 235.9814539248641,
            "unit": "iter/sec",
            "range": "stddev: 0.0000935234970365144",
            "extra": "mean: 4.2376211493230205 msec\nrounds: 221"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestBatchNextFireTime::test_apscheduler",
            "value": 1078.8291310090067,
            "unit": "iter/sec",
            "range": "stddev: 0.00008494703980488936",
            "extra": "mean: 926.9308468382947 usec\nrounds: 1012"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestJobAddOverhead::test_zerodep",
            "value": 1906.3230461693377,
            "unit": "iter/sec",
            "range": "stddev: 0.00004525950209593021",
            "extra": "mean: 524.5700627757981 usec\nrounds: 908"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestJobAddOverhead::test_schedule",
            "value": 2189.1963068354926,
            "unit": "iter/sec",
            "range": "stddev: 0.0003164010609063744",
            "extra": "mean: 456.78863831335025 usec\nrounds: 1305"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestIndexingPerformance::test_index_1k_ours",
            "value": 4.7323138781490774,
            "unit": "iter/sec",
            "range": "stddev: 0.10639584630589044",
            "extra": "mean: 211.31311780002306 msec\nrounds: 5"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestIndexingPerformance::test_index_1k_rank_bm25",
            "value": 78.24182176377796,
            "unit": "iter/sec",
            "range": "stddev: 0.00007655317635257181",
            "extra": "mean: 12.780888500003584 msec\nrounds: 6"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestIndexingPerformance::test_index_1k_bm25s",
            "value": 19.95002254018385,
            "unit": "iter/sec",
            "range": "stddev: 0.0010810675009824077",
            "extra": "mean: 50.12525664999998 msec\nrounds: 20"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestSearchPerformance::test_search_ours",
            "value": 330415.57942044316,
            "unit": "iter/sec",
            "range": "stddev: 7.100135206533844e-7",
            "extra": "mean: 3.0264916737704195 usec\nrounds: 52726"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestSearchPerformance::test_search_rank_bm25",
            "value": 8655.255687997935,
            "unit": "iter/sec",
            "range": "stddev: 0.000016277005606295796",
            "extra": "mean: 115.53673698937392 usec\nrounds: 3593"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestSearchPerformance::test_search_bm25s",
            "value": 25062.81039002538,
            "unit": "iter/sec",
            "range": "stddev: 0.000006221195282959375",
            "extra": "mean: 39.899755232477226 usec\nrounds: 5017"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestLargeSearchPerformance::test_search_1k_ours",
            "value": 340218.3436228126,
            "unit": "iter/sec",
            "range": "stddev: 5.828495013367514e-7",
            "extra": "mean: 2.9392888970991606 usec\nrounds: 58886"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestLargeSearchPerformance::test_search_1k_rank_bm25",
            "value": 2456.9026439324625,
            "unit": "iter/sec",
            "range": "stddev: 0.00002265895674963795",
            "extra": "mean: 407.01653460693205 usec\nrounds: 1257"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestLargeSearchPerformance::test_search_1k_bm25s",
            "value": 27515.897410530415,
            "unit": "iter/sec",
            "range": "stddev: 0.000006744925794883211",
            "extra": "mean: 36.34262713951306 usec\nrounds: 8703"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestCalibrationPerformance::test_calibrate_corpus",
            "value": 1050.556431326699,
            "unit": "iter/sec",
            "range": "stddev: 0.0000798436023758692",
            "extra": "mean: 951.8765200810261 usec\nrounds: 1519"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestCalibrationPerformance::test_search_raw",
            "value": 25543.6632678748,
            "unit": "iter/sec",
            "range": "stddev: 0.000003901034663740546",
            "extra": "mean: 39.14865262327734 usec\nrounds: 15286"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestCalibrationPerformance::test_search_calibrated",
            "value": 13390.58004560304,
            "unit": "iter/sec",
            "range": "stddev: 0.000005251552304697783",
            "extra": "mean: 74.67936389569338 usec\nrounds: 8071"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestRRFPerformance::test_rrf_2_lists_1000_results",
            "value": 1156.1482664180894,
            "unit": "iter/sec",
            "range": "stddev: 0.00005986075473467361",
            "extra": "mean: 864.9409673883274 usec\nrounds: 920"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestRRFPerformance::test_rrf_10_lists_100_results",
            "value": 2397.0342596413534,
            "unit": "iter/sec",
            "range": "stddev: 0.00003030789071063801",
            "extra": "mean: 417.18218918974526 usec\nrounds: 2035"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestRRFPerformance::test_rrf_overlapping_docs",
            "value": 1229.4093033417887,
            "unit": "iter/sec",
            "range": "stddev: 0.00006538521309482526",
            "extra": "mean: 813.3987576649967 usec\nrounds: 1011"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestMMRPerformance::test_mmr_100_candidates",
            "value": 250.34755538262678,
            "unit": "iter/sec",
            "range": "stddev: 0.00014548929588213244",
            "extra": "mean: 3.9944468340088943 msec\nrounds: 247"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestMMRPerformance::test_mmr_500_candidates",
            "value": 40.050196806713004,
            "unit": "iter/sec",
            "range": "stddev: 0.0016253331059585276",
            "extra": "mean: 24.96866631707501 msec\nrounds: 41"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_broad_query_ours",
            "value": 208.94393839130373,
            "unit": "iter/sec",
            "range": "stddev: 0.00018034093291377534",
            "extra": "mean: 4.785972771927133 msec\nrounds: 171"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_broad_query_rank_bm25",
            "value": 2823.0413752545655,
            "unit": "iter/sec",
            "range": "stddev: 0.00002095935696259563",
            "extra": "mean: 354.2278936346888 usec\nrounds: 1194"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_broad_query_bm25s",
            "value": 17101.699002225403,
            "unit": "iter/sec",
            "range": "stddev: 0.000007765935117484222",
            "extra": "mean: 58.473722398568256 usec\nrounds: 5987"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_selective_query_ours",
            "value": 56262.48060033068,
            "unit": "iter/sec",
            "range": "stddev: 0.000002278140625476912",
            "extra": "mean: 17.773834166745264 usec\nrounds: 12597"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_selective_query_rank_bm25",
            "value": 3001.417237294887,
            "unit": "iter/sec",
            "range": "stddev: 0.000034463525578292786",
            "extra": "mean: 333.1759368788321 usec\nrounds: 1505"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_selective_query_bm25s",
            "value": 14787.988932697486,
            "unit": "iter/sec",
            "range": "stddev: 0.00000714072824271017",
            "extra": "mean: 67.62244714620498 usec\nrounds: 6291"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_broad_query_ours",
            "value": 15.112194466553218,
            "unit": "iter/sec",
            "range": "stddev: 0.0019275524339420593",
            "extra": "mean: 66.17172656249437 msec\nrounds: 16"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_broad_query_rank_bm25",
            "value": 183.46277526254121,
            "unit": "iter/sec",
            "range": "stddev: 0.0006999512075672756",
            "extra": "mean: 5.450697006894 msec\nrounds: 145"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_broad_query_bm25s",
            "value": 8974.610212988813,
            "unit": "iter/sec",
            "range": "stddev: 0.000008805935242068354",
            "extra": "mean: 111.4254520550336 usec\nrounds: 3869"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_selective_query_ours",
            "value": 6120.123824083873,
            "unit": "iter/sec",
            "range": "stddev: 0.00000994860660148245",
            "extra": "mean: 163.3953868816847 usec\nrounds: 3156"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_selective_query_rank_bm25",
            "value": 206.37946176548007,
            "unit": "iter/sec",
            "range": "stddev: 0.00023506699247716632",
            "extra": "mean: 4.845443395604709 msec\nrounds: 182"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_selective_query_bm25s",
            "value": 2977.072873494889,
            "unit": "iter/sec",
            "range": "stddev: 0.000014791228340981366",
            "extra": "mean: 335.90041040079257 usec\nrounds: 2115"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseSmall::test_zerodep",
            "value": 67101.89218092893,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017584592468120496",
            "extra": "mean: 14.902709409500236 usec\nrounds: 15207"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseSmall::test_python_frontmatter",
            "value": 51154.932025962495,
            "unit": "iter/sec",
            "range": "stddev: 0.000004164824642644011",
            "extra": "mean: 19.548457214105444 usec\nrounds: 7631"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseMedium::test_zerodep",
            "value": 10416.422675849255,
            "unit": "iter/sec",
            "range": "stddev: 0.000006423193963760198",
            "extra": "mean: 96.00224867204419 usec\nrounds: 6965"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseMedium::test_python_frontmatter",
            "value": 12089.55706309261,
            "unit": "iter/sec",
            "range": "stddev: 0.000007668269236510406",
            "extra": "mean: 82.7160163752262 usec\nrounds: 5374"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseLarge::test_zerodep",
            "value": 2141.626326066978,
            "unit": "iter/sec",
            "range": "stddev: 0.00001525861640514786",
            "extra": "mean: 466.93486526030193 usec\nrounds: 1848"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseLarge::test_python_frontmatter",
            "value": 2896.39189658768,
            "unit": "iter/sec",
            "range": "stddev: 0.00001710373745498967",
            "extra": "mean: 345.25714602990286 usec\nrounds: 1801"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeSmall::test_zerodep",
            "value": 39476.41817901185,
            "unit": "iter/sec",
            "range": "stddev: 0.000002486571885100096",
            "extra": "mean: 25.331578854630305 usec\nrounds: 13544"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeSmall::test_python_frontmatter",
            "value": 19091.668233554006,
            "unit": "iter/sec",
            "range": "stddev: 0.00000671865606795404",
            "extra": "mean: 52.37886955538433 usec\nrounds: 4546"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeMedium::test_zerodep",
            "value": 6889.978682827886,
            "unit": "iter/sec",
            "range": "stddev: 0.000008419453140217371",
            "extra": "mean: 145.13833003465336 usec\nrounds: 4042"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeMedium::test_python_frontmatter",
            "value": 5357.829595676942,
            "unit": "iter/sec",
            "range": "stddev: 0.00001795524745561753",
            "extra": "mean: 186.64274071106468 usec\nrounds: 2449"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeLarge::test_zerodep",
            "value": 1427.4077697965604,
            "unit": "iter/sec",
            "range": "stddev: 0.000021850275921698544",
            "extra": "mean: 700.5706576352206 usec\nrounds: 1218"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeLarge::test_python_frontmatter",
            "value": 1422.7669678759225,
            "unit": "iter/sec",
            "range": "stddev: 0.00003022416914621908",
            "extra": "mean: 702.8557891619596 usec\nrounds: 1015"
          },
          {
            "name": "config/test_config_benchmark.py::TestEnvLookup::test_zerodep",
            "value": 1224526.311605149,
            "unit": "iter/sec",
            "range": "stddev: 3.6593669418285396e-7",
            "extra": "mean: 816.6423134584732 nsec\nrounds: 103328"
          },
          {
            "name": "config/test_config_benchmark.py::TestEnvLookup::test_decouple",
            "value": 636992.8660549668,
            "unit": "iter/sec",
            "range": "stddev: 4.3768091994759406e-7",
            "extra": "mean: 1.5698762942090925 usec\nrounds: 4349"
          },
          {
            "name": "config/test_config_benchmark.py::TestDotenvLookup::test_zerodep",
            "value": 1221996.2174356799,
            "unit": "iter/sec",
            "range": "stddev: 3.119392242214871e-7",
            "extra": "mean: 818.3331386233488 nsec\nrounds: 193088"
          },
          {
            "name": "config/test_config_benchmark.py::TestDotenvLookup::test_decouple",
            "value": 646063.9088582605,
            "unit": "iter/sec",
            "range": "stddev: 4.905899600564796e-7",
            "extra": "mean: 1.5478344886455953 usec\nrounds: 114983"
          },
          {
            "name": "config/test_config_benchmark.py::TestCastInt::test_zerodep",
            "value": 860601.5413191151,
            "unit": "iter/sec",
            "range": "stddev: 4.2558742647032655e-7",
            "extra": "mean: 1.16197793286219 usec\nrounds: 126024"
          },
          {
            "name": "config/test_config_benchmark.py::TestCastInt::test_decouple",
            "value": 464457.64713745203,
            "unit": "iter/sec",
            "range": "stddev: 0.000009816646528041242",
            "extra": "mean: 2.1530488434482793 usec\nrounds: 99911"
          },
          {
            "name": "config/test_config_benchmark.py::TestCastBool::test_zerodep",
            "value": 834328.2438495143,
            "unit": "iter/sec",
            "range": "stddev: 4.6448297884134135e-7",
            "extra": "mean: 1.1985690372725384 usec\nrounds: 90082"
          },
          {
            "name": "config/test_config_benchmark.py::TestCastBool::test_decouple",
            "value": 420745.61172011506,
            "unit": "iter/sec",
            "range": "stddev: 6.643316780962586e-7",
            "extra": "mean: 2.3767330475812827 usec\nrounds: 68885"
          },
          {
            "name": "config/test_config_benchmark.py::TestCsvCast::test_zerodep",
            "value": 378375.762458062,
            "unit": "iter/sec",
            "range": "stddev: 6.508528557217377e-7",
            "extra": "mean: 2.642875414386081 usec\nrounds: 57631"
          },
          {
            "name": "config/test_config_benchmark.py::TestCsvCast::test_decouple",
            "value": 84452.67279357625,
            "unit": "iter/sec",
            "range": "stddev: 0.000001979028982454752",
            "extra": "mean: 11.840951469283318 usec\nrounds: 15887"
          },
          {
            "name": "config/test_config_benchmark.py::TestNestedJsonLookup::test_zerodep",
            "value": 500743.4139959217,
            "unit": "iter/sec",
            "range": "stddev: 5.740049129061824e-7",
            "extra": "mean: 1.9970307587672924 usec\nrounds: 71297"
          },
          {
            "name": "config/test_config_benchmark.py::TestConfigInit::test_zerodep_env_only",
            "value": 1848881.2047341608,
            "unit": "iter/sec",
            "range": "stddev: 7.120126959306861e-8",
            "extra": "mean: 540.8676325117297 nsec\nrounds: 79152"
          },
          {
            "name": "config/test_config_benchmark.py::TestConfigInit::test_zerodep_with_dotenv",
            "value": 540.0611075406352,
            "unit": "iter/sec",
            "range": "stddev: 0.0003444114153457296",
            "extra": "mean: 1.8516423160961615 msec\nrounds: 348"
          },
          {
            "name": "config/test_config_benchmark.py::TestConfigInit::test_zerodep_with_json",
            "value": 18890.71837347946,
            "unit": "iter/sec",
            "range": "stddev: 0.000006177598092902577",
            "extra": "mean: 52.936049346005426 usec\nrounds: 9403"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestLRUGetSet::test_zerodep",
            "value": 1109.7643029506646,
            "unit": "iter/sec",
            "range": "stddev: 0.000020132285173834935",
            "extra": "mean: 901.0922385421653 usec\nrounds: 1287"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestLRUGetSet::test_cachetools",
            "value": 1012.8261131864856,
            "unit": "iter/sec",
            "range": "stddev: 0.00009565516939313569",
            "extra": "mean: 987.3363127001801 usec\nrounds: 1244"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestEvictionPressure::test_zerodep_lru",
            "value": 635.7461078742966,
            "unit": "iter/sec",
            "range": "stddev: 0.00005542581059983341",
            "extra": "mean: 1.572954969938606 msec\nrounds: 632"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestEvictionPressure::test_cachetools_lru",
            "value": 590.0573199073742,
            "unit": "iter/sec",
            "range": "stddev: 0.000132956091447588",
            "extra": "mean: 1.6947506051733712 msec\nrounds: 580"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestEvictionPressure::test_zerodep_lfu",
            "value": 560.1341650689513,
            "unit": "iter/sec",
            "range": "stddev: 0.00016291870789029517",
            "extra": "mean: 1.785286565901407 msec\nrounds: 698"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestEvictionPressure::test_cachetools_lfu",
            "value": 520.1527271263408,
            "unit": "iter/sec",
            "range": "stddev: 0.00003509728011941209",
            "extra": "mean: 1.922512269664806 msec\nrounds: 445"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestTTLExpiry::test_zerodep",
            "value": 298.50860101181604,
            "unit": "iter/sec",
            "range": "stddev: 0.00009352032715136016",
            "extra": "mean: 3.34998722519361 msec\nrounds: 262"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestTTLExpiry::test_cachetools",
            "value": 298.1687409590013,
            "unit": "iter/sec",
            "range": "stddev: 0.00015597067812622405",
            "extra": "mean: 3.3538056228956 msec\nrounds: 297"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestDecoratorOverhead::test_zerodep_lru",
            "value": 4683.351732136021,
            "unit": "iter/sec",
            "range": "stddev: 0.000018616550355995507",
            "extra": "mean: 213.52229283533055 usec\nrounds: 1605"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestDecoratorOverhead::test_cachetools_lru",
            "value": 4072.508610119339,
            "unit": "iter/sec",
            "range": "stddev: 0.000007557004718044189",
            "extra": "mean: 245.5488976782535 usec\nrounds: 2541"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestDecoratorOverhead::test_zerodep_ttl",
            "value": 3521.0774826035467,
            "unit": "iter/sec",
            "range": "stddev: 0.000009678715642818193",
            "extra": "mean: 284.0039746187529 usec\nrounds: 1970"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestDecoratorOverhead::test_cachetools_ttl",
            "value": 3551.8309150387636,
            "unit": "iter/sec",
            "range": "stddev: 0.000025467171713984064",
            "extra": "mean: 281.544933844095 usec\nrounds: 1829"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestKeyFunction::test_zerodep_hashkey",
            "value": 1596.620401821292,
            "unit": "iter/sec",
            "range": "stddev: 0.00008164268469499879",
            "extra": "mean: 626.3229499380585 usec\nrounds: 1618"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestKeyFunction::test_cachetools_hashkey",
            "value": 1599.404471531057,
            "unit": "iter/sec",
            "range": "stddev: 0.00004310333556196815",
            "extra": "mean: 625.2327149259081 usec\nrounds: 1568"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestKeyFunction::test_zerodep_typedkey",
            "value": 816.9724664464343,
            "unit": "iter/sec",
            "range": "stddev: 0.00010950184347359245",
            "extra": "mean: 1.2240314589176746 msec\nrounds: 645"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestKeyFunction::test_cachetools_typedkey",
            "value": 639.0525525721363,
            "unit": "iter/sec",
            "range": "stddev: 0.00006304106318851953",
            "extra": "mean: 1.5648165334370054 msec\nrounds: 628"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestMixedWorkload::test_zerodep",
            "value": 1324.0344172117334,
            "unit": "iter/sec",
            "range": "stddev: 0.00001787492480539196",
            "extra": "mean: 755.2673759839921 usec\nrounds: 1399"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestMixedWorkload::test_cachetools",
            "value": 1228.5731567990886,
            "unit": "iter/sec",
            "range": "stddev: 0.000033127754232781946",
            "extra": "mean: 813.9523433878284 usec\nrounds: 1293"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestThreadedContention::test_zerodep",
            "value": 84.39382414173295,
            "unit": "iter/sec",
            "range": "stddev: 0.003983903621647237",
            "extra": "mean: 11.849208282356972 msec\nrounds: 85"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestThreadedContention::test_cachetools",
            "value": 78.4764227088422,
            "unit": "iter/sec",
            "range": "stddev: 0.004560244915376485",
            "extra": "mean: 12.742680737501644 msec\nrounds: 80"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestSimpleCommand::test_zerodep",
            "value": 351.0932390792739,
            "unit": "iter/sec",
            "range": "stddev: 0.00014662317134004973",
            "extra": "mean: 2.8482462454203183 msec\nrounds: 273"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestSimpleCommand::test_sh",
            "value": 8.463015254443771,
            "unit": "iter/sec",
            "range": "stddev: 0.008925657885446242",
            "extra": "mean: 118.16119550002213 msec\nrounds: 8"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestSimpleCommand::test_subprocess",
            "value": 384.11038039729,
            "unit": "iter/sec",
            "range": "stddev: 0.0002567941064343254",
            "extra": "mean: 2.6034183168017693 msec\nrounds: 363"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestOutputCapture::test_zerodep",
            "value": 77.87701370307929,
            "unit": "iter/sec",
            "range": "stddev: 0.00030055512269520625",
            "extra": "mean: 12.840759454550831 msec\nrounds: 77"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestOutputCapture::test_sh",
            "value": 7.882874244346086,
            "unit": "iter/sec",
            "range": "stddev: 0.0009002112485100394",
            "extra": "mean: 126.85728187497602 msec\nrounds: 8"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestOutputCapture::test_subprocess",
            "value": 77.4869526102939,
            "unit": "iter/sec",
            "range": "stddev: 0.00029043606822610265",
            "extra": "mean: 12.905398474363968 msec\nrounds: 78"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStdinInput::test_zerodep",
            "value": 77.04919551430596,
            "unit": "iter/sec",
            "range": "stddev: 0.00020212985713727316",
            "extra": "mean: 12.978720846142084 msec\nrounds: 78"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStdinInput::test_sh",
            "value": 7.712327031941801,
            "unit": "iter/sec",
            "range": "stddev: 0.006988801677503818",
            "extra": "mean: 129.66255137500582 msec\nrounds: 8"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStdinInput::test_subprocess",
            "value": 75.4213073178579,
            "unit": "iter/sec",
            "range": "stddev: 0.00034932597987404203",
            "extra": "mean: 13.258852644725039 msec\nrounds: 76"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStreamingLines::test_zerodep",
            "value": 77.25312127326758,
            "unit": "iter/sec",
            "range": "stddev: 0.00026823792461706276",
            "extra": "mean: 12.944460800007011 msec\nrounds: 75"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStreamingLines::test_sh",
            "value": 7.935783764748393,
            "unit": "iter/sec",
            "range": "stddev: 0.000713193575394866",
            "extra": "mean: 126.01149799999689 msec\nrounds: 8"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStreamingLines::test_subprocess",
            "value": 80.45841081341878,
            "unit": "iter/sec",
            "range": "stddev: 0.00045213177929358033",
            "extra": "mean: 12.428781402592916 msec\nrounds: 77"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestEnvPassing::test_zerodep",
            "value": 78.80348324753597,
            "unit": "iter/sec",
            "range": "stddev: 0.0004095580720320412",
            "extra": "mean: 12.689794394732775 msec\nrounds: 76"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestEnvPassing::test_sh",
            "value": 7.926854341199328,
            "unit": "iter/sec",
            "range": "stddev: 0.002773165734856869",
            "extra": "mean: 126.15344712499166 msec\nrounds: 8"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestEnvPassing::test_subprocess",
            "value": 79.92171990234473,
            "unit": "iter/sec",
            "range": "stddev: 0.00031305892308712926",
            "extra": "mean: 12.512243245289097 msec\nrounds: 53"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseSmall::test_zerodep",
            "value": 68346.44218260901,
            "unit": "iter/sec",
            "range": "stddev: 0.0000024072638048032953",
            "extra": "mean: 14.631339511838604 usec\nrounds: 7284"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseSmall::test_xmltodict",
            "value": 59983.591095059004,
            "unit": "iter/sec",
            "range": "stddev: 0.000002193488348806882",
            "extra": "mean: 16.671225942695727 usec\nrounds: 13738"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseMedium::test_zerodep",
            "value": 2724.4114354384983,
            "unit": "iter/sec",
            "range": "stddev: 0.000014367939006648555",
            "extra": "mean: 367.0517554699107 usec\nrounds: 2331"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseMedium::test_xmltodict",
            "value": 2321.6607298371887,
            "unit": "iter/sec",
            "range": "stddev: 0.000018801756287776543",
            "extra": "mean: 430.72615526822784 usec\nrounds: 541"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseLarge::test_zerodep",
            "value": 197.02483588872488,
            "unit": "iter/sec",
            "range": "stddev: 0.00006836746184147457",
            "extra": "mean: 5.075502260866123 msec\nrounds: 184"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseLarge::test_xmltodict",
            "value": 178.8245455070417,
            "unit": "iter/sec",
            "range": "stddev: 0.00009717498030219661",
            "extra": "mean: 5.59207348837144 msec\nrounds: 172"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseSmall::test_zerodep",
            "value": 68367.54856576843,
            "unit": "iter/sec",
            "range": "stddev: 0.000003429339660327224",
            "extra": "mean: 14.626822534641809 usec\nrounds: 8520"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseSmall::test_xmltodict",
            "value": 53103.24873734634,
            "unit": "iter/sec",
            "range": "stddev: 0.000002339977319737931",
            "extra": "mean: 18.831239590370338 usec\nrounds: 7613"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseMedium::test_zerodep",
            "value": 3796.4265369022964,
            "unit": "iter/sec",
            "range": "stddev: 0.00001026076149288388",
            "extra": "mean: 263.405597416341 usec\nrounds: 2941"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseMedium::test_xmltodict",
            "value": 2274.6508260969113,
            "unit": "iter/sec",
            "range": "stddev: 0.00002356253521735845",
            "extra": "mean: 439.62791498680554 usec\nrounds: 2035"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseLarge::test_zerodep",
            "value": 256.5451731439624,
            "unit": "iter/sec",
            "range": "stddev: 0.00018969286772948127",
            "extra": "mean: 3.897948995668073 msec\nrounds: 231"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseLarge::test_xmltodict",
            "value": 158.73332348623532,
            "unit": "iter/sec",
            "range": "stddev: 0.00010715591059450709",
            "extra": "mean: 6.299874393335662 msec\nrounds: 150"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestExtractTags::test_extract_all",
            "value": 1350.5107924899005,
            "unit": "iter/sec",
            "range": "stddev: 0.000024260716796826757",
            "extra": "mean: 740.4605765173685 usec\nrounds: 758"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestExtractTags::test_extract_filtered",
            "value": 2273.81904566103,
            "unit": "iter/sec",
            "range": "stddev: 0.000014172552181664038",
            "extra": "mean: 439.7887342478857 usec\nrounds: 1968"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestExtractTags::test_extract_first_only",
            "value": 103714.51485448061,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016477779178212825",
            "extra": "mean: 9.641851976100707 usec\nrounds: 36886"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchSuccess::test_zerodep",
            "value": 134817.40025754084,
            "unit": "iter/sec",
            "range": "stddev: 0.000001451065285002907",
            "extra": "mean: 7.417440167884163 usec\nrounds: 10471"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchSuccess::test_jsonrpcserver",
            "value": 7352.621405026985,
            "unit": "iter/sec",
            "range": "stddev: 0.000013573792842523827",
            "extra": "mean: 136.00591474984697 usec\nrounds: 1173"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchError::test_zerodep",
            "value": 107591.11209697764,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016678510613647019",
            "extra": "mean: 9.294448031159362 usec\nrounds: 15461"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchError::test_jsonrpcserver",
            "value": 7581.725384134023,
            "unit": "iter/sec",
            "range": "stddev: 0.000016983789600588157",
            "extra": "mean: 131.89609875512775 usec\nrounds: 2896"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchNotFound::test_zerodep",
            "value": 129504.17822639011,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015045865275682821",
            "extra": "mean: 7.721758584899633 usec\nrounds: 28014"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchNotFound::test_jsonrpcserver",
            "value": 9981.726686741737,
            "unit": "iter/sec",
            "range": "stddev: 0.000009748822051491344",
            "extra": "mean: 100.18306765784857 usec\nrounds: 3961"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchBatch::test_zerodep",
            "value": 7088.0211553119625,
            "unit": "iter/sec",
            "range": "stddev: 0.000008104358329443453",
            "extra": "mean: 141.08310035877528 usec\nrounds: 4753"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchBatch::test_jsonrpcserver",
            "value": 377.65975410989154,
            "unit": "iter/sec",
            "range": "stddev: 0.00012738735988166312",
            "extra": "mean: 2.6478860644203555 msec\nrounds: 326"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestSerializeToDict::test_request_to_dict",
            "value": 1832006.9693464788,
            "unit": "iter/sec",
            "range": "stddev: 2.444940974839207e-7",
            "extra": "mean: 545.8494518482777 nsec\nrounds: 141383"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestSerializeToDict::test_response_to_dict",
            "value": 3352701.9972912553,
            "unit": "iter/sec",
            "range": "stddev: 4.483165310825044e-8",
            "extra": "mean: 298.2668906475818 nsec\nrounds: 164150"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDeserializeFromDict::test_request_from_dict",
            "value": 1034425.8450889018,
            "unit": "iter/sec",
            "range": "stddev: 3.6165179945584547e-7",
            "extra": "mean: 966.7198521263329 nsec\nrounds: 160979"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDeserializeFromDict::test_response_from_dict",
            "value": 1118769.0920049944,
            "unit": "iter/sec",
            "range": "stddev: 4.768935439916492e-7",
            "extra": "mean: 893.8394948039338 nsec\nrounds: 176960"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestJsonRoundTrip::test_json_round_trip",
            "value": 138741.943536662,
            "unit": "iter/sec",
            "range": "stddev: 0.000005550163100952324",
            "extra": "mean: 7.207625715115877 usec\nrounds: 26413"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestIdGeneration::test_next_id",
            "value": 4732983.184508572,
            "unit": "iter/sec",
            "range": "stddev: 2.0867879156503966e-7",
            "extra": "mean: 211.2832353330726 nsec\nrounds: 160206"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeSmall::test_zerodep",
            "value": 255760.3489765007,
            "unit": "iter/sec",
            "range": "stddev: 7.956196279365183e-7",
            "extra": "mean: 3.909910210874322 usec\nrounds: 17530"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeSmall::test_a2a_protocol",
            "value": 200361.66574341027,
            "unit": "iter/sec",
            "range": "stddev: 0.00003670159656097164",
            "extra": "mean: 4.990974677165206 usec\nrounds: 16981"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeMedium::test_zerodep",
            "value": 11929.181098303052,
            "unit": "iter/sec",
            "range": "stddev: 0.0000061444096611010224",
            "extra": "mean: 83.82805087452749 usec\nrounds: 5307"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeMedium::test_a2a_protocol",
            "value": 9543.328775493623,
            "unit": "iter/sec",
            "range": "stddev: 0.000006458315252821469",
            "extra": "mean: 104.78524040457526 usec\nrounds: 5029"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeLarge::test_zerodep",
            "value": 643.2520210950369,
            "unit": "iter/sec",
            "range": "stddev: 0.0002339437373821678",
            "extra": "mean: 1.554600634285851 msec\nrounds: 525"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeLarge::test_a2a_protocol",
            "value": 513.278948838724,
            "unit": "iter/sec",
            "range": "stddev: 0.00004500054957444416",
            "extra": "mean: 1.9482583539856169 msec\nrounds: 452"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeSmall::test_zerodep",
            "value": 537285.9341356722,
            "unit": "iter/sec",
            "range": "stddev: 4.82513430049875e-7",
            "extra": "mean: 1.861206364184263 usec\nrounds: 47237"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeSmall::test_a2a_protocol",
            "value": 898633.656546552,
            "unit": "iter/sec",
            "range": "stddev: 4.1787909130581057e-7",
            "extra": "mean: 1.1128005196722752 usec\nrounds: 51133"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeMedium::test_zerodep",
            "value": 25300.571231420254,
            "unit": "iter/sec",
            "range": "stddev: 0.00000303756151931652",
            "extra": "mean: 39.52479929615664 usec\nrounds: 10239"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeMedium::test_a2a_protocol",
            "value": 28536.737804141205,
            "unit": "iter/sec",
            "range": "stddev: 0.000007116581804039122",
            "extra": "mean: 35.042547850542384 usec\nrounds: 13396"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeLarge::test_zerodep",
            "value": 1462.2102008888523,
            "unit": "iter/sec",
            "range": "stddev: 0.000048478467008603906",
            "extra": "mean: 683.8962000074389 usec\nrounds: 635"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeLarge::test_a2a_protocol",
            "value": 1775.9731274284056,
            "unit": "iter/sec",
            "range": "stddev: 0.00001723506650733892",
            "extra": "mean: 563.0715828724232 usec\nrounds: 1448"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripSmall::test_zerodep",
            "value": 91068.74556384419,
            "unit": "iter/sec",
            "range": "stddev: 0.0000022058264752890438",
            "extra": "mean: 10.980715653966541 usec\nrounds: 16930"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripSmall::test_a2a_protocol",
            "value": 83096.31198431809,
            "unit": "iter/sec",
            "range": "stddev: 0.00000218977774409106",
            "extra": "mean: 12.034228428678274 usec\nrounds: 12945"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripMedium::test_zerodep",
            "value": 5847.2076142029155,
            "unit": "iter/sec",
            "range": "stddev: 0.000012212227164272984",
            "extra": "mean: 171.02180493317732 usec\nrounds: 3363"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripMedium::test_a2a_protocol",
            "value": 5840.466216461348,
            "unit": "iter/sec",
            "range": "stddev: 0.000017335440920327484",
            "extra": "mean: 171.21920801142568 usec\nrounds: 4120"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripLarge::test_zerodep",
            "value": 340.2552344396787,
            "unit": "iter/sec",
            "range": "stddev: 0.00007799829139197879",
            "extra": "mean: 2.9389702164222915 msec\nrounds: 268"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripLarge::test_a2a_protocol",
            "value": 327.14339172255274,
            "unit": "iter/sec",
            "range": "stddev: 0.00011356377098153442",
            "extra": "mean: 3.05676356393618 msec\nrounds: 305"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeSmall::test_zerodep",
            "value": 254818.29914338904,
            "unit": "iter/sec",
            "range": "stddev: 8.304081199898205e-7",
            "extra": "mean: 3.9243649430266743 usec\nrounds: 38258"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeSmall::test_acp_ref",
            "value": 804754.691379698,
            "unit": "iter/sec",
            "range": "stddev: 3.3403668870613806e-7",
            "extra": "mean: 1.2426146883164695 usec\nrounds: 19322"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeMedium::test_zerodep",
            "value": 15953.279371167208,
            "unit": "iter/sec",
            "range": "stddev: 0.000004858574185641831",
            "extra": "mean: 62.683036931411536 usec\nrounds: 6309"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeMedium::test_acp_ref",
            "value": 67877.13951565462,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016170384361419793",
            "extra": "mean: 14.732500620026398 usec\nrounds: 8082"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeLarge::test_zerodep",
            "value": 1919.346021781385,
            "unit": "iter/sec",
            "range": "stddev: 0.000025933426243714956",
            "extra": "mean: 521.0107967253759 usec\nrounds: 1343"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeLarge::test_acp_ref",
            "value": 13146.645672641871,
            "unit": "iter/sec",
            "range": "stddev: 0.000005145244064804976",
            "extra": "mean: 76.06503019100887 usec\nrounds: 5697"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeSmall::test_zerodep",
            "value": 568844.7986797602,
            "unit": "iter/sec",
            "range": "stddev: 6.599522732869313e-7",
            "extra": "mean: 1.7579487451074773 usec\nrounds: 20193"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeSmall::test_acp_ref",
            "value": 607701.1887725338,
            "unit": "iter/sec",
            "range": "stddev: 5.55290907499426e-7",
            "extra": "mean: 1.6455455715330285 usec\nrounds: 28691"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeMedium::test_zerodep",
            "value": 169299.19367832172,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011296473690073073",
            "extra": "mean: 5.906702673965818 usec\nrounds: 17284"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeMedium::test_acp_ref",
            "value": 25934.580130517195,
            "unit": "iter/sec",
            "range": "stddev: 0.000003892672333433224",
            "extra": "mean: 38.55855753081196 usec\nrounds: 4502"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeLarge::test_zerodep",
            "value": 6513.802143956344,
            "unit": "iter/sec",
            "range": "stddev: 0.000007400546443751288",
            "extra": "mean: 153.5201680830639 usec\nrounds: 5069"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeLarge::test_acp_ref",
            "value": 5665.0507350413445,
            "unit": "iter/sec",
            "range": "stddev: 0.000008868011724092338",
            "extra": "mean: 176.5209257199533 usec\nrounds: 2935"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripSmall::test_zerodep",
            "value": 97468.04960548428,
            "unit": "iter/sec",
            "range": "stddev: 0.000001799682924029145",
            "extra": "mean: 10.259772346401117 usec\nrounds: 19824"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripSmall::test_acp_ref",
            "value": 144820.75269813897,
            "unit": "iter/sec",
            "range": "stddev: 0.000001499195782446491",
            "extra": "mean: 6.905087712700796 usec\nrounds: 12256"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripMedium::test_zerodep",
            "value": 11010.589563836655,
            "unit": "iter/sec",
            "range": "stddev: 0.000007538915464261357",
            "extra": "mean: 90.82165802314665 usec\nrounds: 5939"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripMedium::test_acp_ref",
            "value": 14982.738740752455,
            "unit": "iter/sec",
            "range": "stddev: 0.000007145874396514942",
            "extra": "mean: 66.74347175793966 usec\nrounds: 4780"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripLarge::test_zerodep",
            "value": 1063.8398187267874,
            "unit": "iter/sec",
            "range": "stddev: 0.00008321823279648767",
            "extra": "mean: 939.9911362565923 usec\nrounds: 844"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripLarge::test_acp_ref",
            "value": 2016.0927287201744,
            "unit": "iter/sec",
            "range": "stddev: 0.000029406945558976027",
            "extra": "mean: 496.00893141200163 usec\nrounds: 729"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_parse_zerodep",
            "value": 396837.2427821819,
            "unit": "iter/sec",
            "range": "stddev: 6.251923955315449e-7",
            "extra": "mean: 2.519924775681614 usec\nrounds: 18797"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_parse_reference",
            "value": 196213.18534349723,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011344305158398706",
            "extra": "mean: 5.096497456322149 usec\nrounds: 14152"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_list_parse_zerodep",
            "value": 8230.03960984943,
            "unit": "iter/sec",
            "range": "stddev: 0.000005685766240625064",
            "extra": "mean: 121.50609807554684 usec\nrounds: 1509"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_list_parse_reference",
            "value": 4309.892579623858,
            "unit": "iter/sec",
            "range": "stddev: 0.000009694592121877025",
            "extra": "mean: 232.02434434857165 usec\nrounds: 2027"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_call_result_parse_zerodep",
            "value": 96515.19891741,
            "unit": "iter/sec",
            "range": "stddev: 0.000001459759017724406",
            "extra": "mean: 10.361062415213175 usec\nrounds: 19210"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_call_result_parse_reference",
            "value": 74063.77130053838,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015055523581534432",
            "extra": "mean: 13.501877941674984 usec\nrounds: 11257"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_initialize_parse_zerodep",
            "value": 148464.91419455083,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011098051331704605",
            "extra": "mean: 6.735598140646104 usec\nrounds: 17959"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_initialize_parse_reference",
            "value": 184526.09693099334,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017235383815359708",
            "extra": "mean: 5.419287659750193 usec\nrounds: 17180"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_round_trip_zerodep",
            "value": 303762.882646593,
            "unit": "iter/sec",
            "range": "stddev: 6.51494814509992e-7",
            "extra": "mean: 3.2920414478796953 usec\nrounds: 49001"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_round_trip_reference",
            "value": 92180.34753930102,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016569176868052022",
            "extra": "mean: 10.848299303424202 usec\nrounds: 11774"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_json_serialize_zerodep",
            "value": 146315.43556839804,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011571945698265068",
            "extra": "mean: 6.834548905351344 usec\nrounds: 32716"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_round_trip_zerodep",
            "value": 4489.022120162341,
            "unit": "iter/sec",
            "range": "stddev: 0.000022872285671355807",
            "extra": "mean: 222.7656654906027 usec\nrounds: 2550"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_transport_ping_zerodep",
            "value": 5297.567626407787,
            "unit": "iter/sec",
            "range": "stddev: 0.00002486832799743413",
            "extra": "mean: 188.7658771952454 usec\nrounds: 57"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_throughput_zerodep",
            "value": 1601.033990556617,
            "unit": "iter/sec",
            "range": "stddev: 0.00006895905418968849",
            "extra": "mean: 624.5963582898943 usec\nrounds: 1122"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_round_trip_sdk",
            "value": 2301.7572088744755,
            "unit": "iter/sec",
            "range": "stddev: 0.00003236142116858065",
            "extra": "mean: 434.4506866947035 usec\nrounds: 1165"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_start_initialize_shutdown_zerodep",
            "value": 43.41415326578757,
            "unit": "iter/sec",
            "range": "stddev: 0.00026424003489792456",
            "extra": "mean: 23.033962999988944 msec\nrounds: 5"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_start_initialize_shutdown_sdk",
            "value": 31.088672716496294,
            "unit": "iter/sec",
            "range": "stddev: 0.0008069073633643239",
            "extra": "mean: 32.16605640000125 msec\nrounds: 5"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_tools_list_encode_parse_zerodep",
            "value": 2070.370442775196,
            "unit": "iter/sec",
            "range": "stddev: 0.000020426701186686365",
            "extra": "mean: 483.0053498346728 usec\nrounds: 1495"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_tools_list_encode_parse_sdk",
            "value": 1025.8963283228727,
            "unit": "iter/sec",
            "range": "stddev: 0.00015809402302665508",
            "extra": "mean: 974.7573632852279 usec\nrounds: 768"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteSmall::test_zerodep_json",
            "value": 2412.0221051723806,
            "unit": "iter/sec",
            "range": "stddev: 0.00003087222293324124",
            "extra": "mean: 414.58989859818587 usec\nrounds: 1499"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteSmall::test_zerodep_sqlite",
            "value": 193.30399593010688,
            "unit": "iter/sec",
            "range": "stddev: 0.0020447794085055987",
            "extra": "mean: 5.173198801133791 msec\nrounds: 176"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteSmall::test_zerodep_sqlite_batched",
            "value": 312.4513939320112,
            "unit": "iter/sec",
            "range": "stddev: 0.0007882464688434336",
            "extra": "mean: 3.200497803564282 msec\nrounds: 168"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteSmall::test_shelve",
            "value": 2570.7913298504886,
            "unit": "iter/sec",
            "range": "stddev: 0.000020722636963221547",
            "extra": "mean: 388.98528573229544 usec\nrounds: 14"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteLarge::test_zerodep_json",
            "value": 72.42254831021383,
            "unit": "iter/sec",
            "range": "stddev: 0.0005761913714758873",
            "extra": "mean: 13.807854367628886 msec\nrounds: 68"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteLarge::test_zerodep_sqlite",
            "value": 12.689886495382074,
            "unit": "iter/sec",
            "range": "stddev: 0.0027231515885345415",
            "extra": "mean: 78.80291130767056 msec\nrounds: 13"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteLarge::test_zerodep_sqlite_batched",
            "value": 8.12684605475459,
            "unit": "iter/sec",
            "range": "stddev: 0.6552916166013922",
            "extra": "mean: 123.04896552272608 msec\nrounds: 44"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteLarge::test_shelve",
            "value": 87.46282608463238,
            "unit": "iter/sec",
            "range": "stddev: 0.002208288106710173",
            "extra": "mean: 11.43342886076379 msec\nrounds: 79"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestReadSmall::test_zerodep_json",
            "value": 2009.5644174550484,
            "unit": "iter/sec",
            "range": "stddev: 0.00020305530823583218",
            "extra": "mean: 497.62027597324766 usec\nrounds: 2243"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestReadSmall::test_zerodep_sqlite",
            "value": 1138.5616389874783,
            "unit": "iter/sec",
            "range": "stddev: 0.0007979628379355673",
            "extra": "mean: 878.3011527503236 usec\nrounds: 1054"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestReadSmall::test_shelve",
            "value": 5178.396091323599,
            "unit": "iter/sec",
            "range": "stddev: 0.0003595873790761372",
            "extra": "mean: 193.1099866376579 usec\nrounds: 3592"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestIterateSmall::test_zerodep_json",
            "value": 2009.1423729414914,
            "unit": "iter/sec",
            "range": "stddev: 0.00016988430817946665",
            "extra": "mean: 497.7248070956498 usec\nrounds: 1944"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestIterateSmall::test_zerodep_sqlite",
            "value": 1078.973551888214,
            "unit": "iter/sec",
            "range": "stddev: 0.0007745608989359836",
            "extra": "mean: 926.8067769131046 usec\nrounds: 1031"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestIterateSmall::test_shelve",
            "value": 4697.155921714003,
            "unit": "iter/sec",
            "range": "stddev: 0.0004203416947505371",
            "extra": "mean: 212.89478498620878 usec\nrounds: 3823"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_encode_small",
            "value": 512877.7232468711,
            "unit": "iter/sec",
            "range": "stddev: 4.412620439769121e-7",
            "extra": "mean: 1.9497824816201952 usec\nrounds: 37468"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_encode_medium",
            "value": 55854.879858989385,
            "unit": "iter/sec",
            "range": "stddev: 0.0000019125364586734156",
            "extra": "mean: 17.90353864379601 usec\nrounds: 20197"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_encode_large",
            "value": 8089.672132756632,
            "unit": "iter/sec",
            "range": "stddev: 0.000008706533673863708",
            "extra": "mean: 123.61440409319044 usec\nrounds: 5667"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_decode_small",
            "value": 200075.51729419833,
            "unit": "iter/sec",
            "range": "stddev: 9.080285382963635e-7",
            "extra": "mean: 4.998112780233693 usec\nrounds: 19303"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_decode_medium",
            "value": 21712.322191875377,
            "unit": "iter/sec",
            "range": "stddev: 0.000003984215851749516",
            "extra": "mean: 46.05679628198379 usec\nrounds: 12861"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_decode_large",
            "value": 2564.846890459874,
            "unit": "iter/sec",
            "range": "stddev: 0.0000234969174006456",
            "extra": "mean: 389.8868208155307 usec\nrounds: 759"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_roundtrip_small",
            "value": 138505.830899299,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011353206538447386",
            "extra": "mean: 7.219912645605891 usec\nrounds: 31309"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_roundtrip_medium",
            "value": 15186.073629732864,
            "unit": "iter/sec",
            "range": "stddev: 0.000004663667531005153",
            "extra": "mean: 65.84980584066815 usec\nrounds: 8081"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_roundtrip_large",
            "value": 1919.41655734167,
            "unit": "iter/sec",
            "range": "stddev: 0.000028949093792857358",
            "extra": "mean: 520.9916503924336 usec\nrounds: 1639"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_to_dict_large",
            "value": 9442.778759461273,
            "unit": "iter/sec",
            "range": "stddev: 0.000005656778319434183",
            "extra": "mean: 105.90103035063078 usec\nrounds: 6886"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_from_dict_large",
            "value": 5997.809581465264,
            "unit": "iter/sec",
            "range": "stddev: 0.000007716960448989354",
            "extra": "mean: 166.72753384673143 usec\nrounds: 4698"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_zerodep_small",
            "value": 502440.95193002035,
            "unit": "iter/sec",
            "range": "stddev: 5.556624910588006e-7",
            "extra": "mean: 1.9902836266803334 usec\nrounds: 59134"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_google_small",
            "value": 5696769.5544701675,
            "unit": "iter/sec",
            "range": "stddev: 2.7448424819992153e-8",
            "extra": "mean: 175.53808179151554 nsec\nrounds: 193424"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_zerodep_medium",
            "value": 56986.626213547774,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017877347992458142",
            "extra": "mean: 17.547976892905865 usec\nrounds: 20816"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_google_medium",
            "value": 3138005.1990769603,
            "unit": "iter/sec",
            "range": "stddev: 4.5021751800637897e-8",
            "extra": "mean: 318.6737868675771 nsec\nrounds: 151241"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_zerodep_large",
            "value": 8065.587926525234,
            "unit": "iter/sec",
            "range": "stddev: 0.000007200538633499297",
            "extra": "mean: 123.98352223169101 usec\nrounds: 5645"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_google_large",
            "value": 414635.82774529076,
            "unit": "iter/sec",
            "range": "stddev: 4.859332860762214e-7",
            "extra": "mean: 2.4117549258533835 usec\nrounds: 141965"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_zerodep_small",
            "value": 196943.79492255978,
            "unit": "iter/sec",
            "range": "stddev: 0.00000126682830776459",
            "extra": "mean: 5.077590793826277 usec\nrounds: 45515"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_google_small",
            "value": 1296534.9493342338,
            "unit": "iter/sec",
            "range": "stddev: 0.000022886457140925975",
            "extra": "mean: 771.2865746607883 nsec\nrounds: 138812"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_zerodep_medium",
            "value": 22128.33518007664,
            "unit": "iter/sec",
            "range": "stddev: 0.0000035232853339210817",
            "extra": "mean: 45.19092791491857 usec\nrounds: 14164"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_google_medium",
            "value": 770042.4335043861,
            "unit": "iter/sec",
            "range": "stddev: 0.000001911714405701725",
            "extra": "mean: 1.2986297332331413 usec\nrounds: 104954"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_zerodep_large",
            "value": 2627.514984754902,
            "unit": "iter/sec",
            "range": "stddev: 0.00001483474616312434",
            "extra": "mean: 380.5877438576364 usec\nrounds: 2237"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_google_large",
            "value": 220641.7911164781,
            "unit": "iter/sec",
            "range": "stddev: 0.000013757588795100553",
            "extra": "mean: 4.532232968830887 usec\nrounds: 80045"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_zerodep_small",
            "value": 139889.96951405326,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013140179092973281",
            "extra": "mean: 7.148475358696398 usec\nrounds: 25282"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_google_small",
            "value": 992973.6165707358,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014305865993562027",
            "extra": "mean: 1.0070761028410098 usec\nrounds: 97381"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_zerodep_medium",
            "value": 15188.656856711668,
            "unit": "iter/sec",
            "range": "stddev: 0.000004904292196905113",
            "extra": "mean: 65.83860636486189 usec\nrounds: 8452"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_google_medium",
            "value": 518488.7005989942,
            "unit": "iter/sec",
            "range": "stddev: 0.00006202122615406044",
            "extra": "mean: 1.9286823393542238 usec\nrounds: 80756"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_zerodep_large",
            "value": 1912.317332730502,
            "unit": "iter/sec",
            "range": "stddev: 0.000019850593633290912",
            "extra": "mean: 522.925762834639 usec\nrounds: 156"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_google_large",
            "value": 144022.27532002033,
            "unit": "iter/sec",
            "range": "stddev: 0.0000030289586441897015",
            "extra": "mean: 6.943370376408652 usec\nrounds: 53065"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[10items]",
            "value": 185188.4089238732,
            "unit": "iter/sec",
            "range": "stddev: 9.097438653095134e-7",
            "extra": "mean: 5.399905997416271 usec\nrounds: 25712"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[50items]",
            "value": 97016.16604179064,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015156787215035242",
            "extra": "mean: 10.307560490168624 usec\nrounds: 40263"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[100items]",
            "value": 61146.279034746505,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017445377259785767",
            "extra": "mean: 16.354224914188936 usec\nrounds: 33813"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[500items]",
            "value": 11595.977377202142,
            "unit": "iter/sec",
            "range": "stddev: 0.000004665930088160571",
            "extra": "mean: 86.236801562412 usec\nrounds: 7423"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[1Kitems]",
            "value": 5693.716986967345,
            "unit": "iter/sec",
            "range": "stddev: 0.000011727643523830296",
            "extra": "mean: 175.63219286960586 usec\nrounds: 3956"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[5Kitems]",
            "value": 1125.846197668775,
            "unit": "iter/sec",
            "range": "stddev: 0.000024751000918226162",
            "extra": "mean: 888.2207907888685 usec\nrounds: 999"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[10Kitems]",
            "value": 556.6291881631163,
            "unit": "iter/sec",
            "range": "stddev: 0.0002156599973192455",
            "extra": "mean: 1.7965281398555712 msec\nrounds: 522"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[50Kitems]",
            "value": 80.76715002805045,
            "unit": "iter/sec",
            "range": "stddev: 0.0010692684614441457",
            "extra": "mean: 12.381271341785611 msec\nrounds: 79"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[10items]",
            "value": 86229.93826002051,
            "unit": "iter/sec",
            "range": "stddev: 0.0000020301628327091406",
            "extra": "mean: 11.596900336221603 usec\nrounds: 23208"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[50items]",
            "value": 40431.615161549875,
            "unit": "iter/sec",
            "range": "stddev: 0.0000029362856570048833",
            "extra": "mean: 24.733120257609485 usec\nrounds: 23749"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[100items]",
            "value": 23664.56701748257,
            "unit": "iter/sec",
            "range": "stddev: 0.000004952028325242425",
            "extra": "mean: 42.257270089126685 usec\nrounds: 16439"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[500items]",
            "value": 4066.195017764107,
            "unit": "iter/sec",
            "range": "stddev: 0.00001907075366587197",
            "extra": "mean: 245.93016213715038 usec\nrounds: 3534"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[1Kitems]",
            "value": 1923.5974256798997,
            "unit": "iter/sec",
            "range": "stddev: 0.00005819954151157689",
            "extra": "mean: 519.8592941797829 usec\nrounds: 1822"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[5Kitems]",
            "value": 374.0743305165315,
            "unit": "iter/sec",
            "range": "stddev: 0.0003440960501022808",
            "extra": "mean: 2.673265494104271 msec\nrounds: 85"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[10Kitems]",
            "value": 188.13600463201936,
            "unit": "iter/sec",
            "range": "stddev: 0.00009964608770569771",
            "extra": "mean: 5.315303691900595 msec\nrounds: 185"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[50Kitems]",
            "value": 30.757433499941474,
            "unit": "iter/sec",
            "range": "stddev: 0.00024243465696265613",
            "extra": "mean: 32.51246564515543 msec\nrounds: 31"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[10items]",
            "value": 53995.56535276056,
            "unit": "iter/sec",
            "range": "stddev: 0.0000021467348195761327",
            "extra": "mean: 18.52003944151451 usec\nrounds: 15618"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[50items]",
            "value": 26549.910559140404,
            "unit": "iter/sec",
            "range": "stddev: 0.000004822732278992074",
            "extra": "mean: 37.664910311938044 usec\nrounds: 16089"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[100items]",
            "value": 16094.701975221187,
            "unit": "iter/sec",
            "range": "stddev: 0.00000946194621850589",
            "extra": "mean: 62.132247092214776 usec\nrounds: 11429"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[500items]",
            "value": 2864.3797994676715,
            "unit": "iter/sec",
            "range": "stddev: 0.000030199409006286755",
            "extra": "mean: 349.11571439857386 usec\nrounds: 2549"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[1Kitems]",
            "value": 1399.7081045460782,
            "unit": "iter/sec",
            "range": "stddev: 0.000059551170133358945",
            "extra": "mean: 714.4346715948304 usec\nrounds: 1218"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[5Kitems]",
            "value": 273.96549163994064,
            "unit": "iter/sec",
            "range": "stddev: 0.0004704424268926513",
            "extra": "mean: 3.6500947400859185 msec\nrounds: 277"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[10Kitems]",
            "value": 136.5250195227608,
            "unit": "iter/sec",
            "range": "stddev: 0.0004848780391229039",
            "extra": "mean: 7.324664764712117 msec\nrounds: 136"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[50Kitems]",
            "value": 22.18855286193977,
            "unit": "iter/sec",
            "range": "stddev: 0.0003357086651038886",
            "extra": "mean: 45.06828391297701 msec\nrounds: 23"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[10items]",
            "value": 4582344.37203263,
            "unit": "iter/sec",
            "range": "stddev: 4.417080960519927e-8",
            "extra": "mean: 218.22890616935916 nsec\nrounds: 198020"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[50items]",
            "value": 4068165.84050332,
            "unit": "iter/sec",
            "range": "stddev: 4.564194874698524e-8",
            "extra": "mean: 245.8110212823277 nsec\nrounds: 199641"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[100items]",
            "value": 3394844.282369116,
            "unit": "iter/sec",
            "range": "stddev: 5.157469975706922e-8",
            "extra": "mean: 294.5643207240548 nsec\nrounds: 197239"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[500items]",
            "value": 306527.5119430232,
            "unit": "iter/sec",
            "range": "stddev: 6.374083856815235e-7",
            "extra": "mean: 3.262349906738154 usec\nrounds: 165810"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[1Kitems]",
            "value": 143408.2129826199,
            "unit": "iter/sec",
            "range": "stddev: 8.975109319918819e-7",
            "extra": "mean: 6.973101325244135 usec\nrounds: 91576"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[5Kitems]",
            "value": 27394.769081797225,
            "unit": "iter/sec",
            "range": "stddev: 0.0000024548158588247754",
            "extra": "mean: 36.5033191925849 usec\nrounds: 24186"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[10Kitems]",
            "value": 13650.044910413906,
            "unit": "iter/sec",
            "range": "stddev: 0.000003875789438300799",
            "extra": "mean: 73.25983222495327 usec\nrounds: 12940"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[50Kitems]",
            "value": 2486.5752389213726,
            "unit": "iter/sec",
            "range": "stddev: 0.000011327160018431397",
            "extra": "mean: 402.1595583947745 usec\nrounds: 1995"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[10items]",
            "value": 1238602.5326893688,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014543564837250462",
            "extra": "mean: 807.3615010528899 nsec\nrounds: 166362"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[50items]",
            "value": 1141575.9861557053,
            "unit": "iter/sec",
            "range": "stddev: 5.306365759581231e-7",
            "extra": "mean: 875.9819864182085 nsec\nrounds: 186220"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[100items]",
            "value": 915234.1567554871,
            "unit": "iter/sec",
            "range": "stddev: 0.000002481142585551949",
            "extra": "mean: 1.0926165644265382 usec\nrounds: 179180"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[500items]",
            "value": 261903.75130773892,
            "unit": "iter/sec",
            "range": "stddev: 0.000002459928277290354",
            "extra": "mean: 3.818196551239896 usec\nrounds: 125850"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[1Kitems]",
            "value": 151161.46588206434,
            "unit": "iter/sec",
            "range": "stddev: 0.0000030609588377433947",
            "extra": "mean: 6.6154425942137705 usec\nrounds: 93458"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[5Kitems]",
            "value": 32508.04114548493,
            "unit": "iter/sec",
            "range": "stddev: 0.000025322216885461023",
            "extra": "mean: 30.761619733549857 usec\nrounds: 25469"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[10Kitems]",
            "value": 16012.928212698933,
            "unit": "iter/sec",
            "range": "stddev: 0.00004510927791337732",
            "extra": "mean: 62.449539941542824 usec\nrounds: 11329"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[50Kitems]",
            "value": 3021.9219712879776,
            "unit": "iter/sec",
            "range": "stddev: 0.000014910354803442646",
            "extra": "mean: 330.915228619814 usec\nrounds: 2935"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParseSimple::test_zerodep",
            "value": 71141.77379415202,
            "unit": "iter/sec",
            "range": "stddev: 0.0001082525004647661",
            "extra": "mean: 14.056438948141631 usec\nrounds: 22440"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParseSimple::test_packaging",
            "value": 174730.4409817478,
            "unit": "iter/sec",
            "range": "stddev: 9.57125660016247e-7",
            "extra": "mean: 5.723101220264528 usec\nrounds: 52618"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParsePrerelease::test_zerodep",
            "value": 49399.07054719006,
            "unit": "iter/sec",
            "range": "stddev: 0.000002458303440524602",
            "extra": "mean: 20.243295854012427 usec\nrounds: 18668"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParsePrerelease::test_packaging",
            "value": 49471.10311334447,
            "unit": "iter/sec",
            "range": "stddev: 0.000002146128306532709",
            "extra": "mean: 20.213820534967155 usec\nrounds: 20890"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParseComplex::test_zerodep",
            "value": 44104.320166918515,
            "unit": "iter/sec",
            "range": "stddev: 0.000002746461991163582",
            "extra": "mean: 22.673515796533547 usec\nrounds: 13800"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParseComplex::test_packaging",
            "value": 45717.0881326311,
            "unit": "iter/sec",
            "range": "stddev: 0.0000024777927949589655",
            "extra": "mean: 21.87365908123616 usec\nrounds: 15734"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestSort::test_zerodep",
            "value": 589369.4560114325,
            "unit": "iter/sec",
            "range": "stddev: 3.764091758860651e-7",
            "extra": "mean: 1.6967285796714282 usec\nrounds: 93906"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestSort::test_packaging",
            "value": 546155.8076196602,
            "unit": "iter/sec",
            "range": "stddev: 3.8710879639665854e-7",
            "extra": "mean: 1.8309793396839504 usec\nrounds: 33349"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestCompare::test_zerodep",
            "value": 306647.7486780406,
            "unit": "iter/sec",
            "range": "stddev: 5.722181343632998e-7",
            "extra": "mean: 3.2610707377145376 usec\nrounds: 78162"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestCompare::test_packaging",
            "value": 274529.1805189086,
            "unit": "iter/sec",
            "range": "stddev: 7.573763563445489e-7",
            "extra": "mean: 3.6426000256505464 usec\nrounds: 47193"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestPropertyAccess::test_zerodep",
            "value": 836823.625173916,
            "unit": "iter/sec",
            "range": "stddev: 4.0514541255679407e-7",
            "extra": "mean: 1.1949949426824218 usec\nrounds: 33216"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestPropertyAccess::test_packaging",
            "value": 104900.2067672521,
            "unit": "iter/sec",
            "range": "stddev: 0.000002490497909072626",
            "extra": "mean: 9.532869675068948 usec\nrounds: 25659"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSmall::test_zerodep",
            "value": 3442.344295776566,
            "unit": "iter/sec",
            "range": "stddev: 0.00010282664813575051",
            "extra": "mean: 290.49970429364265 usec\nrounds: 1630"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSmall::test_readability_lxml",
            "value": 1321.6099834278352,
            "unit": "iter/sec",
            "range": "stddev: 0.0000322697191631884",
            "extra": "mean: 756.6528798506187 usec\nrounds: 541"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSmall::test_mozilla_js",
            "value": 59.34490733680285,
            "unit": "iter/sec",
            "range": "stddev: 0.004308007089418911",
            "extra": "mean: 16.850645571399323 msec\nrounds: 7"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestMedium::test_zerodep",
            "value": 352.78472732739306,
            "unit": "iter/sec",
            "range": "stddev: 0.0001844822232228836",
            "extra": "mean: 2.8345898292586087 msec\nrounds: 328"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestMedium::test_readability_lxml",
            "value": 244.1056203199419,
            "unit": "iter/sec",
            "range": "stddev: 0.00012696578310914214",
            "extra": "mean: 4.096587365294294 msec\nrounds: 219"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestMedium::test_mozilla_js",
            "value": 35.37306762902856,
            "unit": "iter/sec",
            "range": "stddev: 0.00696239476832215",
            "extra": "mean: 28.270095499983146 msec\nrounds: 18"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestLarge::test_zerodep",
            "value": 28.433985503862985,
            "unit": "iter/sec",
            "range": "stddev: 0.00097850766082792",
            "extra": "mean: 35.16918160713495 msec\nrounds: 28"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestLarge::test_readability_lxml",
            "value": 27.523186041604628,
            "unit": "iter/sec",
            "range": "stddev: 0.00043658622525505916",
            "extra": "mean: 36.33300296297016 msec\nrounds: 27"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestLarge::test_mozilla_js",
            "value": 1.4521305101806463,
            "unit": "iter/sec",
            "range": "stddev: 0.06074406861841456",
            "extra": "mean: 688.643336800078 msec\nrounds: 5"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestIsProbablyReadable::test_zerodep",
            "value": 407.8059773344836,
            "unit": "iter/sec",
            "range": "stddev: 0.0017987604642539566",
            "extra": "mean: 2.452146500000409 msec\nrounds: 164"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticSmall::test_zerodep",
            "value": 2279.4658204030816,
            "unit": "iter/sec",
            "range": "stddev: 0.00005351903912310491",
            "extra": "mean: 438.6992737724703 usec\nrounds: 1914"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticSmall::test_readability_lxml",
            "value": 1154.6761481740557,
            "unit": "iter/sec",
            "range": "stddev: 0.000036090100336924026",
            "extra": "mean: 866.043696824731 usec\nrounds: 818"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticSmall::test_mozilla_js",
            "value": 96.46667307086335,
            "unit": "iter/sec",
            "range": "stddev: 0.003364804819460126",
            "extra": "mean: 10.366274363638633 msec\nrounds: 88"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticMedium::test_zerodep",
            "value": 922.1232784828912,
            "unit": "iter/sec",
            "range": "stddev: 0.00006720604670565175",
            "extra": "mean: 1.0844536986911708 msec\nrounds: 229"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticMedium::test_readability_lxml",
            "value": 381.93711668836954,
            "unit": "iter/sec",
            "range": "stddev: 0.00006234088899895989",
            "extra": "mean: 2.6182320500050293 msec\nrounds: 340"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticMedium::test_mozilla_js",
            "value": 70.03930198646343,
            "unit": "iter/sec",
            "range": "stddev: 0.002530387475933385",
            "extra": "mean: 14.277697972964823 msec\nrounds: 74"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticLarge::test_zerodep",
            "value": 188.28716164130302,
            "unit": "iter/sec",
            "range": "stddev: 0.0005364585534010299",
            "extra": "mean: 5.311036563953589 msec\nrounds: 172"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticLarge::test_readability_lxml",
            "value": 68.60838175148137,
            "unit": "iter/sec",
            "range": "stddev: 0.0003139531611462625",
            "extra": "mean: 14.575478600009514 msec\nrounds: 70"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticLarge::test_mozilla_js",
            "value": 20.24876563471648,
            "unit": "iter/sec",
            "range": "stddev: 0.003533392720796282",
            "extra": "mean: 49.3857264210467 msec\nrounds: 19"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfTiny::test_zerodep",
            "value": 52716.15697412932,
            "unit": "iter/sec",
            "range": "stddev: 0.0000023868963483958145",
            "extra": "mean: 18.969516319081347 usec\nrounds: 13542"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfTiny::test_allof_merge_js",
            "value": 5520.285182498232,
            "unit": "iter/sec",
            "range": "stddev: 0.00007097934739564838",
            "extra": "mean: 181.15006144437 usec\nrounds: 830"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfSmall::test_zerodep",
            "value": 26861.766660459452,
            "unit": "iter/sec",
            "range": "stddev: 0.0000037177976272527497",
            "extra": "mean: 37.227633336269015 usec\nrounds: 10421"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfSmall::test_allof_merge_js",
            "value": 5087.907612960422,
            "unit": "iter/sec",
            "range": "stddev: 0.00005715693499504624",
            "extra": "mean: 196.5444493238637 usec\nrounds: 1480"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfMedium::test_zerodep",
            "value": 9961.705806654709,
            "unit": "iter/sec",
            "range": "stddev: 0.000007085990896700408",
            "extra": "mean: 100.38441401591793 usec\nrounds: 1541"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfMedium::test_allof_merge_js",
            "value": 2501.008629377197,
            "unit": "iter/sec",
            "range": "stddev: 0.00009030938574467544",
            "extra": "mean: 399.8386843827167 usec\nrounds: 602"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfLarge::test_zerodep",
            "value": 3511.955400887404,
            "unit": "iter/sec",
            "range": "stddev: 0.000011874848249220517",
            "extra": "mean: 284.7416569547891 usec\nrounds: 2265"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfLarge::test_allof_merge_js",
            "value": 1196.0542417938254,
            "unit": "iter/sec",
            "range": "stddev: 0.00023463523357810488",
            "extra": "mean: 836.0824827645057 usec\nrounds: 551"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfXlarge::test_zerodep",
            "value": 574.4370273969662,
            "unit": "iter/sec",
            "range": "stddev: 0.00009147737402174622",
            "extra": "mean: 1.7408348562268907 msec\nrounds: 466"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfXlarge::test_allof_merge_js",
            "value": 299.54804250415236,
            "unit": "iter/sec",
            "range": "stddev: 0.0001266294835013686",
            "extra": "mean: 3.3383626600936234 msec\nrounds: 203"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchValidateMedium::test_ours",
            "value": 37096.90409791201,
            "unit": "iter/sec",
            "range": "stddev: 0.0000021409093132778094",
            "extra": "mean: 26.95642734392719 usec\nrounds: 10350"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchValidateMedium::test_jsonschema_ref",
            "value": 264.61373771336434,
            "unit": "iter/sec",
            "range": "stddev: 0.00012337571775186055",
            "extra": "mean: 3.7790932876025614 msec\nrounds: 226"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchValidateLarge::test_ours",
            "value": 11156.63249438039,
            "unit": "iter/sec",
            "range": "stddev: 0.000012144645906183125",
            "extra": "mean: 89.63278126295738 usec\nrounds: 5774"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchValidateLarge::test_jsonschema_ref",
            "value": 90.16326884567452,
            "unit": "iter/sec",
            "range": "stddev: 0.00018918345984544636",
            "extra": "mean: 11.090990963422394 msec\nrounds: 82"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchResolveOnceVsEveryTime::test_resolve_every_time",
            "value": 1583.830396450813,
            "unit": "iter/sec",
            "range": "stddev: 0.00001830818234803026",
            "extra": "mean: 631.3807351095726 usec\nrounds: 1344"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchResolveOnceVsEveryTime::test_resolve_once",
            "value": 5554.773067929267,
            "unit": "iter/sec",
            "range": "stddev: 0.000012174287198078842",
            "extra": "mean: 180.02535617045186 usec\nrounds: 4481"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeSmallRGBA::test_zerodep",
            "value": 674.0165734607754,
            "unit": "iter/sec",
            "range": "stddev: 0.00013947149267801195",
            "extra": "mean: 1.4836430428786709 msec\nrounds: 583"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeSmallRGBA::test_pillow",
            "value": 17373.51704954236,
            "unit": "iter/sec",
            "range": "stddev: 0.0000055808381699182005",
            "extra": "mean: 57.55886946485262 usec\nrounds: 3547"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumRGBA::test_zerodep",
            "value": 38.43220290431907,
            "unit": "iter/sec",
            "range": "stddev: 0.0003026986895697899",
            "extra": "mean: 26.019845973690423 msec\nrounds: 38"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumRGBA::test_pillow",
            "value": 811.2340213227241,
            "unit": "iter/sec",
            "range": "stddev: 0.000022588895200365165",
            "extra": "mean: 1.2326899189576535 msec\nrounds: 728"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeLargeRGBA::test_zerodep",
            "value": 2.1111741495046417,
            "unit": "iter/sec",
            "range": "stddev: 0.005268136282940128",
            "extra": "mean: 473.6700665999706 msec\nrounds: 5"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeLargeRGBA::test_pillow",
            "value": 45.96409564477965,
            "unit": "iter/sec",
            "range": "stddev: 0.0001140713521676961",
            "extra": "mean: 21.756111720944403 msec\nrounds: 43"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumRGB::test_zerodep",
            "value": 44.65818176633174,
            "unit": "iter/sec",
            "range": "stddev: 0.00021139728084418024",
            "extra": "mean: 22.392313355531872 msec\nrounds: 45"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumRGB::test_pillow",
            "value": 1001.2207699948035,
            "unit": "iter/sec",
            "range": "stddev: 0.000020327341979107742",
            "extra": "mean: 998.7807184675065 usec\nrounds: 888"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumGray::test_zerodep",
            "value": 173.3553567241059,
            "unit": "iter/sec",
            "range": "stddev: 0.00009206321111784166",
            "extra": "mean: 5.768497835296169 msec\nrounds: 170"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumGray::test_pillow",
            "value": 3625.188164340679,
            "unit": "iter/sec",
            "range": "stddev: 0.000014021886020943685",
            "extra": "mean: 275.8477504248037 usec\nrounds: 2360"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeSmallRGBA::test_zerodep",
            "value": 74.11366370570815,
            "unit": "iter/sec",
            "range": "stddev: 0.0001496296175285413",
            "extra": "mean: 13.492788643816311 msec\nrounds: 73"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeSmallRGBA::test_pillow",
            "value": 1900.722175039591,
            "unit": "iter/sec",
            "range": "stddev: 0.000012595141799397491",
            "extra": "mean: 526.1158169942278 usec\nrounds: 1448"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeMediumRGBA::test_zerodep",
            "value": 4.3773196905324445,
            "unit": "iter/sec",
            "range": "stddev: 0.0037531734759687248",
            "extra": "mean: 228.4503008000229 msec\nrounds: 5"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeMediumRGBA::test_pillow",
            "value": 92.49405161802412,
            "unit": "iter/sec",
            "range": "stddev: 0.00013536485375042467",
            "extra": "mean: 10.811506064516825 msec\nrounds: 93"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeLargeRGBA::test_zerodep",
            "value": 0.2707267631823702,
            "unit": "iter/sec",
            "range": "stddev: 0.006134346286352508",
            "extra": "mean: 3.6937611496000047 sec\nrounds: 5"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeLargeRGBA::test_pillow",
            "value": 5.711601854333292,
            "unit": "iter/sec",
            "range": "stddev: 0.00028831203923851244",
            "extra": "mean: 175.0822318333197 msec\nrounds: 6"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeBmpMediumRGB::test_zerodep",
            "value": 1635.060825633014,
            "unit": "iter/sec",
            "range": "stddev: 0.000027957945187629208",
            "extra": "mean: 611.5980423008726 usec\nrounds: 1442"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeBmpMediumRGB::test_pillow",
            "value": 10668.103603979913,
            "unit": "iter/sec",
            "range": "stddev: 0.00000832532045637151",
            "extra": "mean: 93.73737236924973 usec\nrounds: 4748"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeBmpMediumRGB::test_zerodep",
            "value": 1689.380264386812,
            "unit": "iter/sec",
            "range": "stddev: 0.00005763237516084472",
            "extra": "mean: 591.9330425959287 usec\nrounds: 1526"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeBmpMediumRGB::test_pillow",
            "value": 12023.170414515123,
            "unit": "iter/sec",
            "range": "stddev: 0.0000063027721521143094",
            "extra": "mean: 83.17273776580073 usec\nrounds: 4271"
          },
          {
            "name": "png/test_png_benchmark.py::TestMatrixRoundTrip::test_zerodep_encode",
            "value": 11.936694207799537,
            "unit": "iter/sec",
            "range": "stddev: 0.0004124613172832126",
            "extra": "mean: 83.77528841666997 msec\nrounds: 12"
          },
          {
            "name": "png/test_png_benchmark.py::TestMatrixRoundTrip::test_zerodep_decode",
            "value": 61.32369679230598,
            "unit": "iter/sec",
            "range": "stddev: 0.00013639457063223146",
            "extra": "mean: 16.3069099272806 msec\nrounds: 55"
          },
          {
            "name": "png/test_png_benchmark.py::TestMatrixRoundTrip::test_pillow_encode",
            "value": 389.62960606961695,
            "unit": "iter/sec",
            "range": "stddev: 0.000038750612893496954",
            "extra": "mean: 2.566540079147182 msec\nrounds: 379"
          },
          {
            "name": "png/test_png_benchmark.py::TestMatrixRoundTrip::test_pillow_decode",
            "value": 3963.392845192841,
            "unit": "iter/sec",
            "range": "stddev: 0.000012785751780660128",
            "extra": "mean: 252.30907938204757 usec\nrounds: 2192"
          },
          {
            "name": "llmstxt/test_llmstxt_benchmark.py::TestParseSmall::test_zerodep",
            "value": 84837.97261407017,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014402752400892717",
            "extra": "mean: 11.787174648185221 usec\nrounds: 17561"
          },
          {
            "name": "llmstxt/test_llmstxt_benchmark.py::TestParseMedium::test_zerodep",
            "value": 20956.759195444985,
            "unit": "iter/sec",
            "range": "stddev: 0.000003826045517212013",
            "extra": "mean: 47.71730164353623 usec\nrounds: 13516"
          },
          {
            "name": "llmstxt/test_llmstxt_benchmark.py::TestParseLarge::test_zerodep",
            "value": 836.1927837868519,
            "unit": "iter/sec",
            "range": "stddev: 0.000021001180034477948",
            "extra": "mean: 1.1958964719491085 msec\nrounds: 606"
          },
          {
            "name": "llmstxt/test_llmstxt_benchmark.py::TestCandidateUrls::test_zerodep",
            "value": 79785.55725821394,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014340413735393262",
            "extra": "mean: 12.533596735605299 usec\nrounds: 16411"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateDefault::test_zerodep",
            "value": 183562.100236874,
            "unit": "iter/sec",
            "range": "stddev: 0.000014871086443566396",
            "extra": "mean: 5.447747648940442 usec\nrounds: 20087"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateDefault::test_ua_generator",
            "value": 76759.04374780793,
            "unit": "iter/sec",
            "range": "stddev: 0.000002883625094069797",
            "extra": "mean: 13.027780847368332 usec\nrounds: 10107"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateChromeDesktop::test_zerodep",
            "value": 200125.8275356086,
            "unit": "iter/sec",
            "range": "stddev: 0.00000628111385851671",
            "extra": "mean: 4.99685628943655 usec\nrounds: 48549"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateChromeDesktop::test_ua_generator",
            "value": 84449.01840236281,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018847898578681068",
            "extra": "mean: 11.84146386682004 usec\nrounds: 21269"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateEdgeMobile::test_zerodep",
            "value": 194821.33758712414,
            "unit": "iter/sec",
            "range": "stddev: 0.00000622879152423533",
            "extra": "mean: 5.132907988339828 usec\nrounds: 33974"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateEdgeMobile::test_ua_generator",
            "value": 66866.23357770866,
            "unit": "iter/sec",
            "range": "stddev: 0.0000029901963686670936",
            "extra": "mean: 14.95523145980473 usec\nrounds: 11920"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestHeadersGet::test_zerodep",
            "value": 126164.1717060327,
            "unit": "iter/sec",
            "range": "stddev: 0.00000730801802922866",
            "extra": "mean: 7.926180519220923 usec\nrounds: 21643"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestHeadersGet::test_ua_generator",
            "value": 61289.0643527601,
            "unit": "iter/sec",
            "range": "stddev: 0.0000023148877604857714",
            "extra": "mean: 16.31612442709718 usec\nrounds: 11991"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetJSON::test_zerodep",
            "value": 2183.1974289187283,
            "unit": "iter/sec",
            "range": "stddev: 0.000044507378601104825",
            "extra": "mean: 458.04377870455335 usec\nrounds: 723"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetJSON::test_flask",
            "value": 1191.1580742871197,
            "unit": "iter/sec",
            "range": "stddev: 0.0009061703612141763",
            "extra": "mean: 839.5191382121778 usec\nrounds: 492"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetJSON::test_microdot",
            "value": 1317.5136975118667,
            "unit": "iter/sec",
            "range": "stddev: 0.0001031183421364364",
            "extra": "mean: 759.0053916619664 usec\nrounds: 983"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetJSON::test_bottle",
            "value": 1330.6699919779721,
            "unit": "iter/sec",
            "range": "stddev: 0.00008450225391899951",
            "extra": "mean: 751.5011280246514 usec\nrounds: 867"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestPostJSON::test_zerodep",
            "value": 1741.8761038033222,
            "unit": "iter/sec",
            "range": "stddev: 0.000056779233805890026",
            "extra": "mean: 574.0936440981864 usec\nrounds: 1093"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestPostJSON::test_flask",
            "value": 1119.631685026532,
            "unit": "iter/sec",
            "range": "stddev: 0.0000588397254784745",
            "extra": "mean: 893.1508578879696 usec\nrounds: 767"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestPostJSON::test_microdot",
            "value": 1204.5199980820282,
            "unit": "iter/sec",
            "range": "stddev: 0.00011199481865270973",
            "extra": "mean: 830.2062245477968 usec\nrounds: 1002"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestPostJSON::test_bottle",
            "value": 1284.8734882783042,
            "unit": "iter/sec",
            "range": "stddev: 0.00011887774704832338",
            "extra": "mean: 778.2867411638892 usec\nrounds: 962"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetText::test_zerodep",
            "value": 2101.2160020296815,
            "unit": "iter/sec",
            "range": "stddev: 0.000054921816835169435",
            "extra": "mean: 475.91489834174325 usec\nrounds: 1387"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetText::test_flask",
            "value": 1187.2013545949385,
            "unit": "iter/sec",
            "range": "stddev: 0.00008400001037276258",
            "extra": "mean: 842.3170982155679 usec\nrounds: 896"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetText::test_microdot",
            "value": 1298.969287769676,
            "unit": "iter/sec",
            "range": "stddev: 0.00010537778432813363",
            "extra": "mean: 769.841142061946 usec\nrounds: 1077"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetText::test_bottle",
            "value": 1322.1399659993874,
            "unit": "iter/sec",
            "range": "stddev: 0.00007956979903259112",
            "extra": "mean: 756.3495739606615 usec\nrounds: 1129"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestSyncVsAsyncHandler::test_async_handler",
            "value": 2031.2027752408887,
            "unit": "iter/sec",
            "range": "stddev: 0.00005728871013454288",
            "extra": "mean: 492.3191382905657 usec\nrounds: 1345"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestSyncVsAsyncHandler::test_sync_handler",
            "value": 1672.240652725813,
            "unit": "iter/sec",
            "range": "stddev: 0.000053134718915157944",
            "extra": "mean: 598.0000536226431 usec\nrounds: 1063"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentGet::test_zerodep",
            "value": 102.10553001746142,
            "unit": "iter/sec",
            "range": "stddev: 0.00411539778412494",
            "extra": "mean: 9.793788836206877 msec\nrounds: 116"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentGet::test_flask",
            "value": 94.71554865394452,
            "unit": "iter/sec",
            "range": "stddev: 0.0009076944826652998",
            "extra": "mean: 10.557928600019295 msec\nrounds: 95"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentGet::test_microdot",
            "value": 96.98986662043768,
            "unit": "iter/sec",
            "range": "stddev: 0.0015929559349817605",
            "extra": "mean: 10.310355450981518 msec\nrounds: 102"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentGet::test_bottle",
            "value": 0.976585024971742,
            "unit": "iter/sec",
            "range": "stddev: 0.00016039251904401356",
            "extra": "mean: 1.0239763814000071 sec\nrounds: 5"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentPost::test_zerodep",
            "value": 87.00578532681754,
            "unit": "iter/sec",
            "range": "stddev: 0.004032275696249405",
            "extra": "mean: 11.493488579451656 msec\nrounds: 107"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentPost::test_flask",
            "value": 88.09841359570686,
            "unit": "iter/sec",
            "range": "stddev: 0.0007605751768240664",
            "extra": "mean: 11.350942192774413 msec\nrounds: 83"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentPost::test_microdot",
            "value": 98.26867978440924,
            "unit": "iter/sec",
            "range": "stddev: 0.0013946459127238296",
            "extra": "mean: 10.176182301358793 msec\nrounds: 73"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentPost::test_bottle",
            "value": 0.976748631851906,
            "unit": "iter/sec",
            "range": "stddev: 0.0009461564841692021",
            "extra": "mean: 1.0238048638000237 sec\nrounds: 5"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestLargePayload::test_zerodep",
            "value": 1181.5008298265577,
            "unit": "iter/sec",
            "range": "stddev: 0.00004865147002888139",
            "extra": "mean: 846.3811236990821 usec\nrounds: 671"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestLargePayload::test_flask",
            "value": 770.5702849832671,
            "unit": "iter/sec",
            "range": "stddev: 0.00010042520836722158",
            "extra": "mean: 1.2977401536080708 msec\nrounds: 651"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestLargePayload::test_microdot",
            "value": 879.7162782976418,
            "unit": "iter/sec",
            "range": "stddev: 0.0007805292665450115",
            "extra": "mean: 1.1367301306906834 msec\nrounds: 681"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestLargePayload::test_bottle",
            "value": 954.5796201155767,
            "unit": "iter/sec",
            "range": "stddev: 0.00011315063725839151",
            "extra": "mean: 1.0475815520542162 msec\nrounds: 826"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestJsonRpcRoundtrip::test_zerodep",
            "value": 8875.940079105341,
            "unit": "iter/sec",
            "range": "stddev: 0.000017913367891549543",
            "extra": "mean: 112.66412245775278 usec\nrounds: 4965"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestJsonRpcRoundtrip::test_websockets",
            "value": 6868.808502052903,
            "unit": "iter/sec",
            "range": "stddev: 0.000015108698195886053",
            "extra": "mean: 145.58565720694162 usec\nrounds: 3489"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestLargePayload::test_zerodep",
            "value": 170.1508302557063,
            "unit": "iter/sec",
            "range": "stddev: 0.0005028658859099265",
            "extra": "mean: 5.877138527606235 msec\nrounds: 163"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestLargePayload::test_websockets",
            "value": 342.47821774338126,
            "unit": "iter/sec",
            "range": "stddev: 0.00005698860283778738",
            "extra": "mean: 2.919893728100686 msec\nrounds: 331"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestBurstMessages::test_zerodep",
            "value": 167.01172666798126,
            "unit": "iter/sec",
            "range": "stddev: 0.0016912090643673003",
            "extra": "mean: 5.9876035051598295 msec\nrounds: 194"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestBurstMessages::test_websockets",
            "value": 123.04733967709292,
            "unit": "iter/sec",
            "range": "stddev: 0.001048320076145096",
            "extra": "mean: 8.126953436167337 msec\nrounds: 94"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestConnectionSetup::test_zerodep",
            "value": 2059.1693950463255,
            "unit": "iter/sec",
            "range": "stddev: 0.00007201264814952589",
            "extra": "mean: 485.6327033636312 usec\nrounds: 1308"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestConnectionSetup::test_websockets",
            "value": 674.8060596003322,
            "unit": "iter/sec",
            "range": "stddev: 0.001237853908215496",
            "extra": "mean: 1.4819072617579494 msec\nrounds: 638"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestConcurrentMessages::test_zerodep",
            "value": 60.83670453600192,
            "unit": "iter/sec",
            "range": "stddev: 0.004767220157806968",
            "extra": "mean: 16.43744524998425 msec\nrounds: 64"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestConcurrentMessages::test_websockets",
            "value": 44.23210740863543,
            "unit": "iter/sec",
            "range": "stddev: 0.005094612528298098",
            "extra": "mean: 22.608011659077544 msec\nrounds: 44"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestFullRenderPipeline::test_get_rendered_text",
            "value": 880.7041911752244,
            "unit": "iter/sec",
            "range": "stddev: 0.00014550847404423134",
            "extra": "mean: 1.1354550256716565 msec\nrounds: 779"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestFullRenderPipeline::test_get_rendered_text_fresh_client",
            "value": 587.2940556438797,
            "unit": "iter/sec",
            "range": "stddev: 0.00019856703584035705",
            "extra": "mean: 1.7027245387383503 msec\nrounds: 555"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestRenderHtml::test_get_rendered_html",
            "value": 929.9945810854917,
            "unit": "iter/sec",
            "range": "stddev: 0.00012124760767198371",
            "extra": "mean: 1.075275082606178 msec\nrounds: 799"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestMultiTarget::test_multi_target_pipeline",
            "value": 184.3682382693898,
            "unit": "iter/sec",
            "range": "stddev: 0.0005362246480223793",
            "extra": "mean: 5.423927729562883 msec\nrounds: 159"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestJsEvalThroughput::test_evaluate_burst",
            "value": 591.4966071626438,
            "unit": "iter/sec",
            "range": "stddev: 0.00018083830179604058",
            "extra": "mean: 1.6906267726486384 msec\nrounds: 607"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestCommandThroughput::test_send_command_burst",
            "value": 161.5097372130374,
            "unit": "iter/sec",
            "range": "stddev: 0.0006812752025750131",
            "extra": "mean: 6.191577159716151 msec\nrounds: 144"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseSmall::test_zerodep",
            "value": 46268.11192235136,
            "unit": "iter/sec",
            "range": "stddev: 0.0000029039899300998603",
            "extra": "mean: 21.613157711692065 usec\nrounds: 3443"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseSmall::test_python_multipart",
            "value": 22853.443210162684,
            "unit": "iter/sec",
            "range": "stddev: 0.000004243146623172012",
            "extra": "mean: 43.7570825019186 usec\nrounds: 5527"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseMedium::test_zerodep",
            "value": 17289.273919743813,
            "unit": "iter/sec",
            "range": "stddev: 0.000006281434524049798",
            "extra": "mean: 57.83932886030749 usec\nrounds: 7155"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseMedium::test_python_multipart",
            "value": 10820.425872899716,
            "unit": "iter/sec",
            "range": "stddev: 0.000007417139786284745",
            "extra": "mean: 92.41780422936483 usec\nrounds: 6855"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseLarge::test_zerodep",
            "value": 3208.148770962261,
            "unit": "iter/sec",
            "range": "stddev: 0.000013235752735931877",
            "extra": "mean: 311.70624288101743 usec\nrounds: 2178"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseLarge::test_python_multipart",
            "value": 3444.430028698718,
            "unit": "iter/sec",
            "range": "stddev: 0.000015979653291440046",
            "extra": "mean: 290.3237957131018 usec\nrounds: 2893"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestEncodeSmall::test_zerodep",
            "value": 287428.94747693604,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011820880085571863",
            "extra": "mean: 3.479120696707983 usec\nrounds: 55362"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestEncodeMedium::test_zerodep",
            "value": 138801.21696886592,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011287589965389137",
            "extra": "mean: 7.204547783066679 usec\nrounds: 32407"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestEncodeLarge::test_zerodep",
            "value": 20586.560675903194,
            "unit": "iter/sec",
            "range": "stddev: 0.00000772520391526254",
            "extra": "mean: 48.57537962475255 usec\nrounds: 8972"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestRoundTrip::test_small",
            "value": 38011.40183296148,
            "unit": "iter/sec",
            "range": "stddev: 0.000005348859617652673",
            "extra": "mean: 26.30789583595028 usec\nrounds: 12941"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestRoundTrip::test_medium",
            "value": 13518.865831983887,
            "unit": "iter/sec",
            "range": "stddev: 0.000006674183521436506",
            "extra": "mean: 73.970702308039 usec\nrounds: 8361"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseFormWithFile::test_zerodep",
            "value": 16936.960899550344,
            "unit": "iter/sec",
            "range": "stddev: 0.0000057165650349222635",
            "extra": "mean: 59.042469657383975 usec\nrounds: 10184"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseFormWithFile::test_python_multipart",
            "value": 10860.901300759293,
            "unit": "iter/sec",
            "range": "stddev: 0.0000073002439252550094",
            "extra": "mean: 92.07338988800952 usec\nrounds: 6407"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseMixedCharsets::test_zerodep",
            "value": 23662.002287003583,
            "unit": "iter/sec",
            "range": "stddev: 0.000004281939784688565",
            "extra": "mean: 42.26185036543812 usec\nrounds: 10559"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseMixedCharsets::test_python_multipart",
            "value": 14398.62117488246,
            "unit": "iter/sec",
            "range": "stddev: 0.000005847652054990546",
            "extra": "mean: 69.45109450788527 usec\nrounds: 8010"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseLargeBinary::test_zerodep",
            "value": 13225.614366421834,
            "unit": "iter/sec",
            "range": "stddev: 0.000005507541778247458",
            "extra": "mean: 75.61085423289475 usec\nrounds: 7224"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseLargeBinary::test_python_multipart",
            "value": 9494.329609834354,
            "unit": "iter/sec",
            "range": "stddev: 0.000007717519977819106",
            "extra": "mean: 105.32602522711942 usec\nrounds: 5510"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[100B]",
            "value": 82529.90111392517,
            "unit": "iter/sec",
            "range": "stddev: 0.0000028351754324916355",
            "extra": "mean: 12.116820528108827 usec\nrounds: 19184"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[500B]",
            "value": 82426.46086537384,
            "unit": "iter/sec",
            "range": "stddev: 0.000002028621012338277",
            "extra": "mean: 12.13202640876803 usec\nrounds: 24310"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[1KB]",
            "value": 47632.3640875106,
            "unit": "iter/sec",
            "range": "stddev: 0.0000028335682918743575",
            "extra": "mean: 20.994129079186393 usec\nrounds: 19856"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[5KB]",
            "value": 19824.789345432855,
            "unit": "iter/sec",
            "range": "stddev: 0.00000460415877824027",
            "extra": "mean: 50.44189789741072 usec\nrounds: 8844"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[10KB]",
            "value": 18986.171685689817,
            "unit": "iter/sec",
            "range": "stddev: 0.0000060221984383910744",
            "extra": "mean: 52.669912426511765 usec\nrounds: 10574"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[50KB]",
            "value": 8310.808969527576,
            "unit": "iter/sec",
            "range": "stddev: 0.000008167660524083456",
            "extra": "mean: 120.32522991042164 usec\nrounds: 4928"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[100KB]",
            "value": 6464.91178160931,
            "unit": "iter/sec",
            "range": "stddev: 0.000009995694513693187",
            "extra": "mean: 154.6811516971806 usec\nrounds: 4509"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[500KB]",
            "value": 1943.1673140553219,
            "unit": "iter/sec",
            "range": "stddev: 0.00006606546784819607",
            "extra": "mean: 514.6237242499901 usec\nrounds: 1291"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[100B]",
            "value": 31943.710127135273,
            "unit": "iter/sec",
            "range": "stddev: 0.0000031848858523926626",
            "extra": "mean: 31.305067445829607 usec\nrounds: 12662"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[500B]",
            "value": 31599.050755819277,
            "unit": "iter/sec",
            "range": "stddev: 0.000003525068870587692",
            "extra": "mean: 31.64652026187338 usec\nrounds: 17101"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[1KB]",
            "value": 20615.124137778406,
            "unit": "iter/sec",
            "range": "stddev: 0.000004693174930414593",
            "extra": "mean: 48.50807559132967 usec\nrounds: 12594"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[5KB]",
            "value": 11111.376890779758,
            "unit": "iter/sec",
            "range": "stddev: 0.000011256539421943847",
            "extra": "mean: 89.99784723617843 usec\nrounds: 7168"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[10KB]",
            "value": 10967.653539963108,
            "unit": "iter/sec",
            "range": "stddev: 0.000006577672943907303",
            "extra": "mean: 91.17720543927427 usec\nrounds: 8090"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[50KB]",
            "value": 6010.564062020521,
            "unit": "iter/sec",
            "range": "stddev: 0.000007992017677069932",
            "extra": "mean: 166.3737362552689 usec\nrounds: 4129"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[100KB]",
            "value": 5495.385213939407,
            "unit": "iter/sec",
            "range": "stddev: 0.000009906254899825126",
            "extra": "mean: 181.97086483827087 usec\nrounds: 4084"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[500KB]",
            "value": 2310.7087988573726,
            "unit": "iter/sec",
            "range": "stddev: 0.000014816574024490344",
            "extra": "mean: 432.76764276593065 usec\nrounds: 1562"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[100B]",
            "value": 410103.8591891645,
            "unit": "iter/sec",
            "range": "stddev: 0.0000035730578581066753",
            "extra": "mean: 2.4384067050164973 usec\nrounds: 96340"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[500B]",
            "value": 391664.1782858499,
            "unit": "iter/sec",
            "range": "stddev: 5.534896715910286e-7",
            "extra": "mean: 2.5532077106887363 usec\nrounds: 106191"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[1KB]",
            "value": 289574.4605777752,
            "unit": "iter/sec",
            "range": "stddev: 8.003298127967329e-7",
            "extra": "mean: 3.453343219580704 usec\nrounds: 66016"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[5KB]",
            "value": 168623.20186427195,
            "unit": "iter/sec",
            "range": "stddev: 9.976130297484687e-7",
            "extra": "mean: 5.930381993368382 usec\nrounds: 79847"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[10KB]",
            "value": 161054.58270200653,
            "unit": "iter/sec",
            "range": "stddev: 9.55533318461215e-7",
            "extra": "mean: 6.209075104992596 usec\nrounds: 37694"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[50KB]",
            "value": 86202.26862114438,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017569264229724228",
            "extra": "mean: 11.600622767771474 usec\nrounds: 14108"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[100KB]",
            "value": 67948.38022770015,
            "unit": "iter/sec",
            "range": "stddev: 0.0000021092029650000937",
            "extra": "mean: 14.717054279276777 usec\nrounds: 10741"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[500KB]",
            "value": 16617.368473228194,
            "unit": "iter/sec",
            "range": "stddev: 0.00001055692450149411",
            "extra": "mean: 60.17800000108764 usec\nrounds: 200"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[100B]",
            "value": 67181.16886311964,
            "unit": "iter/sec",
            "range": "stddev: 0.0000024331334969918802",
            "extra": "mean: 14.885123568443428 usec\nrounds: 17626"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[500B]",
            "value": 64220.680860091656,
            "unit": "iter/sec",
            "range": "stddev: 0.0000024766849997926397",
            "extra": "mean: 15.571307974428922 usec\nrounds: 23687"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[1KB]",
            "value": 37607.128953467574,
            "unit": "iter/sec",
            "range": "stddev: 0.00000370567262531293",
            "extra": "mean: 26.590703088165274 usec\nrounds: 16675"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[5KB]",
            "value": 16347.720226031719,
            "unit": "iter/sec",
            "range": "stddev: 0.000005416376124542348",
            "extra": "mean: 61.170608878394184 usec\nrounds: 10181"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[10KB]",
            "value": 15814.66171107559,
            "unit": "iter/sec",
            "range": "stddev: 0.00001257336146548245",
            "extra": "mean: 63.23246227263042 usec\nrounds: 10178"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[50KB]",
            "value": 7013.871582197805,
            "unit": "iter/sec",
            "range": "stddev: 0.000009891921947044426",
            "extra": "mean: 142.57460922696976 usec\nrounds: 5159"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[100KB]",
            "value": 5554.451017435297,
            "unit": "iter/sec",
            "range": "stddev: 0.000011204932317088667",
            "extra": "mean: 180.03579415157725 usec\nrounds: 4445"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[500KB]",
            "value": 1733.9533895252514,
            "unit": "iter/sec",
            "range": "stddev: 0.000018564126517224364",
            "extra": "mean: 576.7167710741033 usec\nrounds: 1044"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectSmall::test_zerodep",
            "value": 454.7445913369828,
            "unit": "iter/sec",
            "range": "stddev: 0.00015979313878003413",
            "extra": "mean: 2.199036599995452 msec\nrounds: 5"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectSmall::test_boto3",
            "value": 316.3942842576954,
            "unit": "iter/sec",
            "range": "stddev: 0.0002394022112324865",
            "extra": "mean: 3.160613354144933 msec\nrounds: 144"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectSmall::test_minio",
            "value": 511.7528290447659,
            "unit": "iter/sec",
            "range": "stddev: 0.00008253754298546857",
            "extra": "mean: 1.9540683377688262 msec\nrounds: 376"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectMedium::test_zerodep",
            "value": 331.3622843985635,
            "unit": "iter/sec",
            "range": "stddev: 0.0001188486050738855",
            "extra": "mean: 3.017844960282798 msec\nrounds: 277"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectMedium::test_boto3",
            "value": 242.54201092880137,
            "unit": "iter/sec",
            "range": "stddev: 0.000176194906269859",
            "extra": "mean: 4.12299706830398 msec\nrounds: 205"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectMedium::test_minio",
            "value": 353.97131972677494,
            "unit": "iter/sec",
            "range": "stddev: 0.00015212243023477164",
            "extra": "mean: 2.825087639224231 msec\nrounds: 316"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectLarge::test_zerodep",
            "value": 89.61225122035937,
            "unit": "iter/sec",
            "range": "stddev: 0.0001787568336562026",
            "extra": "mean: 11.159188463427487 msec\nrounds: 82"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectLarge::test_boto3",
            "value": 80.0596561037545,
            "unit": "iter/sec",
            "range": "stddev: 0.0002058599139894309",
            "extra": "mean: 12.490685679489243 msec\nrounds: 78"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectLarge::test_minio",
            "value": 93.70620503854809,
            "unit": "iter/sec",
            "range": "stddev: 0.0002066567302937832",
            "extra": "mean: 10.67165188888642 msec\nrounds: 90"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectSmall::test_zerodep",
            "value": 737.0362126249967,
            "unit": "iter/sec",
            "range": "stddev: 0.00005243617006017009",
            "extra": "mean: 1.3567854372289831 msec\nrounds: 462"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectSmall::test_boto3",
            "value": 470.45616518394706,
            "unit": "iter/sec",
            "range": "stddev: 0.0004489235559953373",
            "extra": "mean: 2.1255965465114115 msec\nrounds: 258"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectSmall::test_minio",
            "value": 825.037386104595,
            "unit": "iter/sec",
            "range": "stddev: 0.00004932972352804056",
            "extra": "mean: 1.2120662855309976 msec\nrounds: 767"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectMedium::test_zerodep",
            "value": 629.0836300911049,
            "unit": "iter/sec",
            "range": "stddev: 0.0001748418559875111",
            "extra": "mean: 1.5896137686100311 msec\nrounds: 497"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectMedium::test_boto3",
            "value": 421.4859047303866,
            "unit": "iter/sec",
            "range": "stddev: 0.0002492978373815869",
            "extra": "mean: 2.372558580908355 msec\nrounds: 377"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectMedium::test_minio",
            "value": 720.0825218198802,
            "unit": "iter/sec",
            "range": "stddev: 0.00005792770500523686",
            "extra": "mean: 1.3887297215223031 msec\nrounds: 553"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectLarge::test_zerodep",
            "value": 344.75839747725365,
            "unit": "iter/sec",
            "range": "stddev: 0.00039153029962865713",
            "extra": "mean: 2.900581993991829 msec\nrounds: 333"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectLarge::test_boto3",
            "value": 295.208157808193,
            "unit": "iter/sec",
            "range": "stddev: 0.00022299173843608663",
            "extra": "mean: 3.387440263929748 msec\nrounds: 269"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectLarge::test_minio",
            "value": 432.32174757311157,
            "unit": "iter/sec",
            "range": "stddev: 0.0002819178374501674",
            "extra": "mean: 2.313092056121665 msec\nrounds: 392"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestBucketExists::test_zerodep",
            "value": 916.619421475813,
            "unit": "iter/sec",
            "range": "stddev: 0.0001269077559265024",
            "extra": "mean: 1.0909653194888005 msec\nrounds: 698"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestBucketExists::test_boto3",
            "value": 644.391394508098,
            "unit": "iter/sec",
            "range": "stddev: 0.00006990784841371147",
            "extra": "mean: 1.551851884619532 msec\nrounds: 364"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestBucketExists::test_minio",
            "value": 1084.1502342166461,
            "unit": "iter/sec",
            "range": "stddev: 0.000042062223186462196",
            "extra": "mean: 922.3813899948572 usec\nrounds: 959"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestMakeBucket::test_zerodep",
            "value": 401.3508919187569,
            "unit": "iter/sec",
            "range": "stddev: 0.00010073411729307362",
            "extra": "mean: 2.491585343735636 msec\nrounds: 320"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestMakeBucket::test_boto3",
            "value": 292.12339189880396,
            "unit": "iter/sec",
            "range": "stddev: 0.00025269301427786173",
            "extra": "mean: 3.423210970884576 msec\nrounds: 206"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestMakeBucket::test_minio",
            "value": 428.01885480868293,
            "unit": "iter/sec",
            "range": "stddev: 0.0002612945583141285",
            "extra": "mean: 2.336345674414233 msec\nrounds: 387"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestStatObject::test_zerodep",
            "value": 872.7376991016624,
            "unit": "iter/sec",
            "range": "stddev: 0.00005724340352463829",
            "extra": "mean: 1.1458196443551514 msec\nrounds: 717"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestStatObject::test_boto3",
            "value": 540.3385332374185,
            "unit": "iter/sec",
            "range": "stddev: 0.00011189521349051403",
            "extra": "mean: 1.8506916284658375 msec\nrounds: 253"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestStatObject::test_minio",
            "value": 983.882134392664,
            "unit": "iter/sec",
            "range": "stddev: 0.0001058874083360967",
            "extra": "mean: 1.0163819069824713 msec\nrounds: 43"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsSmall::test_zerodep",
            "value": 585.508276274532,
            "unit": "iter/sec",
            "range": "stddev: 0.00018921546039767957",
            "extra": "mean: 1.7079177878796061 msec\nrounds: 495"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsSmall::test_boto3",
            "value": 309.94710271416454,
            "unit": "iter/sec",
            "range": "stddev: 0.00017734379111191895",
            "extra": "mean: 3.2263569855731387 msec\nrounds: 208"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsSmall::test_minio",
            "value": 444.48398157045835,
            "unit": "iter/sec",
            "range": "stddev: 0.00006710818084558906",
            "extra": "mean: 2.2497998611036176 msec\nrounds: 288"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsMedium::test_zerodep",
            "value": 289.72442958176873,
            "unit": "iter/sec",
            "range": "stddev: 0.00043504724993713586",
            "extra": "mean: 3.4515556780750196 msec\nrounds: 292"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsMedium::test_boto3",
            "value": 76.92274356642889,
            "unit": "iter/sec",
            "range": "stddev: 0.00025403792334135285",
            "extra": "mean: 13.000056337517663 msec\nrounds: 80"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsMedium::test_minio",
            "value": 92.96326837721965,
            "unit": "iter/sec",
            "range": "stddev: 0.0016167225308905673",
            "extra": "mean: 10.756936771438285 msec\nrounds: 105"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsLarge::test_zerodep",
            "value": 48.471409995472975,
            "unit": "iter/sec",
            "range": "stddev: 0.00253524392965739",
            "extra": "mean: 20.63071819229925 msec\nrounds: 52"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsLarge::test_boto3",
            "value": 6.6468849020512835,
            "unit": "iter/sec",
            "range": "stddev: 0.0028645478460435506",
            "extra": "mean: 150.44641433333558 msec\nrounds: 6"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsLarge::test_minio",
            "value": 9.251791247634733,
            "unit": "iter/sec",
            "range": "stddev: 0.0009290064800328666",
            "extra": "mean: 108.08717719994547 msec\nrounds: 10"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestCopyObject::test_zerodep",
            "value": 298.2337829292337,
            "unit": "iter/sec",
            "range": "stddev: 0.0002582939300832597",
            "extra": "mean: 3.3530741895772573 msec\nrounds: 211"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestCopyObject::test_boto3",
            "value": 234.99000160631763,
            "unit": "iter/sec",
            "range": "stddev: 0.0001823865763890177",
            "extra": "mean: 4.255500204963254 msec\nrounds: 161"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestCopyObject::test_minio",
            "value": 240.32721075929487,
            "unit": "iter/sec",
            "range": "stddev: 0.0003411392133372209",
            "extra": "mean: 4.160993658772883 msec\nrounds: 211"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestRemoveObject::test_zerodep",
            "value": 315.163313870643,
            "unit": "iter/sec",
            "range": "stddev: 0.00010238535538397781",
            "extra": "mean: 3.172958133098082 msec\nrounds: 278"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestRemoveObject::test_boto3",
            "value": 212.14057009091417,
            "unit": "iter/sec",
            "range": "stddev: 0.00017843891105874367",
            "extra": "mean: 4.713855532543557 msec\nrounds: 169"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestRemoveObject::test_minio",
            "value": 346.95030138103783,
            "unit": "iter/sec",
            "range": "stddev: 0.00012435496649204888",
            "extra": "mean: 2.882257187901246 msec\nrounds: 314"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_token_bucket_acquire",
            "value": 851562.9783243347,
            "unit": "iter/sec",
            "range": "stddev: 5.89323254023929e-7",
            "extra": "mean: 1.1743112669925513 usec\nrounds: 53006"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_fixed_window_acquire",
            "value": 887351.668451027,
            "unit": "iter/sec",
            "range": "stddev: 3.6764802868037713e-7",
            "extra": "mean: 1.1269489150176653 usec\nrounds: 117842"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_sliding_window_acquire",
            "value": 652314.9104094649,
            "unit": "iter/sec",
            "range": "stddev: 4.0383483254341546e-7",
            "extra": "mean: 1.5330019045130974 usec\nrounds: 53034"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_gcra_acquire",
            "value": 868420.4793978174,
            "unit": "iter/sec",
            "range": "stddev: 4.4988121059790166e-7",
            "extra": "mean: 1.1515159116162517 usec\nrounds: 145709"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_token_bucket_peek",
            "value": 673388.3234945589,
            "unit": "iter/sec",
            "range": "stddev: 3.913851411383894e-7",
            "extra": "mean: 1.4850272348211873 usec\nrounds: 62384"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_fixed_window_peek",
            "value": 807394.1332186772,
            "unit": "iter/sec",
            "range": "stddev: 6.086495128626902e-7",
            "extra": "mean: 1.238552472524787 usec\nrounds: 110534"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_composite_two_buckets_acquire",
            "value": 124467.32718313947,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018178827836593621",
            "extra": "mean: 8.034236957049895 usec\nrounds: 29461"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_composite_mixed_acquire",
            "value": 129198.81105011125,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012603369689391057",
            "extra": "mean: 7.740009307145548 usec\nrounds: 42008"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestLimitsBenchmarks::test_fixed_window_hit",
            "value": 270188.9741678693,
            "unit": "iter/sec",
            "range": "stddev: 0.0000041535388631884294",
            "extra": "mean: 3.7011132785111234 usec\nrounds: 21884"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestLimitsBenchmarks::test_moving_window_hit",
            "value": 263703.781614371,
            "unit": "iter/sec",
            "range": "stddev: 0.00003179855598293398",
            "extra": "mean: 3.7921337110832822 usec\nrounds: 38673"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestLimitsBenchmarks::test_sliding_window_hit",
            "value": 185877.01854036213,
            "unit": "iter/sec",
            "range": "stddev: 0.0000034217952430901334",
            "extra": "mean: 5.379901226373801 usec\nrounds: 26343"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestLimitsBenchmarks::test_fixed_window_test",
            "value": 477760.08427305013,
            "unit": "iter/sec",
            "range": "stddev: 7.448802959878361e-7",
            "extra": "mean: 2.093100769440752 usec\nrounds: 81215"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestProfilerOverhead::test_zerodep",
            "value": 4636.9453010609805,
            "unit": "iter/sec",
            "range": "stddev: 0.000015435736074916012",
            "extra": "mean: 215.65921853147367 usec\nrounds: 2741"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestProfilerOverhead::test_raw_cprofile",
            "value": 5263.000513541701,
            "unit": "iter/sec",
            "range": "stddev: 0.000010477756617352213",
            "extra": "mean: 190.00568163103912 usec\nrounds: 4388"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestProfilerOverhead::test_pyinstrument",
            "value": 3022.7344866277385,
            "unit": "iter/sec",
            "range": "stddev: 0.000033213856062017574",
            "extra": "mean: 330.82627813454855 usec\nrounds: 1697"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestOutputGeneration::test_zerodep_text",
            "value": 33190.014966691255,
            "unit": "iter/sec",
            "range": "stddev: 0.000003965696499619285",
            "extra": "mean: 30.129543508901016 usec\nrounds: 8217"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestOutputGeneration::test_zerodep_html",
            "value": 41142.08185320507,
            "unit": "iter/sec",
            "range": "stddev: 0.0000028563946914627457",
            "extra": "mean: 24.30601357432518 usec\nrounds: 10461"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestOutputGeneration::test_pyinstrument_text",
            "value": 136455.39167877473,
            "unit": "iter/sec",
            "range": "stddev: 0.000001409642585783087",
            "extra": "mean: 7.328402254372389 usec\nrounds: 12865"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestOutputGeneration::test_pyinstrument_html",
            "value": 6674.523265791534,
            "unit": "iter/sec",
            "range": "stddev: 0.000012548084286592844",
            "extra": "mean: 149.82343460022528 usec\nrounds: 2156"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingProfilerOverhead::test_zerodep_tracing",
            "value": 5142.95023192588,
            "unit": "iter/sec",
            "range": "stddev: 0.000009174225402588427",
            "extra": "mean: 194.44092493687813 usec\nrounds: 3104"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingProfilerOverhead::test_yappi",
            "value": 4348.80240807612,
            "unit": "iter/sec",
            "range": "stddev: 0.000031236180477501207",
            "extra": "mean: 229.94836420778958 usec\nrounds: 3023"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingOutputGeneration::test_zerodep_tracing_text",
            "value": 94423.24926829117,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016847128069151344",
            "extra": "mean: 10.590612034104359 usec\nrounds: 17450"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingOutputGeneration::test_zerodep_tracing_html_table",
            "value": 68724.39054463379,
            "unit": "iter/sec",
            "range": "stddev: 0.0000022026219487794023",
            "extra": "mean: 14.550874763313315 usec\nrounds: 19491"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingOutputGeneration::test_zerodep_tracing_html_flamegraph",
            "value": 59607.84098901297,
            "unit": "iter/sec",
            "range": "stddev: 0.000018562891200442104",
            "extra": "mean: 16.776316394085168 usec\nrounds: 14779"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestMultiThreadOverhead::test_zerodep_tracing_multithread",
            "value": 889.9295304011794,
            "unit": "iter/sec",
            "range": "stddev: 0.0015037419770493133",
            "extra": "mean: 1.1236844781959319 msec\nrounds: 688"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestMultiThreadOverhead::test_yappi_multithread",
            "value": 884.4161151781033,
            "unit": "iter/sec",
            "range": "stddev: 0.0013292172166550255",
            "extra": "mean: 1.1306894829687952 msec\nrounds: 822"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestFlatSearchPerformance::test_our_flat",
            "value": 446.10770213939963,
            "unit": "iter/sec",
            "range": "stddev: 0.00005603297322037536",
            "extra": "mean: 2.2416111517561745 msec\nrounds: 369"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestFlatSearchPerformance::test_faiss_flat",
            "value": 116319.79026515136,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013097134994338402",
            "extra": "mean: 8.596989366302129 usec\nrounds: 15611"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestIVFSearchPerformance::test_our_ivf",
            "value": 210.45914951519424,
            "unit": "iter/sec",
            "range": "stddev: 0.00040829032129346444",
            "extra": "mean: 4.751515922703111 msec\nrounds: 207"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestBuildPerformance::test_ivf_build_500",
            "value": 2.859957128498975,
            "unit": "iter/sec",
            "range": "stddev: 0.005450955605632596",
            "extra": "mean: 349.65559100000974 msec\nrounds: 5"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestHNSWSearchPerformance::test_our_ivf",
            "value": 219.5799962303475,
            "unit": "iter/sec",
            "range": "stddev: 0.00008217595359832004",
            "extra": "mean: 4.554148907767369 msec\nrounds: 206"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestHNSWSearchPerformance::test_hnswlib_hnsw",
            "value": 29317.401444980773,
            "unit": "iter/sec",
            "range": "stddev: 0.000005047030909433005",
            "extra": "mean: 34.109435035593954 usec\nrounds: 4972"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestHNSWBuildPerformance::test_our_ivf_build",
            "value": 0.08692067614055744,
            "unit": "iter/sec",
            "range": "stddev: 0.08103790317510688",
            "extra": "mean: 11.504742535400009 sec\nrounds: 5"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestHNSWBuildPerformance::test_hnswlib_build",
            "value": 13.563575834012633,
            "unit": "iter/sec",
            "range": "stddev: 0.005001382186112498",
            "extra": "mean: 73.72687057142814 msec\nrounds: 14"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestSpawnTeardown::test_ptyx",
            "value": 79.89626243019656,
            "unit": "iter/sec",
            "range": "stddev: 0.0005577080461572127",
            "extra": "mean: 12.51623004109455 msec\nrounds: 73"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestSpawnTeardown::test_ptyprocess",
            "value": 4.223906192246751,
            "unit": "iter/sec",
            "range": "stddev: 0.002423718948599044",
            "extra": "mean: 236.747682000032 msec\nrounds: 5"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestEchoRoundTrip::test_ptyx",
            "value": 77.86503300363617,
            "unit": "iter/sec",
            "range": "stddev: 0.0005948863659592465",
            "extra": "mean: 12.842735197367753 msec\nrounds: 76"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestEchoRoundTrip::test_ptyprocess",
            "value": 4.234717543614316,
            "unit": "iter/sec",
            "range": "stddev: 0.0003783551133490819",
            "extra": "mean: 236.1432586000774 msec\nrounds: 5"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestBulkOutput::test_ptyx",
            "value": 75.18308051227928,
            "unit": "iter/sec",
            "range": "stddev: 0.00036449560354893116",
            "extra": "mean: 13.30086494442955 msec\nrounds: 72"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestBulkOutput::test_ptyprocess",
            "value": 4.1978593538441435,
            "unit": "iter/sec",
            "range": "stddev: 0.0017638634259064423",
            "extra": "mean: 238.2166517999849 msec\nrounds: 5"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestRsaVerify::test_pyjwt",
            "value": 11520.372191061231,
            "unit": "iter/sec",
            "range": "stddev: 0.000007362610274281865",
            "extra": "mean: 86.80275111041202 usec\nrounds: 2258"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestRsaVerify::test_zerodep",
            "value": 11939.898656975332,
            "unit": "iter/sec",
            "range": "stddev: 0.000006978799409453261",
            "extra": "mean: 83.75280467023029 usec\nrounds: 1541"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestRsaPssVerify::test_pyjwt",
            "value": 10327.94525612582,
            "unit": "iter/sec",
            "range": "stddev: 0.00000948290188780773",
            "extra": "mean: 96.8246805342882 usec\nrounds: 3941"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestRsaPssVerify::test_zerodep",
            "value": 9133.018399134377,
            "unit": "iter/sec",
            "range": "stddev: 0.00000844079309408597",
            "extra": "mean: 109.4928266097416 usec\nrounds: 3991"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestEcdsaVerify::test_pyjwt",
            "value": 7551.865953286399,
            "unit": "iter/sec",
            "range": "stddev: 0.00001146978160523042",
            "extra": "mean: 132.41760462721442 usec\nrounds: 2939"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestEcdsaVerify::test_zerodep",
            "value": 6973.121859899369,
            "unit": "iter/sec",
            "range": "stddev: 0.000013852642351294936",
            "extra": "mean: 143.40779066987815 usec\nrounds: 2809"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestHmacVerify::test_pyjwt",
            "value": 15574.947145853315,
            "unit": "iter/sec",
            "range": "stddev: 0.000007658769008696884",
            "extra": "mean: 64.20567534742746 usec\nrounds: 3841"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestHmacVerify::test_zerodep",
            "value": 36274.21113350313,
            "unit": "iter/sec",
            "range": "stddev: 0.000004076088865806983",
            "extra": "mean: 27.567794550227795 usec\nrounds: 954"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestHmacSign::test_pyjwt",
            "value": 31343.891872686123,
            "unit": "iter/sec",
            "range": "stddev: 0.000004182750916197791",
            "extra": "mean: 31.90414272936622 usec\nrounds: 6614"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestHmacSign::test_zerodep",
            "value": 61916.03887565863,
            "unit": "iter/sec",
            "range": "stddev: 0.0000025372918663707465",
            "extra": "mean: 16.15090400095241 usec\nrounds: 16542"
          }
        ]
      }
    ]
  }
};
