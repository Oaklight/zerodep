window.BENCHMARK_DATA = {
  "lastUpdate": 1798095444004,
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
          "id": "62485bcd6ecf6cc51e4ba07907840b901b0f1c9f",
          "message": "release: v2026.12.24",
          "timestamp": "2026-12-24T06:36:05Z",
          "url": "https://github.com/Oaklight/zerodep/commit/62485bcd6ecf6cc51e4ba07907840b901b0f1c9f"
        },
        "date": 1798095441536,
        "tool": "pytest",
        "benches": [
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptSmall::test_pure_python",
            "value": 13106.561311730755,
            "unit": "iter/sec",
            "range": "stddev: 0.000004427037762138762",
            "extra": "mean: 76.29766314868345 usec\nrounds: 8526"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptSmall::test_openssl",
            "value": 156304.81285732315,
            "unit": "iter/sec",
            "range": "stddev: 0.00000144599108095294",
            "extra": "mean: 6.397755652686214 usec\nrounds: 1813"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptSmall::test_pycryptodome",
            "value": 107691.51711424752,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013515624323276",
            "extra": "mean: 9.285782453404593 usec\nrounds: 17302"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptMedium::test_pure_python",
            "value": 269.98121382748303,
            "unit": "iter/sec",
            "range": "stddev: 0.000046404274179424856",
            "extra": "mean: 3.7039614194748975 msec\nrounds: 267"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptMedium::test_openssl",
            "value": 141250.61236257138,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012548908489756849",
            "extra": "mean: 7.0796153253703 usec\nrounds: 9018"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptMedium::test_pycryptodome",
            "value": 101752.52730803398,
            "unit": "iter/sec",
            "range": "stddev: 0.000001545753742966395",
            "extra": "mean: 9.827765721953167 usec\nrounds: 19225"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptLarge::test_pure_python",
            "value": 4.283987502152235,
            "unit": "iter/sec",
            "range": "stddev: 0.0023814914154075785",
            "extra": "mean: 233.42738499998177 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptLarge::test_openssl",
            "value": 49978.71705823149,
            "unit": "iter/sec",
            "range": "stddev: 0.0000035300735314376684",
            "extra": "mean: 20.008516801959406 usec\nrounds: 8243"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbEncryptLarge::test_pycryptodome",
            "value": 46974.468861395704,
            "unit": "iter/sec",
            "range": "stddev: 0.0000021734247410453316",
            "extra": "mean: 21.28815980763147 usec\nrounds: 14774"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptSmall::test_pure_python",
            "value": 10120.556738076135,
            "unit": "iter/sec",
            "range": "stddev: 0.00000603632864088571",
            "extra": "mean: 98.80879341723791 usec\nrounds: 7019"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptSmall::test_openssl",
            "value": 153059.6150178409,
            "unit": "iter/sec",
            "range": "stddev: 9.378848894526747e-7",
            "extra": "mean: 6.53340203347198 usec\nrounds: 11213"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptSmall::test_pycryptodome",
            "value": 101544.84549474898,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014440072645758515",
            "extra": "mean: 9.847865690550599 usec\nrounds: 9493"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptMedium::test_pure_python",
            "value": 194.20756071290006,
            "unit": "iter/sec",
            "range": "stddev: 0.000031790108385373036",
            "extra": "mean: 5.149130117947957 msec\nrounds: 195"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptMedium::test_openssl",
            "value": 137780.74258162195,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010296315245598465",
            "extra": "mean: 7.257908335104198 usec\nrounds: 11193"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptMedium::test_pycryptodome",
            "value": 96047.39582454352,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015576757584856862",
            "extra": "mean: 10.41152642833513 usec\nrounds: 16422"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptLarge::test_pure_python",
            "value": 3.113811952992604,
            "unit": "iter/sec",
            "range": "stddev: 0.0012862169815454094",
            "extra": "mean: 321.14977240000826 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptLarge::test_openssl",
            "value": 55158.820763593285,
            "unit": "iter/sec",
            "range": "stddev: 0.000002118798931591635",
            "extra": "mean: 18.129466623043438 usec\nrounds: 9183"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestEcbDecryptLarge::test_pycryptodome",
            "value": 45656.57524407672,
            "unit": "iter/sec",
            "range": "stddev: 0.0000034250875393264556",
            "extra": "mean: 21.90265026787649 usec\nrounds: 14757"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptSmall::test_pure_python",
            "value": 12869.079205377038,
            "unit": "iter/sec",
            "range": "stddev: 0.000004024203506218208",
            "extra": "mean: 77.70563721312507 usec\nrounds: 9212"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptSmall::test_openssl",
            "value": 151164.3347985235,
            "unit": "iter/sec",
            "range": "stddev: 9.408684679527506e-7",
            "extra": "mean: 6.615317041105172 usec\nrounds: 19089"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptSmall::test_pycryptodome",
            "value": 93245.5163224262,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014992157779222877",
            "extra": "mean: 10.724376242844535 usec\nrounds: 16981"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptMedium::test_pure_python",
            "value": 262.37961018254583,
            "unit": "iter/sec",
            "range": "stddev: 0.00007366475470868867",
            "extra": "mean: 3.8112717649983097 msec\nrounds: 200"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptMedium::test_openssl",
            "value": 124938.21900437975,
            "unit": "iter/sec",
            "range": "stddev: 0.000001084033098777909",
            "extra": "mean: 8.003955938934464 usec\nrounds: 9691"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptMedium::test_pycryptodome",
            "value": 76708.8041473485,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015341759158163086",
            "extra": "mean: 13.03631325133317 usec\nrounds: 17462"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptLarge::test_pure_python",
            "value": 4.2026558014274205,
            "unit": "iter/sec",
            "range": "stddev: 0.0010145150286452295",
            "extra": "mean: 237.94477760000063 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptLarge::test_openssl",
            "value": 14719.49011099372,
            "unit": "iter/sec",
            "range": "stddev: 0.000003063989383101789",
            "extra": "mean: 67.93713589665163 usec\nrounds: 6321"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcEncryptLarge::test_pycryptodome",
            "value": 7446.846071340483,
            "unit": "iter/sec",
            "range": "stddev: 0.00000825096958141823",
            "extra": "mean: 134.28503697001932 usec\nrounds: 5572"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptSmall::test_pure_python",
            "value": 9802.748360536809,
            "unit": "iter/sec",
            "range": "stddev: 0.0000052685002529703805",
            "extra": "mean: 102.01220751781483 usec\nrounds: 7262"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptSmall::test_openssl",
            "value": 148782.94757744842,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011117985539629143",
            "extra": "mean: 6.721200354492599 usec\nrounds: 11829"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptSmall::test_pycryptodome",
            "value": 87457.38622788317,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013975034218220167",
            "extra": "mean: 11.434140020996647 usec\nrounds: 10377"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptMedium::test_pure_python",
            "value": 189.2028658112742,
            "unit": "iter/sec",
            "range": "stddev: 0.00009811785828170264",
            "extra": "mean: 5.285332205260985 msec\nrounds: 190"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptMedium::test_openssl",
            "value": 135771.9359920993,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010098353610734048",
            "extra": "mean: 7.365292338898307 usec\nrounds: 9424"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptMedium::test_pycryptodome",
            "value": 72691.09992379615,
            "unit": "iter/sec",
            "range": "stddev: 0.000001965815552983247",
            "extra": "mean: 13.756842323865294 usec\nrounds: 16185"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptLarge::test_pure_python",
            "value": 3.046199829036994,
            "unit": "iter/sec",
            "range": "stddev: 0.0005250249623364576",
            "extra": "mean: 328.27787280000393 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptLarge::test_openssl",
            "value": 55070.48229970458,
            "unit": "iter/sec",
            "range": "stddev: 0.000002185611503467381",
            "extra": "mean: 18.158548068596897 usec\nrounds: 9112"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCbcDecryptLarge::test_pycryptodome",
            "value": 7495.066771021664,
            "unit": "iter/sec",
            "range": "stddev: 0.000005904033497037859",
            "extra": "mean: 133.4210929069133 usec\nrounds: 5640"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptSmall::test_pure_python",
            "value": 12770.157053476561,
            "unit": "iter/sec",
            "range": "stddev: 0.0000041923945652354755",
            "extra": "mean: 78.30757255469766 usec\nrounds: 8628"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptSmall::test_openssl",
            "value": 137171.7946544478,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012998004190410501",
            "extra": "mean: 7.290128429967108 usec\nrounds: 10496"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptSmall::test_pycryptodome",
            "value": 79267.90522230395,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015772550126043948",
            "extra": "mean: 12.615446279241725 usec\nrounds: 14296"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptMedium::test_pure_python",
            "value": 261.1044287810134,
            "unit": "iter/sec",
            "range": "stddev: 0.000047657480893957056",
            "extra": "mean: 3.829885248092416 msec\nrounds: 262"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptMedium::test_openssl",
            "value": 128121.50608651235,
            "unit": "iter/sec",
            "range": "stddev: 0.000001111030670857794",
            "extra": "mean: 7.805090890242606 usec\nrounds: 19122"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptMedium::test_pycryptodome",
            "value": 70847.96348032763,
            "unit": "iter/sec",
            "range": "stddev: 0.0000020979836622507348",
            "extra": "mean: 14.114731756229947 usec\nrounds: 14498"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptLarge::test_pure_python",
            "value": 4.109947476934578,
            "unit": "iter/sec",
            "range": "stddev: 0.0008543172701446398",
            "extra": "mean: 243.31211179999173 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptLarge::test_openssl",
            "value": 39412.57544182145,
            "unit": "iter/sec",
            "range": "stddev: 0.000014255029908972476",
            "extra": "mean: 25.372612390584365 usec\nrounds: 4342"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestCtrEncryptLarge::test_pycryptodome",
            "value": 11074.652048702164,
            "unit": "iter/sec",
            "range": "stddev: 0.000006733195272863121",
            "extra": "mean: 90.29629062857913 usec\nrounds: 6861"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptSmall::test_pure_python",
            "value": 3893.0380618460063,
            "unit": "iter/sec",
            "range": "stddev: 0.000024902015552176544",
            "extra": "mean: 256.8687960697252 usec\nrounds: 3256"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptSmall::test_openssl",
            "value": 110800.80469138458,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011499022282712712",
            "extra": "mean: 9.025205212049837 usec\nrounds: 7675"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptSmall::test_pycryptodome",
            "value": 17457.51754469285,
            "unit": "iter/sec",
            "range": "stddev: 0.000004382040980447965",
            "extra": "mean: 57.281912931773256 usec\nrounds: 6581"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptMedium::test_pure_python",
            "value": 176.8627549203511,
            "unit": "iter/sec",
            "range": "stddev: 0.0002764251929047771",
            "extra": "mean: 5.654101681557222 msec\nrounds: 179"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptMedium::test_openssl",
            "value": 100338.23076331185,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011881858974630004",
            "extra": "mean: 9.96629093808623 usec\nrounds: 8971"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptMedium::test_pycryptodome",
            "value": 16948.191974084468,
            "unit": "iter/sec",
            "range": "stddev: 0.000004369622351104723",
            "extra": "mean: 59.00334392772416 usec\nrounds: 6859"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptLarge::test_pure_python",
            "value": 2.899197681020449,
            "unit": "iter/sec",
            "range": "stddev: 0.0015649762083570207",
            "extra": "mean: 344.92301319999115 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptLarge::test_openssl",
            "value": 34346.053990679255,
            "unit": "iter/sec",
            "range": "stddev: 0.000002716817806089293",
            "extra": "mean: 29.115426193395532 usec\nrounds: 5826"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmEncryptLarge::test_pycryptodome",
            "value": 6710.030742172229,
            "unit": "iter/sec",
            "range": "stddev: 0.000010878369907207268",
            "extra": "mean: 149.03061378169951 usec\nrounds: 4223"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptSmall::test_pure_python",
            "value": 4002.069733141563,
            "unit": "iter/sec",
            "range": "stddev: 0.00000771619569934324",
            "extra": "mean: 249.8707085783374 usec\nrounds: 3404"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptSmall::test_openssl",
            "value": 111463.89916168673,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014964736244619275",
            "extra": "mean: 8.971514611645024 usec\nrounds: 13072"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptSmall::test_pycryptodome",
            "value": 13324.756312628902,
            "unit": "iter/sec",
            "range": "stddev: 0.000005927396962580529",
            "extra": "mean: 75.04827679679384 usec\nrounds: 2547"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptMedium::test_pure_python",
            "value": 177.11294031700618,
            "unit": "iter/sec",
            "range": "stddev: 0.00020457653349195066",
            "extra": "mean: 5.646114836161304 msec\nrounds: 177"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptMedium::test_openssl",
            "value": 102230.49378555505,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012752118518574042",
            "extra": "mean: 9.781817175779874 usec\nrounds: 16349"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptMedium::test_pycryptodome",
            "value": 13242.480605913293,
            "unit": "iter/sec",
            "range": "stddev: 0.000005803619479104763",
            "extra": "mean: 75.51455273066136 usec\nrounds: 5585"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptLarge::test_pure_python",
            "value": 2.8536257015012776,
            "unit": "iter/sec",
            "range": "stddev: 0.002481236806682162",
            "extra": "mean: 350.4313826000043 msec\nrounds: 5"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptLarge::test_openssl",
            "value": 34288.67148499744,
            "unit": "iter/sec",
            "range": "stddev: 0.000002562136158940745",
            "extra": "mean: 29.164151210627594 usec\nrounds: 7850"
          },
          {
            "name": "aes/test_aes_benchmark.py::TestGcmDecryptLarge::test_pycryptodome",
            "value": 6048.20495204897,
            "unit": "iter/sec",
            "range": "stddev: 0.000012269948217533191",
            "extra": "mean: 165.3383124295791 usec\nrounds: 3556"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestSingleInsertSelect::test_zerodep",
            "value": 637.7000633809129,
            "unit": "iter/sec",
            "range": "stddev: 0.00048769379251170603",
            "extra": "mean: 1.56813533104932 msec\nrounds: 583"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestSingleInsertSelect::test_aiosqlite",
            "value": 603.9767063572443,
            "unit": "iter/sec",
            "range": "stddev: 0.00031726225451159947",
            "extra": "mean: 1.6556929919222962 msec\nrounds: 619"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestBulkInsert::test_zerodep",
            "value": 463.7058479707431,
            "unit": "iter/sec",
            "range": "stddev: 0.00039316983368369957",
            "extra": "mean: 2.1565395484576544 msec\nrounds: 454"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestBulkInsert::test_aiosqlite",
            "value": 440.09279379727934,
            "unit": "iter/sec",
            "range": "stddev: 0.0004368380988958607",
            "extra": "mean: 2.2722480669852363 msec\nrounds: 418"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestBulkSelect::test_zerodep",
            "value": 984.068494892917,
            "unit": "iter/sec",
            "range": "stddev: 0.00020175271354918637",
            "extra": "mean: 1.0161894270467593 msec\nrounds: 843"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestBulkSelect::test_aiosqlite",
            "value": 908.6739922517528,
            "unit": "iter/sec",
            "range": "stddev: 0.0001808584467580387",
            "extra": "mean: 1.1005047008354838 msec\nrounds: 839"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestCursorIteration::test_zerodep",
            "value": 21.161706942891445,
            "unit": "iter/sec",
            "range": "stddev: 0.004958473917615668",
            "extra": "mean: 47.255167208329375 msec\nrounds: 24"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestCursorIteration::test_aiosqlite",
            "value": 451.2380029566834,
            "unit": "iter/sec",
            "range": "stddev: 0.00025603678212845056",
            "extra": "mean: 2.2161254004485857 msec\nrounds: 447"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestExecuteInsert::test_zerodep",
            "value": 159.57220202735317,
            "unit": "iter/sec",
            "range": "stddev: 0.0005797519551291806",
            "extra": "mean: 6.266755658536218 msec\nrounds: 164"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestExecuteInsert::test_aiosqlite",
            "value": 146.12488448682663,
            "unit": "iter/sec",
            "range": "stddev: 0.0007788130791809173",
            "extra": "mean: 6.843461355072287 msec\nrounds: 138"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeRowInsert::test_zerodep",
            "value": 87.6091884743496,
            "unit": "iter/sec",
            "range": "stddev: 0.001160352773244792",
            "extra": "mean: 11.414327850928355 msec\nrounds: 161"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeRowInsert::test_aiosqlite",
            "value": 93.871427384871,
            "unit": "iter/sec",
            "range": "stddev: 0.0006265618990802365",
            "extra": "mean: 10.65286880000258 msec\nrounds: 165"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeRowSelect::test_zerodep",
            "value": 584.0014398291113,
            "unit": "iter/sec",
            "range": "stddev: 0.0003071902748522193",
            "extra": "mean: 1.712324545454232 msec\nrounds: 550"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeRowSelect::test_aiosqlite",
            "value": 570.5493274416949,
            "unit": "iter/sec",
            "range": "stddev: 0.00023138361235351763",
            "extra": "mean: 1.7526968342666063 msec\nrounds: 537"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeResultFetchall::test_zerodep",
            "value": 180.74222207295932,
            "unit": "iter/sec",
            "range": "stddev: 0.00046740322519359557",
            "extra": "mean: 5.532741539474572 msec\nrounds: 152"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeResultFetchall::test_aiosqlite",
            "value": 177.93075077512717,
            "unit": "iter/sec",
            "range": "stddev: 0.00027516335110920896",
            "extra": "mean: 5.6201640000037 msec\nrounds: 175"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeResultIteration::test_zerodep",
            "value": 2.0189839472006628,
            "unit": "iter/sec",
            "range": "stddev: 0.02804586456303559",
            "extra": "mean: 495.2986384000269 msec\nrounds: 5"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestLargeResultIteration::test_aiosqlite",
            "value": 64.85529063609128,
            "unit": "iter/sec",
            "range": "stddev: 0.0007845930315643477",
            "extra": "mean: 15.41894254411853 msec\nrounds: 68"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestConcurrentTasks::test_zerodep",
            "value": 7.317768369881741,
            "unit": "iter/sec",
            "range": "stddev: 0.0007768235191250447",
            "extra": "mean: 136.65368312500448 msec\nrounds: 8"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestConcurrentTasks::test_aiosqlite",
            "value": 7.3058170849843584,
            "unit": "iter/sec",
            "range": "stddev: 0.0007207823974567774",
            "extra": "mean: 136.877229250004 msec\nrounds: 8"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestMixedReadWrite::test_zerodep",
            "value": 35.31286659813098,
            "unit": "iter/sec",
            "range": "stddev: 0.0019131302247907738",
            "extra": "mean: 28.31829008333544 msec\nrounds: 36"
          },
          {
            "name": "aiosqlite/test_aiosqlite_benchmark.py::TestMixedReadWrite::test_aiosqlite",
            "value": 32.64501775861251,
            "unit": "iter/sec",
            "range": "stddev: 0.002109367904705838",
            "extra": "mean: 30.63254574999203 msec\nrounds: 36"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeShort::test_zerodep",
            "value": 424.84404095628645,
            "unit": "iter/sec",
            "range": "stddev: 0.00006139818929145019",
            "extra": "mean: 2.353804934509822 msec\nrounds: 397"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeShort::test_qrcode",
            "value": 585.2308632305184,
            "unit": "iter/sec",
            "range": "stddev: 0.000054042315473840324",
            "extra": "mean: 1.7087273806441527 msec\nrounds: 465"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeURL::test_zerodep",
            "value": 187.3706436683604,
            "unit": "iter/sec",
            "range": "stddev: 0.0002990515955350644",
            "extra": "mean: 5.3370153425419495 msec\nrounds: 181"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeURL::test_qrcode",
            "value": 208.94606250077723,
            "unit": "iter/sec",
            "range": "stddev: 0.0000708758558314689",
            "extra": "mean: 4.785924118557057 msec\nrounds: 194"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeLong::test_zerodep",
            "value": 90.77518961884614,
            "unit": "iter/sec",
            "range": "stddev: 0.00027116281110766034",
            "extra": "mean: 11.01622595555985 msec\nrounds: 90"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeLong::test_qrcode",
            "value": 88.86608815861834,
            "unit": "iter/sec",
            "range": "stddev: 0.0002797316194535374",
            "extra": "mean: 11.252886457825012 msec\nrounds: 83"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeNumeric::test_zerodep",
            "value": 236.97443007025745,
            "unit": "iter/sec",
            "range": "stddev: 0.00010898607621216686",
            "extra": "mean: 4.219864563883635 msec\nrounds: 227"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeNumeric::test_qrcode",
            "value": 229.050627414754,
            "unit": "iter/sec",
            "range": "stddev: 0.0004960702193277014",
            "extra": "mean: 4.365847023807744 msec\nrounds: 252"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeBinary::test_zerodep",
            "value": 28.96510657609967,
            "unit": "iter/sec",
            "range": "stddev: 0.0002712027605056064",
            "extra": "mean: 34.52429899999547 msec\nrounds: 29"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeBinary::test_qrcode",
            "value": 23.297409451732378,
            "unit": "iter/sec",
            "range": "stddev: 0.0008935302111981295",
            "extra": "mean: 42.923227239998596 msec\nrounds: 25"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeHighEcc::test_zerodep",
            "value": 155.96391982548127,
            "unit": "iter/sec",
            "range": "stddev: 0.00020118079636232935",
            "extra": "mean: 6.411739337655584 msec\nrounds: 154"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeHighEcc::test_qrcode",
            "value": 169.60060541930002,
            "unit": "iter/sec",
            "range": "stddev: 0.000060740531742979494",
            "extra": "mean: 5.8962053674733115 msec\nrounds: 166"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeLargeData::test_zerodep",
            "value": 28.548145435299354,
            "unit": "iter/sec",
            "range": "stddev: 0.00023012868612488498",
            "extra": "mean: 35.02854510344182 msec\nrounds: 29"
          },
          {
            "name": "qr/test_qr_benchmark.py::TestEncodeLargeData::test_qrcode",
            "value": 21.110514038465283,
            "unit": "iter/sec",
            "range": "stddev: 0.0018032100106601685",
            "extra": "mean: 47.36976078260855 msec\nrounds: 23"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncGet::test_zerodep",
            "value": 1545.5920356439972,
            "unit": "iter/sec",
            "range": "stddev: 0.000046749759026572656",
            "extra": "mean: 647.0012635535696 usec\nrounds: 664"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncGet::test_httpx",
            "value": 162.48765457709808,
            "unit": "iter/sec",
            "range": "stddev: 0.001280868260259732",
            "extra": "mean: 6.1543137083409265 msec\nrounds: 24"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncPostJSON::test_zerodep",
            "value": 1295.512108009937,
            "unit": "iter/sec",
            "range": "stddev: 0.0001652303421833404",
            "extra": "mean: 771.8955259600936 usec\nrounds: 1040"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncPostJSON::test_httpx",
            "value": 158.25101818705465,
            "unit": "iter/sec",
            "range": "stddev: 0.0015740111058780795",
            "extra": "mean: 6.319074666666521 msec\nrounds: 159"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncClientGet::test_zerodep",
            "value": 1523.9695504566905,
            "unit": "iter/sec",
            "range": "stddev: 0.00016847918738527459",
            "extra": "mean: 656.1810895108293 usec\nrounds: 1430"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncClientGet::test_httpx",
            "value": 1000.3390859346604,
            "unit": "iter/sec",
            "range": "stddev: 0.00020904808979566313",
            "extra": "mean: 999.661029005636 usec\nrounds: 862"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncGet::test_zerodep",
            "value": 877.7833635468472,
            "unit": "iter/sec",
            "range": "stddev: 0.00029460171754791623",
            "extra": "mean: 1.1392332567791141 msec\nrounds: 553"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncGet::test_httpx",
            "value": 56.915006259984764,
            "unit": "iter/sec",
            "range": "stddev: 0.0019500559972355116",
            "extra": "mean: 17.570058684208032 msec\nrounds: 57"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncPostJSON::test_zerodep",
            "value": 712.7206847381354,
            "unit": "iter/sec",
            "range": "stddev: 0.0005044124185810257",
            "extra": "mean: 1.403074193598598 msec\nrounds: 656"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncPostJSON::test_httpx",
            "value": 58.01182342845003,
            "unit": "iter/sec",
            "range": "stddev: 0.001537380428927253",
            "extra": "mean: 17.23786533332069 msec\nrounds: 60"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncStreaming::test_zerodep",
            "value": 1478.2512740701945,
            "unit": "iter/sec",
            "range": "stddev: 0.000041333478581165534",
            "extra": "mean: 676.4749792818478 usec\nrounds: 1255"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncStreaming::test_httpx",
            "value": 161.8214665318491,
            "unit": "iter/sec",
            "range": "stddev: 0.001738010265721344",
            "extra": "mean: 6.179649841470098 msec\nrounds: 164"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncStreaming::test_zerodep",
            "value": 819.3120107404891,
            "unit": "iter/sec",
            "range": "stddev: 0.000252984815231075",
            "extra": "mean: 1.2205362388087124 msec\nrounds: 670"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncStreaming::test_httpx",
            "value": 57.09479718951287,
            "unit": "iter/sec",
            "range": "stddev: 0.002322514857334003",
            "extra": "mean: 17.514730749996943 msec\nrounds: 60"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncFileUpload::test_zerodep",
            "value": 882.7919673860938,
            "unit": "iter/sec",
            "range": "stddev: 0.0002716961346575504",
            "extra": "mean: 1.1327697089960547 msec\nrounds: 756"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncFileUpload::test_httpx",
            "value": 141.92039056103457,
            "unit": "iter/sec",
            "range": "stddev: 0.0017442937872225665",
            "extra": "mean: 7.046203833338085 msec\nrounds: 102"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncFileUpload::test_zerodep",
            "value": 654.3578202891623,
            "unit": "iter/sec",
            "range": "stddev: 0.00023258190695148902",
            "extra": "mean: 1.528215861404541 msec\nrounds: 570"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncFileUpload::test_httpx",
            "value": 55.57041863854878,
            "unit": "iter/sec",
            "range": "stddev: 0.0016528307893825158",
            "extra": "mean: 17.995185649119936 msec\nrounds: 57"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncGzipDecompression::test_zerodep",
            "value": 1390.4052478358824,
            "unit": "iter/sec",
            "range": "stddev: 0.0002270369308793995",
            "extra": "mean: 719.2147768116278 usec\nrounds: 1035"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncGzipDecompression::test_httpx",
            "value": 159.64020896349157,
            "unit": "iter/sec",
            "range": "stddev: 0.0017568013123785758",
            "extra": "mean: 6.264086012495085 msec\nrounds: 160"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncClientGet::test_zerodep",
            "value": 878.3813729838821,
            "unit": "iter/sec",
            "range": "stddev: 0.000058451080929706",
            "extra": "mean: 1.1384576571825251 msec\nrounds: 703"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncClientGet::test_httpx",
            "value": 57.97389515878992,
            "unit": "iter/sec",
            "range": "stddev: 0.0019312132780683483",
            "extra": "mean: 17.249142864404917 msec\nrounds: 59"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5Get::test_zerodep",
            "value": 778.5738749988589,
            "unit": "iter/sec",
            "range": "stddev: 0.0002522519226159645",
            "extra": "mean: 1.2843996338837669 msec\nrounds: 549"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5Get::test_httpx",
            "value": 82.42387737348332,
            "unit": "iter/sec",
            "range": "stddev: 0.002058763716612965",
            "extra": "mean: 12.132406674691467 msec\nrounds: 83"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5PostJSON::test_zerodep",
            "value": 23.642416791802646,
            "unit": "iter/sec",
            "range": "stddev: 0.0011062395940239975",
            "extra": "mean: 42.29686029165691 msec\nrounds: 24"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5PostJSON::test_httpx",
            "value": 82.18857834455052,
            "unit": "iter/sec",
            "range": "stddev: 0.001749982468331365",
            "extra": "mean: 12.167140740746303 msec\nrounds: 81"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncSocks5Get::test_zerodep",
            "value": 521.0322103270889,
            "unit": "iter/sec",
            "range": "stddev: 0.0002539739808295538",
            "extra": "mean: 1.9192671396884065 msec\nrounds: 451"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestAsyncSocks5Get::test_httpx",
            "value": 41.74258714243178,
            "unit": "iter/sec",
            "range": "stddev: 0.0018451157818306393",
            "extra": "mean: 23.956349341449645 msec\nrounds: 41"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5Streaming::test_zerodep",
            "value": 780.7714749760914,
            "unit": "iter/sec",
            "range": "stddev: 0.00025662549894170963",
            "extra": "mean: 1.2807844959123562 msec\nrounds: 734"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestSyncSocks5Streaming::test_httpx",
            "value": 83.04925523887721,
            "unit": "iter/sec",
            "range": "stddev: 0.0017960805701264485",
            "extra": "mean: 12.041047172833377 msec\nrounds: 81"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncGet::test_zerodep[N=10]",
            "value": 108.66420976485853,
            "unit": "iter/sec",
            "range": "stddev: 0.0009121396944584321",
            "extra": "mean: 9.202662055555619 msec\nrounds: 72"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncGet::test_zerodep[N=50]",
            "value": 24.89774382496514,
            "unit": "iter/sec",
            "range": "stddev: 0.002012446676278251",
            "extra": "mean: 40.16428183333195 msec\nrounds: 24"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncGet::test_httpx[N=10]",
            "value": 10.597262453702472,
            "unit": "iter/sec",
            "range": "stddev: 0.009724270804717838",
            "extra": "mean: 94.36399299996765 msec\nrounds: 10"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncGet::test_httpx[N=50]",
            "value": 2.6980140850753833,
            "unit": "iter/sec",
            "range": "stddev: 0.0023220232321139738",
            "extra": "mean: 370.6429871999944 msec\nrounds: 5"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConnectionPoolReuse::test_zerodep",
            "value": 15.086091216881412,
            "unit": "iter/sec",
            "range": "stddev: 0.002898193330512582",
            "extra": "mean: 66.28622256247496 msec\nrounds: 16"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConnectionPoolReuse::test_httpx",
            "value": 9.549280939287508,
            "unit": "iter/sec",
            "range": "stddev: 0.003530901200419824",
            "extra": "mean: 104.719926700011 msec\nrounds: 10"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncPost::test_zerodep",
            "value": 99.99369332695852,
            "unit": "iter/sec",
            "range": "stddev: 0.0007944245968578628",
            "extra": "mean: 10.000630707080782 msec\nrounds: 99"
          },
          {
            "name": "httpclient/test_httpclient_benchmark.py::TestConcurrentAsyncPost::test_httpx",
            "value": 11.162071413794317,
            "unit": "iter/sec",
            "range": "stddev: 0.0046460942207963134",
            "extra": "mean: 89.58910608331887 msec\nrounds: 12"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseSmall::test_zerodep",
            "value": 36157.115786175105,
            "unit": "iter/sec",
            "range": "stddev: 0.0000038834754133151876",
            "extra": "mean: 27.65707325533847 usec\nrounds: 15794"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseSmall::test_python_dotenv",
            "value": 770.6606071886483,
            "unit": "iter/sec",
            "range": "stddev: 0.0000543023746309019",
            "extra": "mean: 1.297588057144865 msec\nrounds: 630"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseMedium::test_zerodep",
            "value": 5150.708146713983,
            "unit": "iter/sec",
            "range": "stddev: 0.000008660806869543803",
            "extra": "mean: 194.1480611045636 usec\nrounds: 3093"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseMedium::test_python_dotenv",
            "value": 147.00701162446356,
            "unit": "iter/sec",
            "range": "stddev: 0.00010765838478096035",
            "extra": "mean: 6.802396626866668 msec\nrounds: 134"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseLarge::test_zerodep",
            "value": 727.6213630552487,
            "unit": "iter/sec",
            "range": "stddev: 0.000030970016691123754",
            "extra": "mean: 1.3743411762967568 msec\nrounds: 675"
          },
          {
            "name": "dotenv/test_dotenv_benchmark.py::TestParseLarge::test_python_dotenv",
            "value": 14.573613819863835,
            "unit": "iter/sec",
            "range": "stddev: 0.0017773253316266406",
            "extra": "mean: 68.61716060000163 msec\nrounds: 15"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadSmall::test_zerodep",
            "value": 26011.670655046684,
            "unit": "iter/sec",
            "range": "stddev: 0.000003270701904624095",
            "extra": "mean: 38.444281924889886 usec\nrounds: 13610"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadSmall::test_pyyaml",
            "value": 3378.7369175594986,
            "unit": "iter/sec",
            "range": "stddev: 0.000015306270156948247",
            "extra": "mean: 295.96858956462097 usec\nrounds: 2032"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadMedium::test_zerodep",
            "value": 3800.8631618976387,
            "unit": "iter/sec",
            "range": "stddev: 0.000011475772804205096",
            "extra": "mean: 263.0981325570097 usec\nrounds: 2663"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadMedium::test_pyyaml",
            "value": 522.9955006810724,
            "unit": "iter/sec",
            "range": "stddev: 0.00010921659916586408",
            "extra": "mean: 1.9120623383905733 msec\nrounds: 461"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadLarge::test_zerodep",
            "value": 177.4622717675062,
            "unit": "iter/sec",
            "range": "stddev: 0.00006752155084984403",
            "extra": "mean: 5.6350005555552825 msec\nrounds: 162"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestLoadLarge::test_pyyaml",
            "value": 21.521636692709635,
            "unit": "iter/sec",
            "range": "stddev: 0.02728634433193836",
            "extra": "mean: 46.46486762499554 msec\nrounds: 24"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpSmall::test_zerodep",
            "value": 51967.5156211205,
            "unit": "iter/sec",
            "range": "stddev: 0.000002391103666402242",
            "extra": "mean: 19.242790193987698 usec\nrounds: 16520"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpSmall::test_pyyaml",
            "value": 5667.432262220668,
            "unit": "iter/sec",
            "range": "stddev: 0.00000833735041321831",
            "extra": "mean: 176.44674937996882 usec\nrounds: 2414"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpMedium::test_zerodep",
            "value": 8107.106847795032,
            "unit": "iter/sec",
            "range": "stddev: 0.00000677392128195123",
            "extra": "mean: 123.34856549620775 usec\nrounds: 5611"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpMedium::test_pyyaml",
            "value": 1006.9610235511183,
            "unit": "iter/sec",
            "range": "stddev: 0.000031788494945892716",
            "extra": "mean: 993.0870973271938 usec\nrounds: 822"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpLarge::test_zerodep",
            "value": 382.0317388376191,
            "unit": "iter/sec",
            "range": "stddev: 0.00005412075318765066",
            "extra": "mean: 2.617583562671073 msec\nrounds: 359"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestDumpLarge::test_pyyaml",
            "value": 48.444281715641466,
            "unit": "iter/sec",
            "range": "stddev: 0.0004628772321095875",
            "extra": "mean: 20.64227117391906 msec\nrounds: 46"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadGithubActions::test_zerodep",
            "value": 1090.3582112431384,
            "unit": "iter/sec",
            "range": "stddev: 0.00003761873540099275",
            "extra": "mean: 917.1297924742372 usec\nrounds: 983"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadGithubActions::test_pyyaml",
            "value": 153.7977412293165,
            "unit": "iter/sec",
            "range": "stddev: 0.00015156680802388647",
            "extra": "mean: 6.502046076924976 msec\nrounds: 143"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadDockerCompose::test_zerodep",
            "value": 904.4913359948431,
            "unit": "iter/sec",
            "range": "stddev: 0.0000216311720232815",
            "extra": "mean: 1.1055937853734195 msec\nrounds: 834"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadDockerCompose::test_pyyaml",
            "value": 134.71168972664847,
            "unit": "iter/sec",
            "range": "stddev: 0.0000849255602658805",
            "extra": "mean: 7.423260758061602 msec\nrounds: 124"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadK8sDeployment::test_zerodep",
            "value": 448.64763404645896,
            "unit": "iter/sec",
            "range": "stddev: 0.00002594215575392158",
            "extra": "mean: 2.2289207032716605 msec\nrounds: 428"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureLoadK8sDeployment::test_pyyaml",
            "value": 61.37104925355005,
            "unit": "iter/sec",
            "range": "stddev: 0.00029185660885518914",
            "extra": "mean: 16.294327898298956 msec\nrounds: 59"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpGithubActions::test_zerodep",
            "value": 2160.5634227450532,
            "unit": "iter/sec",
            "range": "stddev: 0.000019424667918494922",
            "extra": "mean: 462.84223340663306 usec\nrounds: 1838"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpGithubActions::test_pyyaml",
            "value": 292.7051339819416,
            "unit": "iter/sec",
            "range": "stddev: 0.00007260703975505345",
            "extra": "mean: 3.416407448670493 msec\nrounds: 263"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpDockerCompose::test_zerodep",
            "value": 2012.0141705772648,
            "unit": "iter/sec",
            "range": "stddev: 0.000017536391171858485",
            "extra": "mean: 497.0143921566373 usec\nrounds: 1836"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpDockerCompose::test_pyyaml",
            "value": 265.37625341202374,
            "unit": "iter/sec",
            "range": "stddev: 0.00007050531651218081",
            "extra": "mean: 3.76823467489157 msec\nrounds: 243"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpK8sDeployment::test_zerodep",
            "value": 1248.3272428392738,
            "unit": "iter/sec",
            "range": "stddev: 0.000028115017785722017",
            "extra": "mean: 801.0719991382526 usec\nrounds: 1162"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestFixtureDumpK8sDeployment::test_pyyaml",
            "value": 166.0283404748872,
            "unit": "iter/sec",
            "range": "stddev: 0.00008725461931648335",
            "extra": "mean: 6.023068092710691 msec\nrounds: 151"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[100B]",
            "value": 27561.32360994027,
            "unit": "iter/sec",
            "range": "stddev: 0.0000026461711396412266",
            "extra": "mean: 36.282727714838046 usec\nrounds: 16233"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[500B]",
            "value": 5830.2074367214245,
            "unit": "iter/sec",
            "range": "stddev: 0.000007980841358315181",
            "extra": "mean: 171.52048376555584 usec\nrounds: 5205"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[1KB]",
            "value": 2917.907774019801,
            "unit": "iter/sec",
            "range": "stddev: 0.000009786700017673946",
            "extra": "mean: 342.71131147588284 usec\nrounds: 2623"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[5KB]",
            "value": 578.0978822127494,
            "unit": "iter/sec",
            "range": "stddev: 0.000050510169703801876",
            "extra": "mean: 1.729810869004332 msec\nrounds: 542"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[10KB]",
            "value": 272.82333179010095,
            "unit": "iter/sec",
            "range": "stddev: 0.0007192198718268104",
            "extra": "mean: 3.6653756606467915 msec\nrounds: 277"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[50KB]",
            "value": 51.401747733184784,
            "unit": "iter/sec",
            "range": "stddev: 0.0001997816640447662",
            "extra": "mean: 19.454591411770295 msec\nrounds: 51"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[100KB]",
            "value": 25.92715684909878,
            "unit": "iter/sec",
            "range": "stddev: 0.000723835136441211",
            "extra": "mean: 38.569597346141705 msec\nrounds: 26"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_zerodep[500KB]",
            "value": 4.508229557113142,
            "unit": "iter/sec",
            "range": "stddev: 0.06293681360033715",
            "extra": "mean: 221.8165661999592 msec\nrounds: 5"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[100B]",
            "value": 4117.514066099501,
            "unit": "iter/sec",
            "range": "stddev: 0.00001179780184448839",
            "extra": "mean: 242.8649869670742 usec\nrounds: 2839"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[500B]",
            "value": 936.8217811140354,
            "unit": "iter/sec",
            "range": "stddev: 0.00007350828457588835",
            "extra": "mean: 1.0674388876941303 msec\nrounds: 837"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[1KB]",
            "value": 450.4858394225571,
            "unit": "iter/sec",
            "range": "stddev: 0.0002632874458273001",
            "extra": "mean: 2.2198256026911363 msec\nrounds: 297"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[5KB]",
            "value": 95.27683426698887,
            "unit": "iter/sec",
            "range": "stddev: 0.0006257247254736641",
            "extra": "mean: 10.495730758620262 msec\nrounds: 87"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[10KB]",
            "value": 47.140663772685755,
            "unit": "iter/sec",
            "range": "stddev: 0.00033054743716901783",
            "extra": "mean: 21.21310817391205 msec\nrounds: 46"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[50KB]",
            "value": 8.197020489286803,
            "unit": "iter/sec",
            "range": "stddev: 0.041936962634130104",
            "extra": "mean: 121.99554719998105 msec\nrounds: 10"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[100KB]",
            "value": 4.155780899893321,
            "unit": "iter/sec",
            "range": "stddev: 0.061818424052542106",
            "extra": "mean: 240.628662600011 msec\nrounds: 5"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_load_pyyaml[500KB]",
            "value": 0.7709290456230444,
            "unit": "iter/sec",
            "range": "stddev: 0.08169562721327843",
            "extra": "mean: 1.297136235400012 sec\nrounds: 5"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[100B]",
            "value": 44059.272518208665,
            "unit": "iter/sec",
            "range": "stddev: 0.0000021460496780960784",
            "extra": "mean: 22.696697944495643 usec\nrounds: 20238"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[500B]",
            "value": 9590.39183081977,
            "unit": "iter/sec",
            "range": "stddev: 0.000004573285556605218",
            "extra": "mean: 104.27102642317398 usec\nrounds: 8326"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[1KB]",
            "value": 4789.060625338097,
            "unit": "iter/sec",
            "range": "stddev: 0.0000067326122878126035",
            "extra": "mean: 208.8092171373174 usec\nrounds: 4435"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[5KB]",
            "value": 956.0056859447787,
            "unit": "iter/sec",
            "range": "stddev: 0.0000701163791949715",
            "extra": "mean: 1.0460188832577324 msec\nrounds: 908"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[10KB]",
            "value": 507.2087414692061,
            "unit": "iter/sec",
            "range": "stddev: 0.00016961599799536088",
            "extra": "mean: 1.9715748531922979 msec\nrounds: 470"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[50KB]",
            "value": 96.73917295022225,
            "unit": "iter/sec",
            "range": "stddev: 0.0002455832030554766",
            "extra": "mean: 10.337074108691793 msec\nrounds: 92"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[100KB]",
            "value": 47.54674854267967,
            "unit": "iter/sec",
            "range": "stddev: 0.0002046904933750742",
            "extra": "mean: 21.031932374983835 msec\nrounds: 48"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_zerodep[500KB]",
            "value": 9.439446546975393,
            "unit": "iter/sec",
            "range": "stddev: 0.0008019812322264737",
            "extra": "mean: 105.93841439998641 msec\nrounds: 10"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[100B]",
            "value": 6531.418576469242,
            "unit": "iter/sec",
            "range": "stddev: 0.00002968542990506223",
            "extra": "mean: 153.1060960635263 usec\nrounds: 4039"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[500B]",
            "value": 1617.8741899296995,
            "unit": "iter/sec",
            "range": "stddev: 0.0000373736799693499",
            "extra": "mean: 618.0950324965951 usec\nrounds: 1354"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[1KB]",
            "value": 840.7024731685127,
            "unit": "iter/sec",
            "range": "stddev: 0.00004141428612528296",
            "extra": "mean: 1.1894814538026905 msec\nrounds: 736"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[5KB]",
            "value": 176.1992416723358,
            "unit": "iter/sec",
            "range": "stddev: 0.0001303832961365888",
            "extra": "mean: 5.67539332467516 msec\nrounds: 154"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[10KB]",
            "value": 85.14453218167428,
            "unit": "iter/sec",
            "range": "stddev: 0.0001984605782922205",
            "extra": "mean: 11.744735385547525 msec\nrounds: 83"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[50KB]",
            "value": 14.886983824726123,
            "unit": "iter/sec",
            "range": "stddev: 0.03180866983856359",
            "extra": "mean: 67.1727740000011 msec\nrounds: 17"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[100KB]",
            "value": 8.375921793461137,
            "unit": "iter/sec",
            "range": "stddev: 0.001131293767098404",
            "extra": "mean: 119.38984444442566 msec\nrounds: 9"
          },
          {
            "name": "yaml/test_yaml_benchmark.py::TestScaleCurve::test_dump_pyyaml[500KB]",
            "value": 1.4638906719695153,
            "unit": "iter/sec",
            "range": "stddev: 0.07567689494224943",
            "extra": "mean: 683.1111224000097 msec\nrounds: 5"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadSmall::test_zerodep",
            "value": 46997.21279792417,
            "unit": "iter/sec",
            "range": "stddev: 0.0000040121012246541215",
            "extra": "mean: 21.27785756784643 usec\nrounds: 9759"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadSmall::test_commentjson",
            "value": 805.2104608888822,
            "unit": "iter/sec",
            "range": "stddev: 0.00010863447312295939",
            "extra": "mean: 1.2419113369392731 msec\nrounds: 647"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadMedium::test_zerodep",
            "value": 10056.702759373933,
            "unit": "iter/sec",
            "range": "stddev: 0.000012016664614786338",
            "extra": "mean: 99.43616948088597 usec\nrounds: 6927"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadMedium::test_commentjson",
            "value": 109.63937401134602,
            "unit": "iter/sec",
            "range": "stddev: 0.00016126556251507644",
            "extra": "mean: 9.120810922329008 msec\nrounds: 103"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadLarge::test_zerodep",
            "value": 534.2683264569498,
            "unit": "iter/sec",
            "range": "stddev: 0.00005694891908596088",
            "extra": "mean: 1.8717186673437918 msec\nrounds: 490"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadLarge::test_commentjson",
            "value": 4.589857568205439,
            "unit": "iter/sec",
            "range": "stddev: 0.056395329873256",
            "extra": "mean: 217.87168450000158 msec\nrounds: 6"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadPlainJson::test_zerodep",
            "value": 16855.049524428287,
            "unit": "iter/sec",
            "range": "stddev: 0.000004315143598927398",
            "extra": "mean: 59.32940146812884 usec\nrounds: 12945"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestLoadPlainJson::test_stdlib",
            "value": 17300.73861526276,
            "unit": "iter/sec",
            "range": "stddev: 0.000003272108383181871",
            "extra": "mean: 57.80100042190091 usec\nrounds: 14215"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadVscodeSettings::test_zerodep",
            "value": 1798.2309750730665,
            "unit": "iter/sec",
            "range": "stddev: 0.000017098404181624087",
            "extra": "mean: 556.1020880309147 usec\nrounds: 1579"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadVscodeSettings::test_commentjson",
            "value": 28.05014217467963,
            "unit": "iter/sec",
            "range": "stddev: 0.02552594587407418",
            "extra": "mean: 35.650443187510206 msec\nrounds: 32"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadTsconfig::test_zerodep",
            "value": 3869.02486349873,
            "unit": "iter/sec",
            "range": "stddev: 0.000022772241367320057",
            "extra": "mean: 258.4630585950041 usec\nrounds: 3106"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadTsconfig::test_commentjson",
            "value": 59.37830871872024,
            "unit": "iter/sec",
            "range": "stddev: 0.0007903904176928772",
            "extra": "mean: 16.84116677585209 msec\nrounds: 58"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadEslintConfig::test_zerodep",
            "value": 1259.4145146697972,
            "unit": "iter/sec",
            "range": "stddev: 0.00002174989698701439",
            "extra": "mean: 794.0197515209578 usec\nrounds: 1151"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestFixtureLoadEslintConfig::test_commentjson",
            "value": 16.300639943393,
            "unit": "iter/sec",
            "range": "stddev: 0.03247608473195016",
            "extra": "mean: 61.347284736837686 msec\nrounds: 19"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlSmall::test_zerodep",
            "value": 112995.7309586296,
            "unit": "iter/sec",
            "range": "stddev: 0.000001262507106611556",
            "extra": "mean: 8.849891863314054 usec\nrounds: 40458"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlSmall::test_jsonlines",
            "value": 32698.9696273062,
            "unit": "iter/sec",
            "range": "stddev: 0.000004026128758519229",
            "extra": "mean: 30.582003390251227 usec\nrounds: 4424"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlSmall::test_ndjson",
            "value": 96087.95616882888,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012084109401548218",
            "extra": "mean: 10.407131547714217 usec\nrounds: 25238"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlMedium::test_zerodep",
            "value": 10526.38848287575,
            "unit": "iter/sec",
            "range": "stddev: 0.000005795473682673961",
            "extra": "mean: 94.99934394657699 usec\nrounds: 6658"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlMedium::test_jsonlines",
            "value": 3455.293335349701,
            "unit": "iter/sec",
            "range": "stddev: 0.000011958868975793276",
            "extra": "mean: 289.41102909249605 usec\nrounds: 2681"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlMedium::test_ndjson",
            "value": 10290.700445207967,
            "unit": "iter/sec",
            "range": "stddev: 0.000004572986116618184",
            "extra": "mean: 97.17511507835857 usec\nrounds: 7673"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlLarge::test_zerodep",
            "value": 678.1074809989901,
            "unit": "iter/sec",
            "range": "stddev: 0.000028757550895497927",
            "extra": "mean: 1.4746924757809732 msec\nrounds: 351"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlLarge::test_jsonlines",
            "value": 256.4822616212079,
            "unit": "iter/sec",
            "range": "stddev: 0.008283208738945893",
            "extra": "mean: 3.8989051082092936 msec\nrounds: 268"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestJsonlLarge::test_ndjson",
            "value": 606.816451031654,
            "unit": "iter/sec",
            "range": "stddev: 0.0052435274063393385",
            "extra": "mean: 1.6479447752279808 msec\nrounds: 654"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestRepair::test_fast_path",
            "value": 1826.0063519349435,
            "unit": "iter/sec",
            "range": "stddev: 0.00005444423217984519",
            "extra": "mean: 547.6432209232686 usec\nrounds: 1711"
          },
          {
            "name": "jsonx/test_jsonx_benchmark.py::TestRepair::test_repair_damaged",
            "value": 216.14006513408515,
            "unit": "iter/sec",
            "range": "stddev: 0.001079131167684961",
            "extra": "mean: 4.626629493146667 msec\nrounds: 219"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestSimpleLog::test_zerodep",
            "value": 98378.97127165136,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016541591134320097",
            "extra": "mean: 10.164773905174565 usec\nrounds: 11504"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestSimpleLog::test_structlog",
            "value": 76046.57985638447,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017328469712857033",
            "extra": "mean: 13.149835296847282 usec\nrounds: 15786"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestBoundLog::test_zerodep",
            "value": 57100.01613887787,
            "unit": "iter/sec",
            "range": "stddev: 0.000007075967419583643",
            "extra": "mean: 17.51312990118626 usec\nrounds: 21447"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestBoundLog::test_structlog",
            "value": 50933.25261402103,
            "unit": "iter/sec",
            "range": "stddev: 0.0000034095548159118454",
            "extra": "mean: 19.633538968699547 usec\nrounds: 12574"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestJSONRendering::test_zerodep",
            "value": 103223.53358595647,
            "unit": "iter/sec",
            "range": "stddev: 0.000001956289364552632",
            "extra": "mean: 9.687713307811523 usec\nrounds: 26157"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestJSONRendering::test_structlog",
            "value": 88972.65349063821,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017157721093712335",
            "extra": "mean: 11.239408523487736 usec\nrounds: 26116"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestBindAndLog::test_zerodep",
            "value": 83136.01333985273,
            "unit": "iter/sec",
            "range": "stddev: 0.0000028455456193407416",
            "extra": "mean: 12.02848151873831 usec\nrounds: 19939"
          },
          {
            "name": "structlog/test_structlog_benchmark.py::TestBindAndLog::test_structlog",
            "value": 45758.271719251534,
            "unit": "iter/sec",
            "range": "stddev: 0.000012915798262741018",
            "extra": "mean: 21.85397224212202 usec\nrounds: 15311"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestDecoratorOverhead::test_zerodep",
            "value": 3793172.844808508,
            "unit": "iter/sec",
            "range": "stddev: 4.159126421344858e-8",
            "extra": "mean: 263.6315403788259 nsec\nrounds: 188324"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestDecoratorOverhead::test_tenacity",
            "value": 52832.83667149545,
            "unit": "iter/sec",
            "range": "stddev: 0.00001835657722735312",
            "extra": "mean: 18.927622724818093 usec\nrounds: 10438"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestRetryWithFailures::test_zerodep",
            "value": 8040.451488383097,
            "unit": "iter/sec",
            "range": "stddev: 0.000007188146060964001",
            "extra": "mean: 124.3711253584214 usec\nrounds: 6286"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestRetryWithFailures::test_tenacity",
            "value": 5295.473698385129,
            "unit": "iter/sec",
            "range": "stddev: 0.000018153105317710997",
            "extra": "mean: 188.84051870656126 usec\nrounds: 3555"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestBackoffCalculation::test_zerodep",
            "value": 277192.02455939725,
            "unit": "iter/sec",
            "range": "stddev: 0.000001000806501718358",
            "extra": "mean: 3.6076074035301766 usec\nrounds: 93633"
          },
          {
            "name": "retry/test_retry_benchmark.py::TestBackoffCalculation::test_tenacity",
            "value": 68394.19811448235,
            "unit": "iter/sec",
            "range": "stddev: 0.0000030942697227598256",
            "extra": "mean: 14.621123246830665 usec\nrounds: 34078"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_small_ours",
            "value": 116701.92081234744,
            "unit": "iter/sec",
            "range": "stddev: 0.0000024465878503444546",
            "extra": "mean: 8.568839253365544 usec\nrounds: 23310"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_small_ref",
            "value": 119679.20180838638,
            "unit": "iter/sec",
            "range": "stddev: 0.0000023858262289485193",
            "extra": "mean: 8.355670700420115 usec\nrounds: 32229"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_medium_ours",
            "value": 5478.577070991468,
            "unit": "iter/sec",
            "range": "stddev: 0.00000858814178100639",
            "extra": "mean: 182.52914708362917 usec\nrounds: 3617"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_medium_ref",
            "value": 5459.48514638939,
            "unit": "iter/sec",
            "range": "stddev: 0.00001658281816930528",
            "extra": "mean: 183.16745502299722 usec\nrounds: 4191"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_large_ours",
            "value": 913.4709881260883,
            "unit": "iter/sec",
            "range": "stddev: 0.00006577202969240494",
            "extra": "mean: 1.094725517283717 msec\nrounds: 810"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestEncodeBenchmark::test_encode_large_ref",
            "value": 915.0548870552077,
            "unit": "iter/sec",
            "range": "stddev: 0.00007015617483856935",
            "extra": "mean: 1.0928306204867766 msec\nrounds: 859"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_small_ours",
            "value": 81443.06707978414,
            "unit": "iter/sec",
            "range": "stddev: 0.0000020867202941929067",
            "extra": "mean: 12.278515972640974 usec\nrounds: 16716"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_small_ref",
            "value": 85239.91933423252,
            "unit": "iter/sec",
            "range": "stddev: 0.000001597234984994728",
            "extra": "mean: 11.731592519215326 usec\nrounds: 15667"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_medium_ours",
            "value": 7407.498826586428,
            "unit": "iter/sec",
            "range": "stddev: 0.000007026952435508272",
            "extra": "mean: 134.9983339060246 usec\nrounds: 5238"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_medium_ref",
            "value": 7503.565730694467,
            "unit": "iter/sec",
            "range": "stddev: 0.000007200844129482639",
            "extra": "mean: 133.26997268903094 usec\nrounds: 4870"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_large_ours",
            "value": 1035.1854719546009,
            "unit": "iter/sec",
            "range": "stddev: 0.0000320266164983264",
            "extra": "mean: 966.0104658461204 usec\nrounds: 893"
          },
          {
            "name": "toon/test_toon_benchmark.py::TestDecodeBenchmark::test_decode_large_ref",
            "value": 1058.0531299138383,
            "unit": "iter/sec",
            "range": "stddev: 0.000022546394248910195",
            "extra": "mean: 945.1321221283416 usec\nrounds: 958"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestSmallTable::test_zerodep",
            "value": 19456.86925786608,
            "unit": "iter/sec",
            "range": "stddev: 0.0000040541389717307335",
            "extra": "mean: 51.39573005023493 usec\nrounds: 7594"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestSmallTable::test_reference",
            "value": 5985.470713164444,
            "unit": "iter/sec",
            "range": "stddev: 0.000011092988317445346",
            "extra": "mean: 167.07123765564506 usec\nrounds: 1397"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestMediumTable::test_zerodep",
            "value": 2555.39848994632,
            "unit": "iter/sec",
            "range": "stddev: 0.000038251556667489214",
            "extra": "mean: 391.32839904785516 usec\nrounds: 2100"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestMediumTable::test_reference",
            "value": 566.872862053164,
            "unit": "iter/sec",
            "range": "stddev: 0.000040521228956751806",
            "extra": "mean: 1.7640639849614381 msec\nrounds: 532"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestLargeTable::test_zerodep",
            "value": 140.04734501751622,
            "unit": "iter/sec",
            "range": "stddev: 0.011402167892166571",
            "extra": "mean: 7.140442397354454 msec\nrounds: 151"
          },
          {
            "name": "tabulate/test_tabulate_benchmark.py::TestLargeTable::test_reference",
            "value": 37.074377020980634,
            "unit": "iter/sec",
            "range": "stddev: 0.00013695019820399336",
            "extra": "mean: 26.97280656756804 msec\nrounds: 37"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSmall::test_zerodep",
            "value": 3643.2147427752425,
            "unit": "iter/sec",
            "range": "stddev: 0.00003258732409755806",
            "extra": "mean: 274.48285939857703 usec\nrounds: 1963"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSmall::test_beautifulsoup4",
            "value": 1334.9013584671754,
            "unit": "iter/sec",
            "range": "stddev: 0.00007903865088556144",
            "extra": "mean: 749.1190219090556 usec\nrounds: 776"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestMedium::test_zerodep",
            "value": 467.13408977676147,
            "unit": "iter/sec",
            "range": "stddev: 0.00027154747592978676",
            "extra": "mean: 2.1407129599081274 msec\nrounds: 424"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestMedium::test_beautifulsoup4",
            "value": 169.02053656344992,
            "unit": "iter/sec",
            "range": "stddev: 0.0005850187725178847",
            "extra": "mean: 5.9164408085085105 msec\nrounds: 141"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestLarge::test_zerodep",
            "value": 37.723205899732406,
            "unit": "iter/sec",
            "range": "stddev: 0.0331515912173325",
            "extra": "mean: 26.508881632647604 msec\nrounds: 49"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestLarge::test_beautifulsoup4",
            "value": 18.05756747453997,
            "unit": "iter/sec",
            "range": "stddev: 0.0006830211892867213",
            "extra": "mean: 55.37844460002361 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeSmall::test_zerodep",
            "value": 3531.0527465185173,
            "unit": "iter/sec",
            "range": "stddev: 0.00003385503505502804",
            "extra": "mean: 283.201660180795 usec\nrounds: 2672"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeSmall::test_beautifulsoup4",
            "value": 1010.6579400970013,
            "unit": "iter/sec",
            "range": "stddev: 0.0000815921122394706",
            "extra": "mean: 989.4544537037146 usec\nrounds: 756"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeMedium::test_zerodep",
            "value": 381.6475789216442,
            "unit": "iter/sec",
            "range": "stddev: 0.008532771592971743",
            "extra": "mean: 2.6202183774505468 msec\nrounds: 408"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeMedium::test_beautifulsoup4",
            "value": 129.29327848637055,
            "unit": "iter/sec",
            "range": "stddev: 0.0004815058168995614",
            "extra": "mean: 7.734354111110385 msec\nrounds: 126"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeLarge::test_zerodep",
            "value": 36.50419449807411,
            "unit": "iter/sec",
            "range": "stddev: 0.03372192980709439",
            "extra": "mean: 27.39411220408542 msec\nrounds: 49"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSerializeLarge::test_beautifulsoup4",
            "value": 10.306530810030802,
            "unit": "iter/sec",
            "range": "stddev: 0.0625380018976203",
            "extra": "mean: 97.02585850000592 msec\nrounds: 14"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsSmall::test_zerodep",
            "value": 3369.401902020216,
            "unit": "iter/sec",
            "range": "stddev: 0.000041398606214536624",
            "extra": "mean: 296.78857823414387 usec\nrounds: 2435"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsSmall::test_beautifulsoup4",
            "value": 1140.456047197214,
            "unit": "iter/sec",
            "range": "stddev: 0.00007478661745199543",
            "extra": "mean: 876.842209270231 usec\nrounds: 712"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsMedium::test_zerodep",
            "value": 444.5449746959746,
            "unit": "iter/sec",
            "range": "stddev: 0.0002124138367987402",
            "extra": "mean: 2.2494911806930276 msec\nrounds: 404"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsMedium::test_beautifulsoup4",
            "value": 134.6045645300398,
            "unit": "iter/sec",
            "range": "stddev: 0.014122076369252617",
            "extra": "mean: 7.429168568624799 msec\nrounds: 153"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsLarge::test_zerodep",
            "value": 40.09028296086236,
            "unit": "iter/sec",
            "range": "stddev: 0.025461046657298498",
            "extra": "mean: 24.943700222226855 msec\nrounds: 45"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestTreeOpsLarge::test_beautifulsoup4",
            "value": 16.88944269447491,
            "unit": "iter/sec",
            "range": "stddev: 0.0007159845104826104",
            "extra": "mean: 59.20858479996696 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectSmall::test_zerodep",
            "value": 2371.9650286486813,
            "unit": "iter/sec",
            "range": "stddev: 0.00004021154714235358",
            "extra": "mean: 421.59137589381083 usec\nrounds: 1817"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectSmall::test_beautifulsoup4",
            "value": 810.0173690908512,
            "unit": "iter/sec",
            "range": "stddev: 0.00008651610774997024",
            "extra": "mean: 1.2345414285651455 msec\nrounds: 7"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectMedium::test_zerodep",
            "value": 331.48415527683915,
            "unit": "iter/sec",
            "range": "stddev: 0.0003369342265005241",
            "extra": "mean: 3.0167354429500546 msec\nrounds: 298"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectMedium::test_beautifulsoup4",
            "value": 100.9239366118504,
            "unit": "iter/sec",
            "range": "stddev: 0.017087452214277023",
            "extra": "mean: 9.908452182617111 msec\nrounds: 115"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectLarge::test_zerodep",
            "value": 30.527916567562926,
            "unit": "iter/sec",
            "range": "stddev: 0.028193252595181496",
            "extra": "mean: 32.75690294117674 msec\nrounds: 34"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestSelectLarge::test_beautifulsoup4",
            "value": 9.468978470952731,
            "unit": "iter/sec",
            "range": "stddev: 0.06609967367274273",
            "extra": "mean: 105.60801284611898 msec\nrounds: 13"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectSmall::test_zerodep",
            "value": 2015.9672626899996,
            "unit": "iter/sec",
            "range": "stddev: 0.00004697067866594799",
            "extra": "mean: 496.03980109560564 usec\nrounds: 1644"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectSmall::test_beautifulsoup4",
            "value": 645.6027983761471,
            "unit": "iter/sec",
            "range": "stddev: 0.0000727825751571592",
            "extra": "mean: 1.5489400022974662 msec\nrounds: 435"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectMedium::test_zerodep",
            "value": 243.85061220818122,
            "unit": "iter/sec",
            "range": "stddev: 0.0003626142057813769",
            "extra": "mean: 4.100871393942926 msec\nrounds: 231"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectMedium::test_beautifulsoup4",
            "value": 91.31350396092473,
            "unit": "iter/sec",
            "range": "stddev: 0.0006548335235383631",
            "extra": "mean: 10.95128274157483 msec\nrounds: 89"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectLarge::test_zerodep",
            "value": 10.412529118065823,
            "unit": "iter/sec",
            "range": "stddev: 0.002485334719456916",
            "extra": "mean: 96.03814679999232 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestPseudoSelectLarge::test_beautifulsoup4",
            "value": 8.203452721850029,
            "unit": "iter/sec",
            "range": "stddev: 0.05640641052422554",
            "extra": "mean: 121.89989189996595 msec\nrounds: 10"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseBlogPost::test_zerodep",
            "value": 325.41449243265157,
            "unit": "iter/sec",
            "range": "stddev: 0.0004185838415148507",
            "extra": "mean: 3.0730038865953766 msec\nrounds: 291"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseBlogPost::test_beautifulsoup4",
            "value": 95.28909366668502,
            "unit": "iter/sec",
            "range": "stddev: 0.01828016134003809",
            "extra": "mean: 10.494380432433687 msec\nrounds: 111"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseDocsPage::test_zerodep",
            "value": 227.65709799815926,
            "unit": "iter/sec",
            "range": "stddev: 0.0004068462552811994",
            "extra": "mean: 4.392571146664118 msec\nrounds: 225"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseDocsPage::test_beautifulsoup4",
            "value": 63.20818397033449,
            "unit": "iter/sec",
            "range": "stddev: 0.022699326799566294",
            "extra": "mean: 15.820736132354796 msec\nrounds: 68"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseEcommerce::test_zerodep",
            "value": 130.68349122201454,
            "unit": "iter/sec",
            "range": "stddev: 0.016356224930620448",
            "extra": "mean: 7.652075948148093 msec\nrounds: 135"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureParseEcommerce::test_beautifulsoup4",
            "value": 47.670973510697245,
            "unit": "iter/sec",
            "range": "stddev: 0.02334131366352873",
            "extra": "mean: 20.977125625001186 msec\nrounds: 56"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSerializeBlogPost::test_zerodep",
            "value": 315.05372464259585,
            "unit": "iter/sec",
            "range": "stddev: 0.00042891203297043795",
            "extra": "mean: 3.174061824326701 msec\nrounds: 296"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSerializeBlogPost::test_beautifulsoup4",
            "value": 84.48447563415965,
            "unit": "iter/sec",
            "range": "stddev: 0.0006947984724519449",
            "extra": "mean: 11.836494130948592 msec\nrounds: 84"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSerializeEcommerce::test_zerodep",
            "value": 129.1105655371472,
            "unit": "iter/sec",
            "range": "stddev: 0.014854339510946099",
            "extra": "mean: 7.745299510072115 msec\nrounds: 149"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSerializeEcommerce::test_beautifulsoup4",
            "value": 40.916904926542436,
            "unit": "iter/sec",
            "range": "stddev: 0.000520697968384766",
            "extra": "mean: 24.439776219518222 msec\nrounds: 41"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSelectEcommerce::test_zerodep",
            "value": 94.949837542992,
            "unit": "iter/sec",
            "range": "stddev: 0.017062603413306395",
            "extra": "mean: 10.531876892861598 msec\nrounds: 112"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSelectEcommerce::test_beautifulsoup4",
            "value": 33.56038967352249,
            "unit": "iter/sec",
            "range": "stddev: 0.030160466501798593",
            "extra": "mean: 29.797031849989253 msec\nrounds: 40"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSelectDocsPage::test_zerodep",
            "value": 145.05511784587432,
            "unit": "iter/sec",
            "range": "stddev: 0.0018796449078203208",
            "extra": "mean: 6.893931181818292 msec\nrounds: 154"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestFixtureSelectDocsPage::test_beautifulsoup4",
            "value": 52.56132370931534,
            "unit": "iter/sec",
            "range": "stddev: 0.0008911349475710694",
            "extra": "mean: 19.025396040830152 msec\nrounds: 49"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[5nodes]",
            "value": 3715.1508898836946,
            "unit": "iter/sec",
            "range": "stddev: 0.0000336656239159922",
            "extra": "mean: 269.168071402695 usec\nrounds: 2815"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[25nodes]",
            "value": 915.5932616367774,
            "unit": "iter/sec",
            "range": "stddev: 0.00009803607320089468",
            "extra": "mean: 1.0921880292263524 msec\nrounds: 787"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[50nodes]",
            "value": 393.59695507360715,
            "unit": "iter/sec",
            "range": "stddev: 0.009050991066109158",
            "extra": "mean: 2.5406700613651556 msec\nrounds: 440"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[250nodes]",
            "value": 84.28019619394445,
            "unit": "iter/sec",
            "range": "stddev: 0.017638675166318854",
            "extra": "mean: 11.865183580005123 msec\nrounds: 100"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[500nodes]",
            "value": 36.15319646865224,
            "unit": "iter/sec",
            "range": "stddev: 0.03577657374613761",
            "extra": "mean: 27.660071520012934 msec\nrounds: 50"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[2500nodes]",
            "value": 7.497617103585772,
            "unit": "iter/sec",
            "range": "stddev: 0.07905231215179513",
            "extra": "mean: 133.37570939995658 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[5000nodes]",
            "value": 3.3128851351134,
            "unit": "iter/sec",
            "range": "stddev: 0.0977509277744785",
            "extra": "mean: 301.8516969999837 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_zerodep[25000nodes]",
            "value": 0.7144188851297545,
            "unit": "iter/sec",
            "range": "stddev: 0.12378585600483838",
            "extra": "mean: 1.399739033800006 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[5nodes]",
            "value": 1043.7655426647852,
            "unit": "iter/sec",
            "range": "stddev: 0.0070407965276604225",
            "extra": "mean: 958.0695655529597 usec\nrounds: 1045"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[25nodes]",
            "value": 327.72864065414495,
            "unit": "iter/sec",
            "range": "stddev: 0.00038334234597685877",
            "extra": "mean: 3.051304878340826 msec\nrounds: 337"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[50nodes]",
            "value": 171.04027383834284,
            "unit": "iter/sec",
            "range": "stddev: 0.0005106190440993416",
            "extra": "mean: 5.846576233531647 msec\nrounds: 167"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[250nodes]",
            "value": 26.755800365261322,
            "unit": "iter/sec",
            "range": "stddev: 0.04206355426610455",
            "extra": "mean: 37.375073305538656 msec\nrounds: 36"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[500nodes]",
            "value": 13.706229643467756,
            "unit": "iter/sec",
            "range": "stddev: 0.05595961722582511",
            "extra": "mean: 72.95952468420732 msec\nrounds: 19"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[2500nodes]",
            "value": 2.634286851445442,
            "unit": "iter/sec",
            "range": "stddev: 0.09664080873177765",
            "extra": "mean: 379.6093806000272 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[5000nodes]",
            "value": 1.3242628275843753,
            "unit": "iter/sec",
            "range": "stddev: 0.14028187194817587",
            "extra": "mean: 755.1371066000002 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_parse_find_bs4[25000nodes]",
            "value": 0.2780342213288816,
            "unit": "iter/sec",
            "range": "stddev: 0.062180536816414216",
            "extra": "mean: 3.596679556999993 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[5nodes]",
            "value": 3714.5982034907242,
            "unit": "iter/sec",
            "range": "stddev: 0.00003223952110751598",
            "extra": "mean: 269.20812029152137 usec\nrounds: 2469"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[25nodes]",
            "value": 824.4665807789607,
            "unit": "iter/sec",
            "range": "stddev: 0.0003787851867751017",
            "extra": "mean: 1.2129054388780613 msec\nrounds: 818"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[50nodes]",
            "value": 334.5496959999737,
            "unit": "iter/sec",
            "range": "stddev: 0.016676742638062292",
            "extra": "mean: 2.9890925382878795 msec\nrounds: 444"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[250nodes]",
            "value": 81.44973645444014,
            "unit": "iter/sec",
            "range": "stddev: 0.017585664556868833",
            "extra": "mean: 12.277510567015298 msec\nrounds: 97"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[500nodes]",
            "value": 35.96324831141558,
            "unit": "iter/sec",
            "range": "stddev: 0.03552464504164402",
            "extra": "mean: 27.806164541665623 msec\nrounds: 48"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[2500nodes]",
            "value": 6.433713796747566,
            "unit": "iter/sec",
            "range": "stddev: 0.0863961676610095",
            "extra": "mean: 155.43122239996592 msec\nrounds: 10"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[5000nodes]",
            "value": 3.2223943310193004,
            "unit": "iter/sec",
            "range": "stddev: 0.09778458800606421",
            "extra": "mean: 310.3282520000221 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_zerodep[25000nodes]",
            "value": 0.6897888282757506,
            "unit": "iter/sec",
            "range": "stddev: 0.11965829492162",
            "extra": "mean: 1.4497190429999818 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[5nodes]",
            "value": 1021.5409624333903,
            "unit": "iter/sec",
            "range": "stddev: 0.00007392833598437132",
            "extra": "mean: 978.9132661091944 usec\nrounds: 838"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[25nodes]",
            "value": 248.01277729281486,
            "unit": "iter/sec",
            "range": "stddev: 0.0003912647632678603",
            "extra": "mean: 4.032050327872244 msec\nrounds: 244"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[50nodes]",
            "value": 129.02559906590383,
            "unit": "iter/sec",
            "range": "stddev: 0.0005000878178314281",
            "extra": "mean: 7.750399976745848 msec\nrounds: 129"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[250nodes]",
            "value": 20.906088197911657,
            "unit": "iter/sec",
            "range": "stddev: 0.05666371207941415",
            "extra": "mean: 47.83295614814691 msec\nrounds: 27"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[500nodes]",
            "value": 11.601641073343739,
            "unit": "iter/sec",
            "range": "stddev: 0.04860014954331936",
            "extra": "mean: 86.19470242857525 msec\nrounds: 14"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[2500nodes]",
            "value": 2.1164321746659596,
            "unit": "iter/sec",
            "range": "stddev: 0.1030061991774321",
            "extra": "mean: 472.49328940004034 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[5000nodes]",
            "value": 1.076404057739281,
            "unit": "iter/sec",
            "range": "stddev: 0.007949061885905254",
            "extra": "mean: 929.0191660000346 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_serialize_bs4[25000nodes]",
            "value": 0.22090197010219334,
            "unit": "iter/sec",
            "range": "stddev: 0.08923578626553498",
            "extra": "mean: 4.526894891600023 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[5nodes]",
            "value": 2289.115223184268,
            "unit": "iter/sec",
            "range": "stddev: 0.0000477433097774447",
            "extra": "mean: 436.8500064443906 usec\nrounds: 1707"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[25nodes]",
            "value": 629.1174646209475,
            "unit": "iter/sec",
            "range": "stddev: 0.00012984208592841623",
            "extra": "mean: 1.5895282776842232 msec\nrounds: 605"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[50nodes]",
            "value": 330.30595496906653,
            "unit": "iter/sec",
            "range": "stddev: 0.0003136332853875394",
            "extra": "mean: 3.0274961288350095 msec\nrounds: 326"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[250nodes]",
            "value": 52.052996997902824,
            "unit": "iter/sec",
            "range": "stddev: 0.042773673368804804",
            "extra": "mean: 19.21118970422182 msec\nrounds: 71"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[500nodes]",
            "value": 26.529166214347573,
            "unit": "iter/sec",
            "range": "stddev: 0.040982712782582004",
            "extra": "mean: 37.69436219443555 msec\nrounds: 36"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[2500nodes]",
            "value": 5.519465731613625,
            "unit": "iter/sec",
            "range": "stddev: 0.08196227382137461",
            "extra": "mean: 181.1769559999874 msec\nrounds: 8"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[5000nodes]",
            "value": 2.607609273173061,
            "unit": "iter/sec",
            "range": "stddev: 0.09831124476934706",
            "extra": "mean: 383.4930371999917 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_zerodep[25000nodes]",
            "value": 0.5344856043086649,
            "unit": "iter/sec",
            "range": "stddev: 0.11452760373042659",
            "extra": "mean: 1.8709577806000197 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[5nodes]",
            "value": 860.7508480294622,
            "unit": "iter/sec",
            "range": "stddev: 0.00009743130833200947",
            "extra": "mean: 1.1617763749978571 msec\nrounds: 656"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[25nodes]",
            "value": 223.40028732763514,
            "unit": "iter/sec",
            "range": "stddev: 0.0004382457551944084",
            "extra": "mean: 4.476269981396293 msec\nrounds: 215"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[50nodes]",
            "value": 118.88119417653074,
            "unit": "iter/sec",
            "range": "stddev: 0.0005448202539731562",
            "extra": "mean: 8.411759378149128 msec\nrounds: 119"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[250nodes]",
            "value": 19.47330292735531,
            "unit": "iter/sec",
            "range": "stddev: 0.059423397879882135",
            "extra": "mean: 51.35235679999823 msec\nrounds: 25"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[500nodes]",
            "value": 9.423719740789329,
            "unit": "iter/sec",
            "range": "stddev: 0.06835509471384685",
            "extra": "mean: 106.11521007693298 msec\nrounds: 13"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[2500nodes]",
            "value": 1.9953386837139913,
            "unit": "iter/sec",
            "range": "stddev: 0.1020618721850733",
            "extra": "mean: 501.16805140000906 msec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[5000nodes]",
            "value": 0.9941278108893782,
            "unit": "iter/sec",
            "range": "stddev: 0.009613925145418737",
            "extra": "mean: 1.0059068754000235 sec\nrounds: 5"
          },
          {
            "name": "soup/test_soup_benchmark.py::TestScaleCurve::test_css_select_bs4[25000nodes]",
            "value": 0.20548260099120966,
            "unit": "iter/sec",
            "range": "stddev: 0.0610962195312145",
            "extra": "mean: 4.8665920870000035 sec\nrounds: 5"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkSimple::test_ours",
            "value": 165011.09401265936,
            "unit": "iter/sec",
            "range": "stddev: 7.197158358264364e-7",
            "extra": "mean: 6.0601985944246985 usec\nrounds: 11808"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkSimple::test_pydantic",
            "value": 625440.1540603156,
            "unit": "iter/sec",
            "range": "stddev: 5.519301514446792e-7",
            "extra": "mean: 1.5988739985881415 usec\nrounds: 64396"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkNested::test_ours",
            "value": 89369.44169705699,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010659820893467551",
            "extra": "mean: 11.189507073231844 usec\nrounds: 10957"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkNested::test_pydantic",
            "value": 465355.6274041479,
            "unit": "iter/sec",
            "range": "stddev: 5.44758157524488e-7",
            "extra": "mean: 2.1488941813773943 usec\nrounds: 76017"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConstrained::test_ours",
            "value": 97217.20591168634,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011540031054638475",
            "extra": "mean: 10.286245018278102 usec\nrounds: 9134"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConstrained::test_pydantic",
            "value": 647706.5263339905,
            "unit": "iter/sec",
            "range": "stddev: 3.8870204735356743e-7",
            "extra": "mean: 1.5439090997893528 usec\nrounds: 61463"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkListOfDicts::test_ours",
            "value": 3997.9968745865835,
            "unit": "iter/sec",
            "range": "stddev: 0.00003553265288857108",
            "extra": "mean: 250.12525806524195 usec\nrounds: 3069"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkListOfDicts::test_pydantic",
            "value": 32226.046317199332,
            "unit": "iter/sec",
            "range": "stddev: 0.0000026498916535510986",
            "extra": "mean: 31.030800060207536 usec\nrounds: 16650"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkJsonSchema::test_ours",
            "value": 101923.05371601509,
            "unit": "iter/sec",
            "range": "stddev: 0.000001614223904357831",
            "extra": "mean: 9.811322988676023 usec\nrounds: 18174"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkJsonSchema::test_pydantic",
            "value": 5694.434497785446,
            "unit": "iter/sec",
            "range": "stddev: 0.00004820136744316582",
            "extra": "mean: 175.6100628409894 usec\nrounds: 1480"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkDiscUnionFlat50::test_ours",
            "value": 2488.312407830525,
            "unit": "iter/sec",
            "range": "stddev: 0.000012090382385556988",
            "extra": "mean: 401.87879819795864 usec\nrounds: 1333"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkDiscUnionFlat500::test_ours",
            "value": 254.82374903994983,
            "unit": "iter/sec",
            "range": "stddev: 0.00007282548321766733",
            "extra": "mean: 3.9242810129256265 msec\nrounds: 232"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkDiscUnionFlat2000::test_ours",
            "value": 64.38825409153479,
            "unit": "iter/sec",
            "range": "stddev: 0.00026991199693010353",
            "extra": "mean: 15.530782968247488 msec\nrounds: 63"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConversationSmall::test_ours",
            "value": 1661.8711578988707,
            "unit": "iter/sec",
            "range": "stddev: 0.0000192229433143719",
            "extra": "mean: 601.7313648215156 usec\nrounds: 1302"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConversationMedium::test_ours",
            "value": 113.48912380327451,
            "unit": "iter/sec",
            "range": "stddev: 0.00014832117302279903",
            "extra": "mean: 8.811417045860978 msec\nrounds: 109"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkConversationLarge::test_ours",
            "value": 16.791636692702866,
            "unit": "iter/sec",
            "range": "stddev: 0.07578419623537497",
            "extra": "mean: 59.55345618182471 msec\nrounds: 22"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkTools10::test_ours",
            "value": 2327.155350246754,
            "unit": "iter/sec",
            "range": "stddev: 0.000012371837445918784",
            "extra": "mean: 429.70917257155503 usec\nrounds: 1750"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkTools50::test_ours",
            "value": 307.9238574711293,
            "unit": "iter/sec",
            "range": "stddev: 0.000026593567181665655",
            "extra": "mean: 3.247556094589908 msec\nrounds: 296"
          },
          {
            "name": "validate/test_validate_benchmark.py::TestBenchmarkTools200::test_ours",
            "value": 61.37714213875172,
            "unit": "iter/sec",
            "range": "stddev: 0.0008687762939688651",
            "extra": "mean: 16.292710366659925 msec\nrounds: 60"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestSmallStream::test_zerodep",
            "value": 33886.23824333703,
            "unit": "iter/sec",
            "range": "stddev: 0.000002369824612843503",
            "extra": "mean: 29.51050490818725 usec\nrounds: 16706"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestSmallStream::test_httpx_sse",
            "value": 46607.50257192096,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016466492552603435",
            "extra": "mean: 21.45577310127013 usec\nrounds: 21525"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestMediumStream::test_zerodep",
            "value": 2603.5448672782645,
            "unit": "iter/sec",
            "range": "stddev: 0.000011057639835575203",
            "extra": "mean: 384.09170994828906 usec\nrounds: 2272"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestMediumStream::test_httpx_sse",
            "value": 3246.644714011834,
            "unit": "iter/sec",
            "range": "stddev: 0.000021711372573140697",
            "extra": "mean: 308.01029619416346 usec\nrounds: 2917"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestLargeStream::test_zerodep",
            "value": 344.5303145597261,
            "unit": "iter/sec",
            "range": "stddev: 0.00021136033356032436",
            "extra": "mean: 2.9025022116788066 msec\nrounds: 274"
          },
          {
            "name": "sse/test_sse_benchmark.py::TestLargeStream::test_httpx_sse",
            "value": 463.52592013964954,
            "unit": "iter/sec",
            "range": "stddev: 0.00015917878931519895",
            "extra": "mean: 2.1573766569488138 msec\nrounds: 446"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderSmall::test_zerodep",
            "value": 18606.763206621225,
            "unit": "iter/sec",
            "range": "stddev: 0.000003589701781226431",
            "extra": "mean: 53.743898865985976 usec\nrounds: 4143"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderSmall::test_mistune",
            "value": 8916.731560519946,
            "unit": "iter/sec",
            "range": "stddev: 0.00000811300511200223",
            "extra": "mean: 112.1487165126331 usec\nrounds: 321"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderMedium::test_zerodep",
            "value": 2639.880447097437,
            "unit": "iter/sec",
            "range": "stddev: 0.000013061847693854755",
            "extra": "mean: 378.80503304591144 usec\nrounds: 1513"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderMedium::test_mistune",
            "value": 1057.6089973562305,
            "unit": "iter/sec",
            "range": "stddev: 0.00012259288881181279",
            "extra": "mean: 945.5290211219466 usec\nrounds: 142"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderLarge::test_zerodep",
            "value": 161.9083571270763,
            "unit": "iter/sec",
            "range": "stddev: 0.00008554524806828774",
            "extra": "mean: 6.1763334379036055 msec\nrounds: 153"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderLarge::test_mistune",
            "value": 74.1534433686159,
            "unit": "iter/sec",
            "range": "stddev: 0.0004928874492200256",
            "extra": "mean: 13.485550428575673 msec\nrounds: 63"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderGFMMedium::test_zerodep",
            "value": 2865.554570346846,
            "unit": "iter/sec",
            "range": "stddev: 0.000028943839742517656",
            "extra": "mean: 348.97258993010917 usec\nrounds: 2185"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderGFMMedium::test_mistune",
            "value": 1275.0006318550156,
            "unit": "iter/sec",
            "range": "stddev: 0.00003621705317642679",
            "extra": "mean: 784.313336806027 usec\nrounds: 288"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderGFMLarge::test_zerodep",
            "value": 143.74096213687704,
            "unit": "iter/sec",
            "range": "stddev: 0.00008051085771493339",
            "extra": "mean: 6.956959137700442 msec\nrounds: 138"
          },
          {
            "name": "markdown/test_markdown_benchmark.py::TestRenderGFMLarge::test_mistune",
            "value": 63.55374648141727,
            "unit": "iter/sec",
            "range": "stddev: 0.017909717622882838",
            "extra": "mean: 15.734713614285411 msec\nrounds: 70"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseSmall::test_zerodep",
            "value": 94915.17080320859,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011455165745499445",
            "extra": "mean: 10.535723547011678 usec\nrounds: 26377"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseSmall::test_unidiff",
            "value": 47005.615002173305,
            "unit": "iter/sec",
            "range": "stddev: 0.000002118413744291662",
            "extra": "mean: 21.27405417318261 usec\nrounds: 13346"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseMedium::test_zerodep",
            "value": 32155.084722397678,
            "unit": "iter/sec",
            "range": "stddev: 0.0000021447625393366862",
            "extra": "mean: 31.09928052229476 usec\nrounds: 19314"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseMedium::test_unidiff",
            "value": 16270.942086720246,
            "unit": "iter/sec",
            "range": "stddev: 0.000003857005486220695",
            "extra": "mean: 61.45925630306088 usec\nrounds: 8053"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseLarge::test_zerodep",
            "value": 10419.458177633582,
            "unit": "iter/sec",
            "range": "stddev: 0.000004184923436577174",
            "extra": "mean: 95.97428032741674 usec\nrounds: 7823"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestParseLarge::test_unidiff",
            "value": 5310.888124878854,
            "unit": "iter/sec",
            "range": "stddev: 0.0000094508281709043",
            "extra": "mean: 188.29242425866596 usec\nrounds: 4172"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestApplySmall::test_zerodep",
            "value": 397098.88275791064,
            "unit": "iter/sec",
            "range": "stddev: 5.166826095759022e-7",
            "extra": "mean: 2.5182644510476875 usec\nrounds: 64148"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestApplyMedium::test_zerodep",
            "value": 133782.64726434837,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010461304055533176",
            "extra": "mean: 7.474810974730122 usec\nrounds: 69123"
          },
          {
            "name": "diff/test_diff_benchmark.py::TestApplyLarge::test_zerodep",
            "value": 16720.37474179773,
            "unit": "iter/sec",
            "range": "stddev: 0.000003733933171249202",
            "extra": "mean: 59.807271992546426 usec\nrounds: 6695"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestCronParsing::test_zerodep",
            "value": 23263.843412181017,
            "unit": "iter/sec",
            "range": "stddev: 0.000003958723367944432",
            "extra": "mean: 42.98515865509983 usec\nrounds: 12253"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestCronParsing::test_croniter",
            "value": 2834.797150237334,
            "unit": "iter/sec",
            "range": "stddev: 0.00002526242742222497",
            "extra": "mean: 352.75892665416234 usec\nrounds: 859"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestCronParsing::test_apscheduler",
            "value": 5672.832688378615,
            "unit": "iter/sec",
            "range": "stddev: 0.000005731825496423637",
            "extra": "mean: 176.2787755134403 usec\nrounds: 245"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestNextFireTime::test_zerodep",
            "value": 19141.28235161244,
            "unit": "iter/sec",
            "range": "stddev: 0.0000032626932443159286",
            "extra": "mean: 52.24310376027451 usec\nrounds: 10823"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestNextFireTime::test_croniter",
            "value": 1468.4198273805548,
            "unit": "iter/sec",
            "range": "stddev: 0.000055280479841882604",
            "extra": "mean: 681.0041524594864 usec\nrounds: 1056"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestNextFireTime::test_apscheduler",
            "value": 7782.456599159216,
            "unit": "iter/sec",
            "range": "stddev: 0.0000061582301222355145",
            "extra": "mean: 128.49413128857483 usec\nrounds: 4631"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestBatchNextFireTime::test_zerodep",
            "value": 1498.2028485089695,
            "unit": "iter/sec",
            "range": "stddev: 0.000053722173237476297",
            "extra": "mean: 667.4663587745896 usec\nrounds: 1402"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestBatchNextFireTime::test_croniter",
            "value": 236.04799302636278,
            "unit": "iter/sec",
            "range": "stddev: 0.00007653990240713569",
            "extra": "mean: 4.236426614685582 msec\nrounds: 218"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestBatchNextFireTime::test_apscheduler",
            "value": 1044.740358447588,
            "unit": "iter/sec",
            "range": "stddev: 0.00007850910420786586",
            "extra": "mean: 957.1756196783007 usec\nrounds: 986"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestJobAddOverhead::test_zerodep",
            "value": 1845.3898139555213,
            "unit": "iter/sec",
            "range": "stddev: 0.000013582742995028983",
            "extra": "mean: 541.890928646961 usec\nrounds: 995"
          },
          {
            "name": "scheduler/test_scheduler_benchmark.py::TestJobAddOverhead::test_schedule",
            "value": 1839.669557102094,
            "unit": "iter/sec",
            "range": "stddev: 0.004230706108315117",
            "extra": "mean: 543.5758808637524 usec\nrounds: 2090"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestIndexingPerformance::test_index_1k_ours",
            "value": 5.4934639440901165,
            "unit": "iter/sec",
            "range": "stddev: 0.08177937750655999",
            "extra": "mean: 182.0345068571539 msec\nrounds: 14"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestIndexingPerformance::test_index_1k_rank_bm25",
            "value": 78.10893876714609,
            "unit": "iter/sec",
            "range": "stddev: 0.00073282802229451",
            "extra": "mean: 12.80263201349007 msec\nrounds: 74"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestIndexingPerformance::test_index_1k_bm25s",
            "value": 20.484583596337608,
            "unit": "iter/sec",
            "range": "stddev: 0.0023664720232030984",
            "extra": "mean: 48.81719930000372 msec\nrounds: 20"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestSearchPerformance::test_search_ours",
            "value": 322065.43627859285,
            "unit": "iter/sec",
            "range": "stddev: 6.903597365544064e-7",
            "extra": "mean: 3.1049590777415204 usec\nrounds: 62973"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestSearchPerformance::test_search_rank_bm25",
            "value": 8942.93367873625,
            "unit": "iter/sec",
            "range": "stddev: 0.000006033946112580248",
            "extra": "mean: 111.82012926895739 usec\nrounds: 4889"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestSearchPerformance::test_search_bm25s",
            "value": 26439.517892698044,
            "unit": "iter/sec",
            "range": "stddev: 0.000005461521236707418",
            "extra": "mean: 37.82217225209601 usec\nrounds: 5132"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestLargeSearchPerformance::test_search_1k_ours",
            "value": 325505.518239492,
            "unit": "iter/sec",
            "range": "stddev: 5.829271576892864e-7",
            "extra": "mean: 3.072144538158784 usec\nrounds: 73282"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestLargeSearchPerformance::test_search_1k_rank_bm25",
            "value": 2436.189500765701,
            "unit": "iter/sec",
            "range": "stddev: 0.00001655072546847209",
            "extra": "mean: 410.4770994562194 usec\nrounds: 1287"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestLargeSearchPerformance::test_search_1k_bm25s",
            "value": 24142.604886362235,
            "unit": "iter/sec",
            "range": "stddev: 0.000022020919226078965",
            "extra": "mean: 41.42055112556987 usec\nrounds: 8753"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestCalibrationPerformance::test_calibrate_corpus",
            "value": 852.5666529495903,
            "unit": "iter/sec",
            "range": "stddev: 0.00010933135018686292",
            "extra": "mean: 1.1729288220930767 msec\nrounds: 1276"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestCalibrationPerformance::test_search_raw",
            "value": 24703.722774992664,
            "unit": "iter/sec",
            "range": "stddev: 0.000005338881003198603",
            "extra": "mean: 40.47972886954067 usec\nrounds: 15096"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestCalibrationPerformance::test_search_calibrated",
            "value": 13297.766168005295,
            "unit": "iter/sec",
            "range": "stddev: 0.000008171888237348611",
            "extra": "mean: 75.20060041407714 usec\nrounds: 9660"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestRRFPerformance::test_rrf_2_lists_1000_results",
            "value": 1174.2626884471308,
            "unit": "iter/sec",
            "range": "stddev: 0.00001673761094410121",
            "extra": "mean: 851.5982069756645 usec\nrounds: 889"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestRRFPerformance::test_rrf_10_lists_100_results",
            "value": 2415.1898874212857,
            "unit": "iter/sec",
            "range": "stddev: 0.0000350091848537361",
            "extra": "mean: 414.0461191926017 usec\nrounds: 2089"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestRRFPerformance::test_rrf_overlapping_docs",
            "value": 1241.3441325254505,
            "unit": "iter/sec",
            "range": "stddev: 0.0000631328167286107",
            "extra": "mean: 805.578383784319 usec\nrounds: 1110"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestMMRPerformance::test_mmr_100_candidates",
            "value": 250.56017451126388,
            "unit": "iter/sec",
            "range": "stddev: 0.0004863813751697342",
            "extra": "mean: 3.99105724583156 msec\nrounds: 240"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestMMRPerformance::test_mmr_500_candidates",
            "value": 40.068966313891885,
            "unit": "iter/sec",
            "range": "stddev: 0.0012980256181087853",
            "extra": "mean: 24.956970243909204 msec\nrounds: 41"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_broad_query_ours",
            "value": 222.94353500984505,
            "unit": "iter/sec",
            "range": "stddev: 0.00008793371122202351",
            "extra": "mean: 4.4854406742758455 msec\nrounds: 175"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_broad_query_rank_bm25",
            "value": 2848.5222177014443,
            "unit": "iter/sec",
            "range": "stddev: 0.000020088473529116527",
            "extra": "mean: 351.059224248189 usec\nrounds: 1097"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_broad_query_bm25s",
            "value": 17317.877387304074,
            "unit": "iter/sec",
            "range": "stddev: 0.000007586102116037849",
            "extra": "mean: 57.74379721230219 usec\nrounds: 6534"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_selective_query_ours",
            "value": 55798.79681744196,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018407644537125653",
            "extra": "mean: 17.9215333848814 usec\nrounds: 19140"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_selective_query_rank_bm25",
            "value": 3013.120807864838,
            "unit": "iter/sec",
            "range": "stddev: 0.00001840595340889727",
            "extra": "mean: 331.8818141608539 usec\nrounds: 1878"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch1K::test_selective_query_bm25s",
            "value": 15037.873283603816,
            "unit": "iter/sec",
            "range": "stddev: 0.000006194342395225641",
            "extra": "mean: 66.49876489452309 usec\nrounds: 7184"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_broad_query_ours",
            "value": 19.991461097206663,
            "unit": "iter/sec",
            "range": "stddev: 0.0016279577187051735",
            "extra": "mean: 50.02135637498384 msec\nrounds: 16"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_broad_query_rank_bm25",
            "value": 311.0025555298604,
            "unit": "iter/sec",
            "range": "stddev: 0.000026732510833947392",
            "extra": "mean: 3.2154076621533956 msec\nrounds: 148"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_broad_query_bm25s",
            "value": 9046.837159688208,
            "unit": "iter/sec",
            "range": "stddev: 0.000008441455579687213",
            "extra": "mean: 110.53586820993074 usec\nrounds: 4272"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_selective_query_ours",
            "value": 6127.681331671599,
            "unit": "iter/sec",
            "range": "stddev: 0.000008037829386837432",
            "extra": "mean: 163.1938649993741 usec\nrounds: 3274"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_selective_query_rank_bm25",
            "value": 342.0103678618032,
            "unit": "iter/sec",
            "range": "stddev: 0.0000410520277153075",
            "extra": "mean: 2.9238879693965067 msec\nrounds: 196"
          },
          {
            "name": "sparse_search/test_sparse_search_benchmark.py::TestScaleSearch10K::test_selective_query_bm25s",
            "value": 3006.317853007123,
            "unit": "iter/sec",
            "range": "stddev: 0.000013230275478007525",
            "extra": "mean: 332.63282490230773 usec\nrounds: 2136"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseSmall::test_zerodep",
            "value": 66379.59356651608,
            "unit": "iter/sec",
            "range": "stddev: 0.000001636069397469328",
            "extra": "mean: 15.064870787404622 usec\nrounds: 15463"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseSmall::test_python_frontmatter",
            "value": 52089.5138567024,
            "unit": "iter/sec",
            "range": "stddev: 0.000003222449624862984",
            "extra": "mean: 19.197721882200465 usec\nrounds: 7691"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseMedium::test_zerodep",
            "value": 10379.831811599795,
            "unit": "iter/sec",
            "range": "stddev: 0.000006860158364563409",
            "extra": "mean: 96.34067469980273 usec\nrounds: 7012"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseMedium::test_python_frontmatter",
            "value": 12062.831763675535,
            "unit": "iter/sec",
            "range": "stddev: 0.000009003436164200136",
            "extra": "mean: 82.89927436535025 usec\nrounds: 5387"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseLarge::test_zerodep",
            "value": 2139.814448317433,
            "unit": "iter/sec",
            "range": "stddev: 0.000015119480877233333",
            "extra": "mean: 467.330240145969 usec\nrounds: 1953"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestParseLarge::test_python_frontmatter",
            "value": 2834.667046010402,
            "unit": "iter/sec",
            "range": "stddev: 0.000014092580468723669",
            "extra": "mean: 352.7751174189685 usec\nrounds: 1814"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeSmall::test_zerodep",
            "value": 39017.292282641676,
            "unit": "iter/sec",
            "range": "stddev: 0.0000028297665757545077",
            "extra": "mean: 25.629661657605286 usec\nrounds: 12174"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeSmall::test_python_frontmatter",
            "value": 19533.601527638784,
            "unit": "iter/sec",
            "range": "stddev: 0.000006987667140213443",
            "extra": "mean: 51.19383635347863 usec\nrounds: 6514"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeMedium::test_zerodep",
            "value": 6915.92004729238,
            "unit": "iter/sec",
            "range": "stddev: 0.00000745963171722834",
            "extra": "mean: 144.59392143949168 usec\nrounds: 4137"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeMedium::test_python_frontmatter",
            "value": 5470.507398265997,
            "unit": "iter/sec",
            "range": "stddev: 0.000010624779015172457",
            "extra": "mean: 182.79840007473035 usec\nrounds: 2817"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeLarge::test_zerodep",
            "value": 1407.5768499594005,
            "unit": "iter/sec",
            "range": "stddev: 0.00006394279197665805",
            "extra": "mean: 710.4407834135974 usec\nrounds: 1242"
          },
          {
            "name": "frontmatter/test_frontmatter_benchmark.py::TestSerializeLarge::test_python_frontmatter",
            "value": 1386.7522438504793,
            "unit": "iter/sec",
            "range": "stddev: 0.00006355961848852116",
            "extra": "mean: 721.1093433844991 usec\nrounds: 1028"
          },
          {
            "name": "config/test_config_benchmark.py::TestEnvLookup::test_zerodep",
            "value": 1173909.096681318,
            "unit": "iter/sec",
            "range": "stddev: 2.8608737961061357e-7",
            "extra": "mean: 851.8547158609085 nsec\nrounds: 118540"
          },
          {
            "name": "config/test_config_benchmark.py::TestEnvLookup::test_decouple",
            "value": 634669.548306433,
            "unit": "iter/sec",
            "range": "stddev: 4.932710370274903e-7",
            "extra": "mean: 1.5756230981436299 usec\nrounds: 4537"
          },
          {
            "name": "config/test_config_benchmark.py::TestDotenvLookup::test_zerodep",
            "value": 1403265.9632401445,
            "unit": "iter/sec",
            "range": "stddev: 7.207318068231863e-8",
            "extra": "mean: 712.6232846772664 nsec\nrounds: 67029"
          },
          {
            "name": "config/test_config_benchmark.py::TestDotenvLookup::test_decouple",
            "value": 637600.0831944768,
            "unit": "iter/sec",
            "range": "stddev: 3.7525104961796456e-7",
            "extra": "mean: 1.5683812257204275 usec\nrounds: 124286"
          },
          {
            "name": "config/test_config_benchmark.py::TestCastInt::test_zerodep",
            "value": 820947.0728213442,
            "unit": "iter/sec",
            "range": "stddev: 4.958483259212791e-7",
            "extra": "mean: 1.2181053238466464 usec\nrounds: 143823"
          },
          {
            "name": "config/test_config_benchmark.py::TestCastInt::test_decouple",
            "value": 461043.58358859335,
            "unit": "iter/sec",
            "range": "stddev: 5.473460167883024e-7",
            "extra": "mean: 2.1689923373759346 usec\nrounds: 103221"
          },
          {
            "name": "config/test_config_benchmark.py::TestCastBool::test_zerodep",
            "value": 801120.1081379112,
            "unit": "iter/sec",
            "range": "stddev: 3.519104017047131e-7",
            "extra": "mean: 1.2482522780814433 usec\nrounds: 120395"
          },
          {
            "name": "config/test_config_benchmark.py::TestCastBool::test_decouple",
            "value": 422970.52730015566,
            "unit": "iter/sec",
            "range": "stddev: 7.172357911138769e-7",
            "extra": "mean: 2.364230922620201 usec\nrounds: 82556"
          },
          {
            "name": "config/test_config_benchmark.py::TestCsvCast::test_zerodep",
            "value": 374166.53686727275,
            "unit": "iter/sec",
            "range": "stddev: 6.846586742291744e-7",
            "extra": "mean: 2.6726067177801305 usec\nrounds: 69459"
          },
          {
            "name": "config/test_config_benchmark.py::TestCsvCast::test_decouple",
            "value": 85489.32476136515,
            "unit": "iter/sec",
            "range": "stddev: 0.000001715063237807591",
            "extra": "mean: 11.697366926120887 usec\nrounds: 11967"
          },
          {
            "name": "config/test_config_benchmark.py::TestNestedJsonLookup::test_zerodep",
            "value": 484436.116169389,
            "unit": "iter/sec",
            "range": "stddev: 4.511743341978921e-7",
            "extra": "mean: 2.064255670917686 usec\nrounds: 77979"
          },
          {
            "name": "config/test_config_benchmark.py::TestConfigInit::test_zerodep_env_only",
            "value": 1785473.8028762133,
            "unit": "iter/sec",
            "range": "stddev: 7.97681365055256e-8",
            "extra": "mean: 560.075425575611 nsec\nrounds: 77072"
          },
          {
            "name": "config/test_config_benchmark.py::TestConfigInit::test_zerodep_with_dotenv",
            "value": 550.0589232995939,
            "unit": "iter/sec",
            "range": "stddev: 0.0003517670222026714",
            "extra": "mean: 1.8179870512805811 msec\nrounds: 351"
          },
          {
            "name": "config/test_config_benchmark.py::TestConfigInit::test_zerodep_with_json",
            "value": 19219.574863675974,
            "unit": "iter/sec",
            "range": "stddev: 0.00000779618597603356",
            "extra": "mean: 52.03028719901341 usec\nrounds: 9913"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestLRUGetSet::test_zerodep",
            "value": 1083.759728843762,
            "unit": "iter/sec",
            "range": "stddev: 0.00007316632852301023",
            "extra": "mean: 922.7137467701227 usec\nrounds: 1315"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestLRUGetSet::test_cachetools",
            "value": 1010.1877400864014,
            "unit": "iter/sec",
            "range": "stddev: 0.000021804288527228066",
            "extra": "mean: 989.915003239368 usec\nrounds: 1236"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestEvictionPressure::test_zerodep_lru",
            "value": 623.2884085997146,
            "unit": "iter/sec",
            "range": "stddev: 0.0000293777466942448",
            "extra": "mean: 1.6043937063527447 msec\nrounds: 630"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestEvictionPressure::test_cachetools_lru",
            "value": 581.182055725351,
            "unit": "iter/sec",
            "range": "stddev: 0.000051853295981113526",
            "extra": "mean: 1.7206312379206865 msec\nrounds: 559"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestEvictionPressure::test_zerodep_lfu",
            "value": 553.5028450442436,
            "unit": "iter/sec",
            "range": "stddev: 0.000029628585554758908",
            "extra": "mean: 1.806675447025148 msec\nrounds: 689"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestEvictionPressure::test_cachetools_lfu",
            "value": 515.4820671746761,
            "unit": "iter/sec",
            "range": "stddev: 0.00003643249595637161",
            "extra": "mean: 1.9399316943864515 msec\nrounds: 445"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestTTLExpiry::test_zerodep",
            "value": 295.6613098044034,
            "unit": "iter/sec",
            "range": "stddev: 0.0001907671094069255",
            "extra": "mean: 3.3822484269637996 msec\nrounds: 267"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestTTLExpiry::test_cachetools",
            "value": 295.8221310280658,
            "unit": "iter/sec",
            "range": "stddev: 0.0001617023747846466",
            "extra": "mean: 3.3804096959369345 msec\nrounds: 296"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestDecoratorOverhead::test_zerodep_lru",
            "value": 4544.619759016622,
            "unit": "iter/sec",
            "range": "stddev: 0.000006941216394607869",
            "extra": "mean: 220.04041108521318 usec\nrounds: 2598"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestDecoratorOverhead::test_cachetools_lru",
            "value": 3546.001426293786,
            "unit": "iter/sec",
            "range": "stddev: 0.0001229394670691964",
            "extra": "mean: 282.00778279020074 usec\nrounds: 1906"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestDecoratorOverhead::test_zerodep_ttl",
            "value": 3318.6772853851753,
            "unit": "iter/sec",
            "range": "stddev: 0.000009743649589394573",
            "extra": "mean: 301.32486952070036 usec\nrounds: 1916"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestDecoratorOverhead::test_cachetools_ttl",
            "value": 3430.7695786998643,
            "unit": "iter/sec",
            "range": "stddev: 0.000009590493223565966",
            "extra": "mean: 291.47979106745004 usec\nrounds: 1814"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestKeyFunction::test_zerodep_hashkey",
            "value": 1577.649777311046,
            "unit": "iter/sec",
            "range": "stddev: 0.00002018340272978071",
            "extra": "mean: 633.8542396300433 usec\nrounds: 1519"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestKeyFunction::test_cachetools_hashkey",
            "value": 1511.2666127330924,
            "unit": "iter/sec",
            "range": "stddev: 0.00005648306352303511",
            "extra": "mean: 661.6966136713111 usec\nrounds: 1478"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestKeyFunction::test_zerodep_typedkey",
            "value": 786.3383360815542,
            "unit": "iter/sec",
            "range": "stddev: 0.000028455634488204768",
            "extra": "mean: 1.271717216514147 msec\nrounds: 642"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestKeyFunction::test_cachetools_typedkey",
            "value": 616.9579037967263,
            "unit": "iter/sec",
            "range": "stddev: 0.00003655251068961862",
            "extra": "mean: 1.620856129479909 msec\nrounds: 587"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestMixedWorkload::test_zerodep",
            "value": 1278.3404785351033,
            "unit": "iter/sec",
            "range": "stddev: 0.00007732238413201111",
            "extra": "mean: 782.2642064389106 usec\nrounds: 1366"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestMixedWorkload::test_cachetools",
            "value": 1157.7571603935555,
            "unit": "iter/sec",
            "range": "stddev: 0.0001268654567629682",
            "extra": "mean: 863.7389896686717 usec\nrounds: 774"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestThreadedContention::test_zerodep",
            "value": 86.07785983450616,
            "unit": "iter/sec",
            "range": "stddev: 0.0039028736263599776",
            "extra": "mean: 11.617389209288037 msec\nrounds: 86"
          },
          {
            "name": "cache/test_cache_benchmark.py::TestThreadedContention::test_cachetools",
            "value": 78.6497293989487,
            "unit": "iter/sec",
            "range": "stddev: 0.004069396922241235",
            "extra": "mean: 12.714601914617228 msec\nrounds: 82"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestSimpleCommand::test_zerodep",
            "value": 401.9029770045167,
            "unit": "iter/sec",
            "range": "stddev: 0.00008257494866252064",
            "extra": "mean: 2.4881627089534146 msec\nrounds: 268"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestSimpleCommand::test_sh",
            "value": 9.118238699616933,
            "unit": "iter/sec",
            "range": "stddev: 0.004625428318669317",
            "extra": "mean: 109.67030288886941 msec\nrounds: 9"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestSimpleCommand::test_subprocess",
            "value": 424.3149371315361,
            "unit": "iter/sec",
            "range": "stddev: 0.00004849096018405974",
            "extra": "mean: 2.3567400355034014 msec\nrounds: 338"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestOutputCapture::test_zerodep",
            "value": 89.06569623966845,
            "unit": "iter/sec",
            "range": "stddev: 0.00029286722708406833",
            "extra": "mean: 11.22766724137071 msec\nrounds: 87"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestOutputCapture::test_sh",
            "value": 8.471599812084643,
            "unit": "iter/sec",
            "range": "stddev: 0.0017758783010755341",
            "extra": "mean: 118.04145877777552 msec\nrounds: 9"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestOutputCapture::test_subprocess",
            "value": 89.3169168799157,
            "unit": "iter/sec",
            "range": "stddev: 0.000221693671376588",
            "extra": "mean: 11.196087313946073 msec\nrounds: 86"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStdinInput::test_zerodep",
            "value": 89.05162037469964,
            "unit": "iter/sec",
            "range": "stddev: 0.00011496176617789309",
            "extra": "mean: 11.229441932581711 msec\nrounds: 89"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStdinInput::test_sh",
            "value": 8.273943122819999,
            "unit": "iter/sec",
            "range": "stddev: 0.009225455602737603",
            "extra": "mean: 120.86135777776184 msec\nrounds: 9"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStdinInput::test_subprocess",
            "value": 89.28512324068855,
            "unit": "iter/sec",
            "range": "stddev: 0.00024658919059603355",
            "extra": "mean: 11.20007414117882 msec\nrounds: 85"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStreamingLines::test_zerodep",
            "value": 89.23211477073193,
            "unit": "iter/sec",
            "range": "stddev: 0.00012880883782032007",
            "extra": "mean: 11.206727561812748 msec\nrounds: 89"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStreamingLines::test_sh",
            "value": 8.35298259569081,
            "unit": "iter/sec",
            "range": "stddev: 0.0027619762807177626",
            "extra": "mean: 119.71771622221341 msec\nrounds: 9"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestStreamingLines::test_subprocess",
            "value": 89.89545235949561,
            "unit": "iter/sec",
            "range": "stddev: 0.000175620919195773",
            "extra": "mean: 11.124033238088161 msec\nrounds: 84"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestEnvPassing::test_zerodep",
            "value": 87.52688462461126,
            "unit": "iter/sec",
            "range": "stddev: 0.00013340212981209103",
            "extra": "mean: 11.42506104597278 msec\nrounds: 87"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestEnvPassing::test_sh",
            "value": 8.477839968153821,
            "unit": "iter/sec",
            "range": "stddev: 0.000864240175921017",
            "extra": "mean: 117.95457377780218 msec\nrounds: 9"
          },
          {
            "name": "runner/test_runner_benchmark.py::TestEnvPassing::test_subprocess",
            "value": 87.92561735137691,
            "unit": "iter/sec",
            "range": "stddev: 0.00017883470236051014",
            "extra": "mean: 11.373249686763105 msec\nrounds: 83"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseSmall::test_zerodep",
            "value": 65535.54533469239,
            "unit": "iter/sec",
            "range": "stddev: 0.000001939835295420873",
            "extra": "mean: 15.258894923250644 usec\nrounds: 3683"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseSmall::test_xmltodict",
            "value": 58338.80545684374,
            "unit": "iter/sec",
            "range": "stddev: 0.0000034062748758268485",
            "extra": "mean: 17.141249159442463 usec\nrounds: 14858"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseMedium::test_zerodep",
            "value": 2660.8187459474134,
            "unit": "iter/sec",
            "range": "stddev: 0.000010507349570837988",
            "extra": "mean: 375.82417123415865 usec\nrounds: 2225"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseMedium::test_xmltodict",
            "value": 2339.0243576365856,
            "unit": "iter/sec",
            "range": "stddev: 0.000056564153268482455",
            "extra": "mean: 427.5286816638487 usec\nrounds: 2067"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseLarge::test_zerodep",
            "value": 194.4736718927633,
            "unit": "iter/sec",
            "range": "stddev: 0.00009067626338276705",
            "extra": "mean: 5.142084222852645 msec\nrounds: 175"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestParseLarge::test_xmltodict",
            "value": 176.91782271536812,
            "unit": "iter/sec",
            "range": "stddev: 0.0000880058696580754",
            "extra": "mean: 5.652341774569748 msec\nrounds: 173"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseSmall::test_zerodep",
            "value": 70666.0800861004,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017284079829851578",
            "extra": "mean: 14.151060859489986 usec\nrounds: 8265"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseSmall::test_xmltodict",
            "value": 52007.22813178291,
            "unit": "iter/sec",
            "range": "stddev: 0.0000020817610450370083",
            "extra": "mean: 19.22809647662947 usec\nrounds: 7608"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseMedium::test_zerodep",
            "value": 3763.306602455906,
            "unit": "iter/sec",
            "range": "stddev: 0.000010905189544621973",
            "extra": "mean: 265.7237651982454 usec\nrounds: 2994"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseMedium::test_xmltodict",
            "value": 2274.9819371603576,
            "unit": "iter/sec",
            "range": "stddev: 0.00003383775833160872",
            "extra": "mean: 439.56392957044943 usec\nrounds: 1931"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseLarge::test_zerodep",
            "value": 256.97579811714184,
            "unit": "iter/sec",
            "range": "stddev: 0.000041365555827627205",
            "extra": "mean: 3.891417041320569 msec\nrounds: 242"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestUnparseLarge::test_xmltodict",
            "value": 158.1917978991068,
            "unit": "iter/sec",
            "range": "stddev: 0.00007207302051607938",
            "extra": "mean: 6.321440259739575 msec\nrounds: 154"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestExtractTags::test_extract_all",
            "value": 1375.6344687859714,
            "unit": "iter/sec",
            "range": "stddev: 0.000016239576373762074",
            "extra": "mean: 726.9372952558558 usec\nrounds: 674"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestExtractTags::test_extract_filtered",
            "value": 2317.1644311894142,
            "unit": "iter/sec",
            "range": "stddev: 0.000012611902505309166",
            "extra": "mean: 431.56194982964325 usec\nrounds: 2053"
          },
          {
            "name": "xml/test_xml_benchmark.py::TestExtractTags::test_extract_first_only",
            "value": 105802.909509471,
            "unit": "iter/sec",
            "range": "stddev: 0.000001402333123729861",
            "extra": "mean: 9.45153592312586 usec\nrounds: 41297"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchSuccess::test_zerodep",
            "value": 132324.25654927804,
            "unit": "iter/sec",
            "range": "stddev: 0.000001193962444926046",
            "extra": "mean: 7.557193413194022 usec\nrounds: 10992"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchSuccess::test_jsonrpcserver",
            "value": 7168.050019028198,
            "unit": "iter/sec",
            "range": "stddev: 0.000010718699942404473",
            "extra": "mean: 139.5079550708233 usec\nrounds: 1291"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchError::test_zerodep",
            "value": 105373.21337081575,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013334226781822676",
            "extra": "mean: 9.490077867141906 usec\nrounds: 18570"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchError::test_jsonrpcserver",
            "value": 7597.3646246344415,
            "unit": "iter/sec",
            "range": "stddev: 0.000009151354982595327",
            "extra": "mean: 131.6245895000882 usec\nrounds: 3771"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchNotFound::test_zerodep",
            "value": 124410.81653156091,
            "unit": "iter/sec",
            "range": "stddev: 0.000001715486232919004",
            "extra": "mean: 8.037886317917678 usec\nrounds: 20003"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchNotFound::test_jsonrpcserver",
            "value": 9785.334657531434,
            "unit": "iter/sec",
            "range": "stddev: 0.000010886109250977875",
            "extra": "mean: 102.19374553841494 usec\nrounds: 3977"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchBatch::test_zerodep",
            "value": 6921.442540431712,
            "unit": "iter/sec",
            "range": "stddev: 0.000006703872934467249",
            "extra": "mean: 144.47855257895807 usec\nrounds: 5411"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDispatchBatch::test_jsonrpcserver",
            "value": 368.62525607200774,
            "unit": "iter/sec",
            "range": "stddev: 0.00006811156849317627",
            "extra": "mean: 2.7127821100913896 msec\nrounds: 327"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestSerializeToDict::test_request_to_dict",
            "value": 1810988.0535430573,
            "unit": "iter/sec",
            "range": "stddev: 2.1018241839695374e-7",
            "extra": "mean: 552.1847579522006 nsec\nrounds: 190877"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestSerializeToDict::test_response_to_dict",
            "value": 3430980.0492199026,
            "unit": "iter/sec",
            "range": "stddev: 4.100510023029137e-8",
            "extra": "mean: 291.46191049037685 nsec\nrounds: 161005"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDeserializeFromDict::test_request_from_dict",
            "value": 958744.7758318082,
            "unit": "iter/sec",
            "range": "stddev: 3.101006441363422e-7",
            "extra": "mean: 1.0430304552454002 usec\nrounds: 167197"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestDeserializeFromDict::test_response_from_dict",
            "value": 1074780.5001023235,
            "unit": "iter/sec",
            "range": "stddev: 3.084008739388493e-7",
            "extra": "mean: 930.42253735046 nsec\nrounds: 123686"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestJsonRoundTrip::test_json_round_trip",
            "value": 152117.14789413242,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010759528629532353",
            "extra": "mean: 6.573880813857757 usec\nrounds: 26253"
          },
          {
            "name": "jsonrpc/test_jsonrpc_benchmark.py::TestIdGeneration::test_next_id",
            "value": 9367443.742208576,
            "unit": "iter/sec",
            "range": "stddev: 1.4370591886040441e-8",
            "extra": "mean: 106.75270943919526 nsec\nrounds: 113935"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeSmall::test_zerodep",
            "value": 254812.32386652872,
            "unit": "iter/sec",
            "range": "stddev: 9.059940906624914e-7",
            "extra": "mean: 3.9244569682736477 usec\nrounds: 21461"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeSmall::test_a2a_protocol",
            "value": 197348.76006152583,
            "unit": "iter/sec",
            "range": "stddev: 0.00003149138122205699",
            "extra": "mean: 5.067171436436886 usec\nrounds: 17441"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeMedium::test_zerodep",
            "value": 12020.646807523155,
            "unit": "iter/sec",
            "range": "stddev: 0.000004312899373205156",
            "extra": "mean: 83.19019899778998 usec\nrounds: 5186"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeMedium::test_a2a_protocol",
            "value": 9566.716888547058,
            "unit": "iter/sec",
            "range": "stddev: 0.00000842239518026593",
            "extra": "mean: 104.52906798121779 usec\nrounds: 5678"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeLarge::test_zerodep",
            "value": 653.7619915369423,
            "unit": "iter/sec",
            "range": "stddev: 0.000021987633873118146",
            "extra": "mean: 1.5296086541358573 msec\nrounds: 133"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestSerializeLarge::test_a2a_protocol",
            "value": 511.80599979012,
            "unit": "iter/sec",
            "range": "stddev: 0.00003933175360530735",
            "extra": "mean: 1.9538653325871076 msec\nrounds: 448"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeSmall::test_zerodep",
            "value": 548235.6527915702,
            "unit": "iter/sec",
            "range": "stddev: 5.113833689179205e-7",
            "extra": "mean: 1.8240331414202695 usec\nrounds: 62579"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeSmall::test_a2a_protocol",
            "value": 875293.4857323868,
            "unit": "iter/sec",
            "range": "stddev: 3.616580131088233e-7",
            "extra": "mean: 1.1424739430835213 usec\nrounds: 72591"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeMedium::test_zerodep",
            "value": 25783.0325802502,
            "unit": "iter/sec",
            "range": "stddev: 0.0000025421321670449716",
            "extra": "mean: 38.785197082130665 usec\nrounds: 11031"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeMedium::test_a2a_protocol",
            "value": 27246.112412955856,
            "unit": "iter/sec",
            "range": "stddev: 0.000005878743985101839",
            "extra": "mean: 36.70248382020504 usec\nrounds: 9487"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeLarge::test_zerodep",
            "value": 1490.5869507889731,
            "unit": "iter/sec",
            "range": "stddev: 0.00003711870890137272",
            "extra": "mean: 670.8766633645198 usec\nrounds: 606"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestDeserializeLarge::test_a2a_protocol",
            "value": 1737.859383053996,
            "unit": "iter/sec",
            "range": "stddev: 0.00004567134340132379",
            "extra": "mean: 575.4205488378858 usec\nrounds: 1423"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripSmall::test_zerodep",
            "value": 90414.19300328844,
            "unit": "iter/sec",
            "range": "stddev: 0.000002031913912531913",
            "extra": "mean: 11.060210424746359 usec\nrounds: 18629"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripSmall::test_a2a_protocol",
            "value": 81695.66222989115,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018464868220705664",
            "extra": "mean: 12.240551979198179 usec\nrounds: 13640"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripMedium::test_zerodep",
            "value": 5959.297791350797,
            "unit": "iter/sec",
            "range": "stddev: 0.000009334660553419279",
            "extra": "mean: 167.80500572590608 usec\nrounds: 3319"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripMedium::test_a2a_protocol",
            "value": 5928.426358649568,
            "unit": "iter/sec",
            "range": "stddev: 0.000008426856960681067",
            "extra": "mean: 168.67882630286888 usec\nrounds: 3794"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripLarge::test_zerodep",
            "value": 57.71777993337427,
            "unit": "iter/sec",
            "range": "stddev: 0.23580839790299832",
            "extra": "mean: 17.325683717466895 msec\nrounds: 269"
          },
          {
            "name": "a2a/test_a2a_benchmark.py::TestJsonRoundTripLarge::test_a2a_protocol",
            "value": 327.48343426329075,
            "unit": "iter/sec",
            "range": "stddev: 0.00003773980332140278",
            "extra": "mean: 3.053589572399617 msec\nrounds: 297"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeSmall::test_zerodep",
            "value": 242952.75657610357,
            "unit": "iter/sec",
            "range": "stddev: 7.133176396316978e-7",
            "extra": "mean: 4.116026564558677 usec\nrounds: 46905"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeSmall::test_acp_ref",
            "value": 790526.5403692329,
            "unit": "iter/sec",
            "range": "stddev: 3.3683953104231606e-7",
            "extra": "mean: 1.2649796672644638 usec\nrounds: 26803"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeMedium::test_zerodep",
            "value": 15231.761965512782,
            "unit": "iter/sec",
            "range": "stddev: 0.000009735605508428195",
            "extra": "mean: 65.65228646982304 usec\nrounds: 9076"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeMedium::test_acp_ref",
            "value": 66587.49911286491,
            "unit": "iter/sec",
            "range": "stddev: 0.000001771816082585115",
            "extra": "mean: 15.017833877572327 usec\nrounds: 12563"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeLarge::test_zerodep",
            "value": 1893.4770438873245,
            "unit": "iter/sec",
            "range": "stddev: 0.000029420749639603206",
            "extra": "mean: 528.1289272707481 usec\nrounds: 1320"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestSerializeLarge::test_acp_ref",
            "value": 12998.55029633148,
            "unit": "iter/sec",
            "range": "stddev: 0.000004650720177508079",
            "extra": "mean: 76.9316560079954 usec\nrounds: 6349"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeSmall::test_zerodep",
            "value": 568013.8344990104,
            "unit": "iter/sec",
            "range": "stddev: 3.776862321712235e-7",
            "extra": "mean: 1.7605205001424 usec\nrounds: 24805"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeSmall::test_acp_ref",
            "value": 593658.5640094826,
            "unit": "iter/sec",
            "range": "stddev: 3.9645906636241246e-7",
            "extra": "mean: 1.6844699304026665 usec\nrounds: 38112"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeMedium::test_zerodep",
            "value": 164262.03890203402,
            "unit": "iter/sec",
            "range": "stddev: 9.053459969899838e-7",
            "extra": "mean: 6.087833845751791 usec\nrounds: 28600"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeMedium::test_acp_ref",
            "value": 25527.721343976704,
            "unit": "iter/sec",
            "range": "stddev: 0.000003492675996900948",
            "extra": "mean: 39.173100745082806 usec\nrounds: 5767"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeLarge::test_zerodep",
            "value": 6311.61599392064,
            "unit": "iter/sec",
            "range": "stddev: 0.000008692959754440993",
            "extra": "mean: 158.43802933562526 usec\nrounds: 5352"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestDeserializeLarge::test_acp_ref",
            "value": 5551.856762293769,
            "unit": "iter/sec",
            "range": "stddev: 0.000009084469384898506",
            "extra": "mean: 180.1199207428483 usec\nrounds: 2637"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripSmall::test_zerodep",
            "value": 95959.4431875214,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013375892312046323",
            "extra": "mean: 10.421069222398742 usec\nrounds: 20687"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripSmall::test_acp_ref",
            "value": 144239.73042401893,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010299620774416557",
            "extra": "mean: 6.932902585579702 usec\nrounds: 21424"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripMedium::test_zerodep",
            "value": 11050.444298207245,
            "unit": "iter/sec",
            "range": "stddev: 0.000006230955334424966",
            "extra": "mean: 90.49409897140822 usec\nrounds: 6416"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripMedium::test_acp_ref",
            "value": 15162.984636410238,
            "unit": "iter/sec",
            "range": "stddev: 0.000004862752350300746",
            "extra": "mean: 65.95007671502496 usec\nrounds: 4836"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripLarge::test_zerodep",
            "value": 1069.3305525206044,
            "unit": "iter/sec",
            "range": "stddev: 0.000027825462215533435",
            "extra": "mean: 935.1645266684095 usec\nrounds: 900"
          },
          {
            "name": "acp/test_acp_benchmark.py::TestJsonRoundTripLarge::test_acp_ref",
            "value": 2020.1320618100337,
            "unit": "iter/sec",
            "range": "stddev: 0.000016640150310543133",
            "extra": "mean: 495.01714214861886 usec\nrounds: 1421"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_parse_zerodep",
            "value": 377254.0934823092,
            "unit": "iter/sec",
            "range": "stddev: 7.460036161675081e-7",
            "extra": "mean: 2.650733331398281 usec\nrounds: 30911"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_parse_reference",
            "value": 187509.26008623524,
            "unit": "iter/sec",
            "range": "stddev: 8.024826935165658e-7",
            "extra": "mean: 5.333069948332693 usec\nrounds: 17570"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_list_parse_zerodep",
            "value": 7328.72563072327,
            "unit": "iter/sec",
            "range": "stddev: 0.00004641785497563458",
            "extra": "mean: 136.44937065290438 usec\nrounds: 5609"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_list_parse_reference",
            "value": 4173.131871880504,
            "unit": "iter/sec",
            "range": "stddev: 0.000029700559190532302",
            "extra": "mean: 239.6281811121819 usec\nrounds: 1027"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_call_result_parse_zerodep",
            "value": 91669.80075290438,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011908608116734017",
            "extra": "mean: 10.908717939678919 usec\nrounds: 21350"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_call_result_parse_reference",
            "value": 72786.93633019317,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016705527738604138",
            "extra": "mean: 13.738729096435181 usec\nrounds: 13754"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_initialize_parse_zerodep",
            "value": 146200.25102333465,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010123778010224238",
            "extra": "mean: 6.839933536368501 usec\nrounds: 22659"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_initialize_parse_reference",
            "value": 190586.988202865,
            "unit": "iter/sec",
            "range": "stddev: 8.706119471564715e-7",
            "extra": "mean: 5.246947913021102 usec\nrounds: 24440"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_round_trip_zerodep",
            "value": 294094.4451673164,
            "unit": "iter/sec",
            "range": "stddev: 7.329997556754394e-7",
            "extra": "mean: 3.400268235025926 usec\nrounds: 56361"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_tool_round_trip_reference",
            "value": 89869.16188831865,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012978333511115926",
            "extra": "mean: 11.127287480912646 usec\nrounds: 12693"
          },
          {
            "name": "mcp/test_mcp_benchmark.py::test_json_serialize_zerodep",
            "value": 149735.24625328835,
            "unit": "iter/sec",
            "range": "stddev: 0.0000011566892084722303",
            "extra": "mean: 6.678454305330526 usec\nrounds: 34730"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_round_trip_zerodep",
            "value": 4517.75117469208,
            "unit": "iter/sec",
            "range": "stddev: 0.000021032353975471294",
            "extra": "mean: 221.34906534956693 usec\nrounds: 2433"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_transport_ping_zerodep",
            "value": 5439.111391160128,
            "unit": "iter/sec",
            "range": "stddev: 0.000016777803764944777",
            "extra": "mean: 183.85356137865497 usec\nrounds: 57"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_throughput_zerodep",
            "value": 1656.4232741330886,
            "unit": "iter/sec",
            "range": "stddev: 0.0000297813404712089",
            "extra": "mean: 603.7104257203603 usec\nrounds: 1353"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_round_trip_sdk",
            "value": 2462.3695828939403,
            "unit": "iter/sec",
            "range": "stddev: 0.000025590082871442775",
            "extra": "mean: 406.1128788086854 usec\nrounds: 1510"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_start_initialize_shutdown_zerodep",
            "value": 47.08173383344512,
            "unit": "iter/sec",
            "range": "stddev: 0.0005082186847732492",
            "extra": "mean: 21.23965959999623 msec\nrounds: 5"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_stdio_start_initialize_shutdown_sdk",
            "value": 33.34857474356133,
            "unit": "iter/sec",
            "range": "stddev: 0.00023996968448841826",
            "extra": "mean: 29.986289000044053 msec\nrounds: 5"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_tools_list_encode_parse_zerodep",
            "value": 2066.827523014907,
            "unit": "iter/sec",
            "range": "stddev: 0.00003410403714927326",
            "extra": "mean: 483.8333091971253 usec\nrounds: 1533"
          },
          {
            "name": "mcp/test_mcp_stdio_benchmark.py::test_bench_tools_list_encode_parse_sdk",
            "value": 1019.0956073032272,
            "unit": "iter/sec",
            "range": "stddev: 0.00003668401821119875",
            "extra": "mean: 981.2622023229412 usec\nrounds: 776"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteSmall::test_zerodep_json",
            "value": 2397.040330028182,
            "unit": "iter/sec",
            "range": "stddev: 0.00003067249369325966",
            "extra": "mean: 417.1811326963544 usec\nrounds: 1673"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteSmall::test_zerodep_sqlite",
            "value": 221.22377077847756,
            "unit": "iter/sec",
            "range": "stddev: 0.0005797756082554007",
            "extra": "mean: 4.520309894732561 msec\nrounds: 171"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteSmall::test_zerodep_sqlite_batched",
            "value": 349.2054260153285,
            "unit": "iter/sec",
            "range": "stddev: 0.0012348423067700624",
            "extra": "mean: 2.8636439342042315 msec\nrounds: 380"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteSmall::test_shelve",
            "value": 2176.6850905069855,
            "unit": "iter/sec",
            "range": "stddev: 0.000053501557791553426",
            "extra": "mean: 459.4141818498346 usec\nrounds: 11"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteLarge::test_zerodep_json",
            "value": 73.59967271186605,
            "unit": "iter/sec",
            "range": "stddev: 0.00010282021240679645",
            "extra": "mean: 13.587016941160607 msec\nrounds: 68"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteLarge::test_zerodep_sqlite",
            "value": 13.28347147009895,
            "unit": "iter/sec",
            "range": "stddev: 0.0021778353538386645",
            "extra": "mean: 75.2815257857102 msec\nrounds: 14"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteLarge::test_zerodep_sqlite_batched",
            "value": 46.986740482777755,
            "unit": "iter/sec",
            "range": "stddev: 0.0022943857644228158",
            "extra": "mean: 21.282599936178467 msec\nrounds: 47"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestWriteLarge::test_shelve",
            "value": 91.91728502555422,
            "unit": "iter/sec",
            "range": "stddev: 0.0020044470018995304",
            "extra": "mean: 10.879346574716461 msec\nrounds: 87"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestReadSmall::test_zerodep_json",
            "value": 2048.8021875566,
            "unit": "iter/sec",
            "range": "stddev: 0.00019613520687203955",
            "extra": "mean: 488.0900684670779 usec\nrounds: 2337"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestReadSmall::test_zerodep_sqlite",
            "value": 1157.0038282055168,
            "unit": "iter/sec",
            "range": "stddev: 0.0007540695736711941",
            "extra": "mean: 864.3013753471969 usec\nrounds: 1095"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestReadSmall::test_shelve",
            "value": 5482.261947798231,
            "unit": "iter/sec",
            "range": "stddev: 0.000012003252144294544",
            "extra": "mean: 182.4064609684725 usec\nrounds: 4189"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestIterateSmall::test_zerodep_json",
            "value": 1998.0058726064594,
            "unit": "iter/sec",
            "range": "stddev: 0.00018632289896585043",
            "extra": "mean: 500.49902941249593 usec\nrounds: 2176"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestIterateSmall::test_zerodep_sqlite",
            "value": 1094.283321162905,
            "unit": "iter/sec",
            "range": "stddev: 0.0008619721084863428",
            "extra": "mean: 913.84011860593 usec\nrounds: 919"
          },
          {
            "name": "persistdict/test_persistdict_benchmark.py::TestIterateSmall::test_shelve",
            "value": 4654.111004842333,
            "unit": "iter/sec",
            "range": "stddev: 0.0004436853799301644",
            "extra": "mean: 214.86380513046592 usec\nrounds: 3469"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_encode_small",
            "value": 496831.90235958365,
            "unit": "iter/sec",
            "range": "stddev: 4.6928428922982473e-7",
            "extra": "mean: 2.0127531973102784 usec\nrounds: 38703"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_encode_medium",
            "value": 55980.64714854718,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018160658905203398",
            "extra": "mean: 17.86331618043741 usec\nrounds: 20969"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_encode_large",
            "value": 8122.855567301468,
            "unit": "iter/sec",
            "range": "stddev: 0.000013420111504112249",
            "extra": "mean: 123.1094153668689 usec\nrounds: 5518"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_decode_small",
            "value": 196361.0660929037,
            "unit": "iter/sec",
            "range": "stddev: 8.572797819052615e-7",
            "extra": "mean: 5.0926592521496765 usec\nrounds: 19648"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_decode_medium",
            "value": 21753.478750909155,
            "unit": "iter/sec",
            "range": "stddev: 0.000005951919402387421",
            "extra": "mean: 45.96965898882754 usec\nrounds: 12504"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_decode_large",
            "value": 2554.2027274455386,
            "unit": "iter/sec",
            "range": "stddev: 0.000011019199386011705",
            "extra": "mean: 391.5116013520592 usec\nrounds: 2067"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_roundtrip_small",
            "value": 131196.29643986752,
            "unit": "iter/sec",
            "range": "stddev: 0.00003087515286483777",
            "extra": "mean: 7.622166380728132 usec\nrounds: 33171"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_roundtrip_medium",
            "value": 15132.191299320697,
            "unit": "iter/sec",
            "range": "stddev: 0.000003912142029206345",
            "extra": "mean: 66.08428219149538 usec\nrounds: 9692"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_roundtrip_large",
            "value": 1888.072512023295,
            "unit": "iter/sec",
            "range": "stddev: 0.000018982776523728316",
            "extra": "mean: 529.6406751499076 usec\nrounds: 1650"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_to_dict_large",
            "value": 9339.09533759858,
            "unit": "iter/sec",
            "range": "stddev: 0.000006287785863941112",
            "extra": "mean: 107.07675249593677 usec\nrounds: 7014"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::test_from_dict_large",
            "value": 5966.885860680715,
            "unit": "iter/sec",
            "range": "stddev: 0.000008661423050279926",
            "extra": "mean: 167.59160864624246 usec\nrounds: 4860"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_zerodep_small",
            "value": 492417.44402141805,
            "unit": "iter/sec",
            "range": "stddev: 5.102774617656379e-7",
            "extra": "mean: 2.030797267930468 usec\nrounds: 66191"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_google_small",
            "value": 5510795.129039285,
            "unit": "iter/sec",
            "range": "stddev: 3.161929597669516e-8",
            "extra": "mean: 181.462017110829 nsec\nrounds: 198847"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_zerodep_medium",
            "value": 57613.3848965224,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017662361702772591",
            "extra": "mean: 17.357077731087465 usec\nrounds: 22166"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_google_medium",
            "value": 3091514.8074836256,
            "unit": "iter/sec",
            "range": "stddev: 5.1065995988707616e-8",
            "extra": "mean: 323.46602305746734 nsec\nrounds: 153304"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_zerodep_large",
            "value": 8020.646298791514,
            "unit": "iter/sec",
            "range": "stddev: 0.000006576323461371961",
            "extra": "mean: 124.67823199617615 usec\nrounds: 5638"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestEncodeComparison::test_google_large",
            "value": 411582.92646329623,
            "unit": "iter/sec",
            "range": "stddev: 4.6988481051726735e-7",
            "extra": "mean: 2.429644029680558 usec\nrounds: 161005"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_zerodep_small",
            "value": 195125.47439239785,
            "unit": "iter/sec",
            "range": "stddev: 0.000001022061903037344",
            "extra": "mean: 5.124907463333041 usec\nrounds: 40924"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_google_small",
            "value": 1246649.8638148527,
            "unit": "iter/sec",
            "range": "stddev: 0.00002090209763490146",
            "extra": "mean: 802.1498489880042 nsec\nrounds: 150558"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_zerodep_medium",
            "value": 21713.969162936904,
            "unit": "iter/sec",
            "range": "stddev: 0.0000035724493437613452",
            "extra": "mean: 46.053302945040464 usec\nrounds: 13382"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_google_medium",
            "value": 670580.9316687473,
            "unit": "iter/sec",
            "range": "stddev: 0.00005437414850077437",
            "extra": "mean: 1.4912443118707388 usec\nrounds: 102062"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_zerodep_large",
            "value": 2520.8876733979064,
            "unit": "iter/sec",
            "range": "stddev: 0.00002135648795952458",
            "extra": "mean: 396.6856637654542 usec\nrounds: 2183"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestDecodeComparison::test_google_large",
            "value": 189172.8832803669,
            "unit": "iter/sec",
            "range": "stddev: 0.00008027728977047838",
            "extra": "mean: 5.2861698921083375 usec\nrounds: 42474"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_zerodep_small",
            "value": 135804.95171974297,
            "unit": "iter/sec",
            "range": "stddev: 0.000001256011193896739",
            "extra": "mean: 7.363501752599368 usec\nrounds: 22537"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_google_small",
            "value": 980240.5707969627,
            "unit": "iter/sec",
            "range": "stddev: 7.575523003761538e-7",
            "extra": "mean: 1.0201577345314041 usec\nrounds: 111396"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_zerodep_medium",
            "value": 14907.779650346984,
            "unit": "iter/sec",
            "range": "stddev: 0.000007356035137148157",
            "extra": "mean: 67.07907035483481 usec\nrounds: 9381"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_google_medium",
            "value": 539794.730601338,
            "unit": "iter/sec",
            "range": "stddev: 0.000001031554134335158",
            "extra": "mean: 1.8525560612382925 usec\nrounds: 88091"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_zerodep_large",
            "value": 1897.2202112342814,
            "unit": "iter/sec",
            "range": "stddev: 0.000016027157607810155",
            "extra": "mean: 527.0869422951309 usec\nrounds: 1629"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestRoundtripComparison::test_google_large",
            "value": 143207.92069710308,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018438842241581518",
            "extra": "mean: 6.982853986931945 usec\nrounds: 28251"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[10items]",
            "value": 181866.14271157695,
            "unit": "iter/sec",
            "range": "stddev: 8.486930441450635e-7",
            "extra": "mean: 5.498549565577515 usec\nrounds: 44981"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[50items]",
            "value": 95242.9102521505,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013379443625094724",
            "extra": "mean: 10.499469171537847 usec\nrounds: 45640"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[100items]",
            "value": 60270.69625904845,
            "unit": "iter/sec",
            "range": "stddev: 0.0000018160931692896787",
            "extra": "mean: 16.59181098061182 usec\nrounds: 32748"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[500items]",
            "value": 11523.947598709348,
            "unit": "iter/sec",
            "range": "stddev: 0.000004378750821255182",
            "extra": "mean: 86.7758197817558 usec\nrounds: 7097"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[1Kitems]",
            "value": 5593.493947078019,
            "unit": "iter/sec",
            "range": "stddev: 0.000008745679292965704",
            "extra": "mean: 178.77913330403962 usec\nrounds: 4366"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[5Kitems]",
            "value": 1123.959069321224,
            "unit": "iter/sec",
            "range": "stddev: 0.000019693186982187403",
            "extra": "mean: 889.712114342309 usec\nrounds: 1032"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[10Kitems]",
            "value": 569.8143850788493,
            "unit": "iter/sec",
            "range": "stddev: 0.00003441447150002531",
            "extra": "mean: 1.754957449629185 msec\nrounds: 536"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_zerodep[50Kitems]",
            "value": 81.61266129032558,
            "unit": "iter/sec",
            "range": "stddev: 0.00014077256003056717",
            "extra": "mean: 12.253000750001775 msec\nrounds: 80"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[10items]",
            "value": 85182.74782952384,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014159998765680403",
            "extra": "mean: 11.739466329511924 usec\nrounds: 27309"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[50items]",
            "value": 40271.95178952353,
            "unit": "iter/sec",
            "range": "stddev: 0.000002403855024297235",
            "extra": "mean: 24.83117791822901 usec\nrounds: 17508"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[100items]",
            "value": 23832.076219526803,
            "unit": "iter/sec",
            "range": "stddev: 0.0000031087493561859024",
            "extra": "mean: 41.96025519508243 usec\nrounds: 16650"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[500items]",
            "value": 4099.941320370597,
            "unit": "iter/sec",
            "range": "stddev: 0.000012959495993266116",
            "extra": "mean: 243.9059298316028 usec\nrounds: 3748"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[1Kitems]",
            "value": 1961.2801733083884,
            "unit": "iter/sec",
            "range": "stddev: 0.00001787571573818186",
            "extra": "mean: 509.8710595300357 usec\nrounds: 1831"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[5Kitems]",
            "value": 381.89220873624066,
            "unit": "iter/sec",
            "range": "stddev: 0.00004585064692717546",
            "extra": "mean: 2.6185399364632347 msec\nrounds: 362"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[10Kitems]",
            "value": 185.89662029663916,
            "unit": "iter/sec",
            "range": "stddev: 0.00030344785302193974",
            "extra": "mean: 5.379333945954902 msec\nrounds: 185"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_zerodep[50Kitems]",
            "value": 30.902939356869034,
            "unit": "iter/sec",
            "range": "stddev: 0.0002531526168929082",
            "extra": "mean: 32.35938136666997 msec\nrounds: 30"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[10items]",
            "value": 52469.08076169997,
            "unit": "iter/sec",
            "range": "stddev: 0.0000030238349764369834",
            "extra": "mean: 19.058843522373166 usec\nrounds: 12513"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[50items]",
            "value": 27016.056595952712,
            "unit": "iter/sec",
            "range": "stddev: 0.0000028548226024772974",
            "extra": "mean: 37.01502461872287 usec\nrounds: 16084"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[100items]",
            "value": 16444.87606531075,
            "unit": "iter/sec",
            "range": "stddev: 0.000005027009727112062",
            "extra": "mean: 60.809214738287146 usec\nrounds: 11684"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[500items]",
            "value": 2943.461176552222,
            "unit": "iter/sec",
            "range": "stddev: 0.0000565730932648338",
            "extra": "mean: 339.73609299353313 usec\nrounds: 2484"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[1Kitems]",
            "value": 1437.0282874875957,
            "unit": "iter/sec",
            "range": "stddev: 0.00001445366657778162",
            "extra": "mean: 695.8805256007404 usec\nrounds: 1328"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[5Kitems]",
            "value": 279.5418715107708,
            "unit": "iter/sec",
            "range": "stddev: 0.00005661512292839076",
            "extra": "mean: 3.5772816236635583 msec\nrounds: 279"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[10Kitems]",
            "value": 139.612146551116,
            "unit": "iter/sec",
            "range": "stddev: 0.00020027531463046334",
            "extra": "mean: 7.162700557962349 msec\nrounds: 138"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[50Kitems]",
            "value": 22.473991057015883,
            "unit": "iter/sec",
            "range": "stddev: 0.0002822330256369961",
            "extra": "mean: 44.495879590902575 msec\nrounds: 22"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[10items]",
            "value": 4545015.0206448315,
            "unit": "iter/sec",
            "range": "stddev: 3.130392608800059e-8",
            "extra": "mean: 220.02127505799163 nsec\nrounds: 196503"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[50items]",
            "value": 4092349.803393804,
            "unit": "iter/sec",
            "range": "stddev: 4.1669920667221765e-8",
            "extra": "mean: 244.35838773378939 nsec\nrounds: 191205"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[100items]",
            "value": 3372987.047487708,
            "unit": "iter/sec",
            "range": "stddev: 5.4245303949676586e-8",
            "extra": "mean: 296.4731218712586 nsec\nrounds: 196464"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[500items]",
            "value": 303705.36167749704,
            "unit": "iter/sec",
            "range": "stddev: 6.086965596016883e-7",
            "extra": "mean: 3.2926649515720245 usec\nrounds: 178222"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[1Kitems]",
            "value": 143133.9890802901,
            "unit": "iter/sec",
            "range": "stddev: 9.443546757689452e-7",
            "extra": "mean: 6.9864607730526975 usec\nrounds: 106191"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[5Kitems]",
            "value": 27433.621394846476,
            "unit": "iter/sec",
            "range": "stddev: 0.000002260353573364672",
            "extra": "mean: 36.45162210293732 usec\nrounds: 21273"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[10Kitems]",
            "value": 13686.593792244166,
            "unit": "iter/sec",
            "range": "stddev: 0.000003017837161991768",
            "extra": "mean: 73.06419808898498 usec\nrounds: 11934"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_encode_google[50Kitems]",
            "value": 2504.0561356014528,
            "unit": "iter/sec",
            "range": "stddev: 0.000014730037516066247",
            "extra": "mean: 399.35206954128796 usec\nrounds: 1970"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[10items]",
            "value": 1170756.358993641,
            "unit": "iter/sec",
            "range": "stddev: 8.424600067159753e-7",
            "extra": "mean: 854.1486811650377 nsec\nrounds: 181489"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[50items]",
            "value": 1014378.1782098073,
            "unit": "iter/sec",
            "range": "stddev: 0.000005713695026354675",
            "extra": "mean: 985.8256235015009 nsec\nrounds: 176960"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[100items]",
            "value": 873988.0993599602,
            "unit": "iter/sec",
            "range": "stddev: 5.277994627947915e-7",
            "extra": "mean: 1.1441803392200887 usec\nrounds: 162285"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[500items]",
            "value": 260931.01533539654,
            "unit": "iter/sec",
            "range": "stddev: 0.000015259397726606726",
            "extra": "mean: 3.832430570641884 usec\nrounds: 142390"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[1Kitems]",
            "value": 149072.5884381111,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016877020886462509",
            "extra": "mean: 6.708141385866923 usec\nrounds: 68083"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[5Kitems]",
            "value": 31789.416838050576,
            "unit": "iter/sec",
            "range": "stddev: 0.00004500503852370612",
            "extra": "mean: 31.457009894029973 usec\nrounds: 22841"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[10Kitems]",
            "value": 16225.490161679541,
            "unit": "iter/sec",
            "range": "stddev: 0.00008743181982189055",
            "extra": "mean: 61.63142007023888 usec\nrounds: 11679"
          },
          {
            "name": "protobuf/test_protobuf_benchmark.py::TestScaleCurve::test_decode_google[50Kitems]",
            "value": 3077.411600178718,
            "unit": "iter/sec",
            "range": "stddev: 0.00001469816608225507",
            "extra": "mean: 324.9484079224001 usec\nrounds: 2878"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParseSimple::test_zerodep",
            "value": 71651.7937102143,
            "unit": "iter/sec",
            "range": "stddev: 0.00012851596676368267",
            "extra": "mean: 13.956384735382349 usec\nrounds: 26218"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParseSimple::test_packaging",
            "value": 171452.4023160365,
            "unit": "iter/sec",
            "range": "stddev: 7.874039581699734e-7",
            "extra": "mean: 5.8325225339025 usec\nrounds: 55451"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParsePrerelease::test_zerodep",
            "value": 50105.52039970764,
            "unit": "iter/sec",
            "range": "stddev: 0.00000416968494643357",
            "extra": "mean: 19.95788072896325 usec\nrounds: 21732"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParsePrerelease::test_packaging",
            "value": 48732.57454506456,
            "unit": "iter/sec",
            "range": "stddev: 0.0000022110324736560732",
            "extra": "mean: 20.520155344455855 usec\nrounds: 20934"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParseComplex::test_zerodep",
            "value": 45005.44862055923,
            "unit": "iter/sec",
            "range": "stddev: 0.0000033179594363664223",
            "extra": "mean: 22.219531871151784 usec\nrounds: 14998"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestParseComplex::test_packaging",
            "value": 46080.398951944386,
            "unit": "iter/sec",
            "range": "stddev: 0.000002455969830033806",
            "extra": "mean: 21.701201003985766 usec\nrounds: 18532"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestSort::test_zerodep",
            "value": 599827.6684542008,
            "unit": "iter/sec",
            "range": "stddev: 4.538747995325928e-7",
            "extra": "mean: 1.6671455029359883 usec\nrounds: 31587"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestSort::test_packaging",
            "value": 540268.437680499,
            "unit": "iter/sec",
            "range": "stddev: 4.017373630324058e-7",
            "extra": "mean: 1.8509317410678992 usec\nrounds: 43115"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestCompare::test_zerodep",
            "value": 309356.3470472288,
            "unit": "iter/sec",
            "range": "stddev: 5.865523815157415e-7",
            "extra": "mean: 3.232518128510653 usec\nrounds: 81281"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestCompare::test_packaging",
            "value": 278948.3607749079,
            "unit": "iter/sec",
            "range": "stddev: 5.580241349595438e-7",
            "extra": "mean: 3.5848929071389346 usec\nrounds: 74935"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestPropertyAccess::test_zerodep",
            "value": 857391.1993380262,
            "unit": "iter/sec",
            "range": "stddev: 3.453878445331307e-7",
            "extra": "mean: 1.1663287432528804 usec\nrounds: 32682"
          },
          {
            "name": "semver/test_semver_benchmark.py::TestPropertyAccess::test_packaging",
            "value": 110127.89065491964,
            "unit": "iter/sec",
            "range": "stddev: 0.000001924000447251073",
            "extra": "mean: 9.080351889544957 usec\nrounds: 29245"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSmall::test_zerodep",
            "value": 3588.3514716415534,
            "unit": "iter/sec",
            "range": "stddev: 0.0000792119882136291",
            "extra": "mean: 278.67950168842646 usec\nrounds: 1778"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSmall::test_readability_lxml",
            "value": 1332.2249452124208,
            "unit": "iter/sec",
            "range": "stddev: 0.00007472311814428359",
            "extra": "mean: 750.6239870328744 usec\nrounds: 617"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSmall::test_mozilla_js",
            "value": 59.81367129234874,
            "unit": "iter/sec",
            "range": "stddev: 0.0036116082289625864",
            "extra": "mean: 16.718585874997416 msec\nrounds: 8"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestMedium::test_zerodep",
            "value": 363.97018549038216,
            "unit": "iter/sec",
            "range": "stddev: 0.0000992241062041651",
            "extra": "mean: 2.7474777876453973 msec\nrounds: 259"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestMedium::test_readability_lxml",
            "value": 249.0838956366055,
            "unit": "iter/sec",
            "range": "stddev: 0.0003385304211070263",
            "extra": "mean: 4.014711579181836 msec\nrounds: 221"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestMedium::test_mozilla_js",
            "value": 36.52572551315939,
            "unit": "iter/sec",
            "range": "stddev: 0.0070719212872556525",
            "extra": "mean: 27.37796405001518 msec\nrounds: 20"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestLarge::test_zerodep",
            "value": 29.355576702975913,
            "unit": "iter/sec",
            "range": "stddev: 0.0007623110372426497",
            "extra": "mean: 34.065077655198145 msec\nrounds: 29"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestLarge::test_readability_lxml",
            "value": 29.62837526769278,
            "unit": "iter/sec",
            "range": "stddev: 0.0005560172537761831",
            "extra": "mean: 33.75142885713395 msec\nrounds: 28"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestLarge::test_mozilla_js",
            "value": 1.5208897413531588,
            "unit": "iter/sec",
            "range": "stddev: 0.14762812403662412",
            "extra": "mean: 657.5098593999883 msec\nrounds: 5"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestIsProbablyReadable::test_zerodep",
            "value": 608.9809504943158,
            "unit": "iter/sec",
            "range": "stddev: 0.0003271849393349659",
            "extra": "mean: 1.6420874892528086 msec\nrounds: 558"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticSmall::test_zerodep",
            "value": 2291.8389160759934,
            "unit": "iter/sec",
            "range": "stddev: 0.000046415667793863917",
            "extra": "mean: 436.33084026348814 usec\nrounds: 1972"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticSmall::test_readability_lxml",
            "value": 1111.3083348618966,
            "unit": "iter/sec",
            "range": "stddev: 0.00011479342486828214",
            "extra": "mean: 899.840277112896 usec\nrounds: 830"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticSmall::test_mozilla_js",
            "value": 106.17472999450332,
            "unit": "iter/sec",
            "range": "stddev: 0.0029243932746922507",
            "extra": "mean: 9.418436948714351 msec\nrounds: 78"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticMedium::test_zerodep",
            "value": 923.3197339924058,
            "unit": "iter/sec",
            "range": "stddev: 0.00009677008485597244",
            "extra": "mean: 1.0830484426841296 msec\nrounds: 506"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticMedium::test_readability_lxml",
            "value": 384.2679726942981,
            "unit": "iter/sec",
            "range": "stddev: 0.00017071708916798406",
            "extra": "mean: 2.6023506278404924 msec\nrounds: 352"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticMedium::test_mozilla_js",
            "value": 72.2184629503854,
            "unit": "iter/sec",
            "range": "stddev: 0.0027497718367810262",
            "extra": "mean: 13.846874596140424 msec\nrounds: 52"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticLarge::test_zerodep",
            "value": 194.5956342524464,
            "unit": "iter/sec",
            "range": "stddev: 0.0002209693838341311",
            "extra": "mean: 5.138861433564912 msec\nrounds: 143"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticLarge::test_readability_lxml",
            "value": 71.4175359618159,
            "unit": "iter/sec",
            "range": "stddev: 0.0008771170139653813",
            "extra": "mean: 14.002163285704228 msec\nrounds: 70"
          },
          {
            "name": "readability/test_readability_benchmark.py::TestSyntheticLarge::test_mozilla_js",
            "value": 21.76222232459573,
            "unit": "iter/sec",
            "range": "stddev: 0.00335370857915182",
            "extra": "mean: 45.951189409079646 msec\nrounds: 22"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfTiny::test_zerodep",
            "value": 52443.533428839735,
            "unit": "iter/sec",
            "range": "stddev: 0.000001956827357158021",
            "extra": "mean: 19.068127843767297 usec\nrounds: 11467"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfTiny::test_allof_merge_js",
            "value": 5651.811095851807,
            "unit": "iter/sec",
            "range": "stddev: 0.00008145109619453433",
            "extra": "mean: 176.93443447427995 usec\nrounds: 847"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfSmall::test_zerodep",
            "value": 26003.013262124045,
            "unit": "iter/sec",
            "range": "stddev: 0.000016168645492921316",
            "extra": "mean: 38.45708148972868 usec\nrounds: 11621"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfSmall::test_allof_merge_js",
            "value": 5303.9386087966495,
            "unit": "iter/sec",
            "range": "stddev: 0.000055500299473132985",
            "extra": "mean: 188.53913549102685 usec\nrounds: 1513"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfMedium::test_zerodep",
            "value": 10176.479690741267,
            "unit": "iter/sec",
            "range": "stddev: 0.000007730865769154887",
            "extra": "mean: 98.2658080583423 usec\nrounds: 5908"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfMedium::test_allof_merge_js",
            "value": 2679.421686619412,
            "unit": "iter/sec",
            "range": "stddev: 0.00008091426544499941",
            "extra": "mean: 373.21486386179316 usec\nrounds: 617"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfLarge::test_zerodep",
            "value": 3512.0105685796584,
            "unit": "iter/sec",
            "range": "stddev: 0.000012589100740292821",
            "extra": "mean: 284.73718414931307 usec\nrounds: 2498"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfLarge::test_allof_merge_js",
            "value": 1046.6944724295279,
            "unit": "iter/sec",
            "range": "stddev: 0.00033551481596338673",
            "extra": "mean: 955.388631869677 usec\nrounds: 182"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfXlarge::test_zerodep",
            "value": 574.7544054909592,
            "unit": "iter/sec",
            "range": "stddev: 0.00014125303404526342",
            "extra": "mean: 1.7398735711225963 msec\nrounds: 471"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestPerfXlarge::test_allof_merge_js",
            "value": 307.1833242351117,
            "unit": "iter/sec",
            "range": "stddev: 0.0005051201689248727",
            "extra": "mean: 3.255385045688942 msec\nrounds: 197"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchValidateMedium::test_ours",
            "value": 35730.39818498858,
            "unit": "iter/sec",
            "range": "stddev: 0.0000029905606717337494",
            "extra": "mean: 27.987373519395316 usec\nrounds: 10891"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchValidateMedium::test_jsonschema_ref",
            "value": 248.0113630814571,
            "unit": "iter/sec",
            "range": "stddev: 0.00007808238499466512",
            "extra": "mean: 4.032073319445283 msec\nrounds: 216"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchValidateLarge::test_ours",
            "value": 11300.37963905569,
            "unit": "iter/sec",
            "range": "stddev: 0.000005455877170762674",
            "extra": "mean: 88.49260219044857 usec\nrounds: 5847"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchValidateLarge::test_jsonschema_ref",
            "value": 84.21106388282855,
            "unit": "iter/sec",
            "range": "stddev: 0.0004011242547448404",
            "extra": "mean: 11.874924195131914 msec\nrounds: 82"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchResolveOnceVsEveryTime::test_resolve_every_time",
            "value": 1548.4289346965868,
            "unit": "iter/sec",
            "range": "stddev: 0.000015009629340638408",
            "extra": "mean: 645.8158831783578 usec\nrounds: 1344"
          },
          {
            "name": "jsonschema/test_jsonschema_benchmark.py::TestBenchResolveOnceVsEveryTime::test_resolve_once",
            "value": 5378.446275997383,
            "unit": "iter/sec",
            "range": "stddev: 0.000007344024718127858",
            "extra": "mean: 185.9273010614128 usec\nrounds: 4813"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeSmallRGBA::test_zerodep",
            "value": 697.6024187371008,
            "unit": "iter/sec",
            "range": "stddev: 0.00004794833569314639",
            "extra": "mean: 1.4334812683280862 msec\nrounds: 641"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeSmallRGBA::test_pillow",
            "value": 17525.030678684663,
            "unit": "iter/sec",
            "range": "stddev: 0.000005201904155294732",
            "extra": "mean: 57.061241051993115 usec\nrounds: 3688"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumRGBA::test_zerodep",
            "value": 38.89804631459529,
            "unit": "iter/sec",
            "range": "stddev: 0.0003105221391704589",
            "extra": "mean: 25.70823202564754 msec\nrounds: 39"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumRGBA::test_pillow",
            "value": 817.9494822657206,
            "unit": "iter/sec",
            "range": "stddev: 0.000018342388641815383",
            "extra": "mean: 1.2225693905080781 msec\nrounds: 758"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeLargeRGBA::test_zerodep",
            "value": 2.1071366108373306,
            "unit": "iter/sec",
            "range": "stddev: 0.007782910347971606",
            "extra": "mean: 474.5776780000142 msec\nrounds: 5"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeLargeRGBA::test_pillow",
            "value": 46.66096935507322,
            "unit": "iter/sec",
            "range": "stddev: 0.00014722248224499442",
            "extra": "mean: 21.431187860465542 msec\nrounds: 43"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumRGB::test_zerodep",
            "value": 44.582346823872,
            "unit": "iter/sec",
            "range": "stddev: 0.0014011266815590747",
            "extra": "mean: 22.430402866646343 msec\nrounds: 45"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumRGB::test_pillow",
            "value": 1002.0613551598914,
            "unit": "iter/sec",
            "range": "stddev: 0.000022100865048417933",
            "extra": "mean: 997.9428852841426 usec\nrounds: 863"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumGray::test_zerodep",
            "value": 176.5805544672526,
            "unit": "iter/sec",
            "range": "stddev: 0.00007492594905218376",
            "extra": "mean: 5.663137727803733 msec\nrounds: 169"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeMediumGray::test_pillow",
            "value": 3661.6642614117277,
            "unit": "iter/sec",
            "range": "stddev: 0.000019463968044942892",
            "extra": "mean: 273.09986077600064 usec\nrounds: 2593"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeSmallRGBA::test_zerodep",
            "value": 74.96090586145561,
            "unit": "iter/sec",
            "range": "stddev: 0.00015427548898581467",
            "extra": "mean: 13.34028702705677 msec\nrounds: 74"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeSmallRGBA::test_pillow",
            "value": 1888.979791914928,
            "unit": "iter/sec",
            "range": "stddev: 0.000025538809672168665",
            "extra": "mean: 529.3862879211975 usec\nrounds: 1490"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeMediumRGBA::test_zerodep",
            "value": 4.446195779224422,
            "unit": "iter/sec",
            "range": "stddev: 0.0020340917425718686",
            "extra": "mean: 224.9113736000254 msec\nrounds: 5"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeMediumRGBA::test_pillow",
            "value": 92.5576736825089,
            "unit": "iter/sec",
            "range": "stddev: 0.0002983629392778128",
            "extra": "mean: 10.80407447825663 msec\nrounds: 92"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeLargeRGBA::test_zerodep",
            "value": 0.273912478335365,
            "unit": "iter/sec",
            "range": "stddev: 0.00925656595455005",
            "extra": "mean: 3.650801183200019 sec\nrounds: 5"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeLargeRGBA::test_pillow",
            "value": 5.647197465549988,
            "unit": "iter/sec",
            "range": "stddev: 0.0022698135780961437",
            "extra": "mean: 177.0789858333046 msec\nrounds: 6"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeBmpMediumRGB::test_zerodep",
            "value": 1634.137774922791,
            "unit": "iter/sec",
            "range": "stddev: 0.00001581753151072302",
            "extra": "mean: 611.9435064447044 usec\nrounds: 1473"
          },
          {
            "name": "png/test_png_benchmark.py::TestDecodeBmpMediumRGB::test_pillow",
            "value": 10823.533413294175,
            "unit": "iter/sec",
            "range": "stddev: 0.0000055425140696813355",
            "extra": "mean: 92.39127019017046 usec\nrounds: 4160"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeBmpMediumRGB::test_zerodep",
            "value": 1699.961625575535,
            "unit": "iter/sec",
            "range": "stddev: 0.00001330443931728885",
            "extra": "mean: 588.2485727649542 usec\nrounds: 1498"
          },
          {
            "name": "png/test_png_benchmark.py::TestEncodeBmpMediumRGB::test_pillow",
            "value": 12169.0087112696,
            "unit": "iter/sec",
            "range": "stddev: 0.000005138504940868696",
            "extra": "mean: 82.17596221078466 usec\nrounds: 5213"
          },
          {
            "name": "png/test_png_benchmark.py::TestMatrixRoundTrip::test_zerodep_encode",
            "value": 11.891898174243558,
            "unit": "iter/sec",
            "range": "stddev: 0.00044822662998341925",
            "extra": "mean: 84.09086466665865 msec\nrounds: 12"
          },
          {
            "name": "png/test_png_benchmark.py::TestMatrixRoundTrip::test_zerodep_decode",
            "value": 61.54129267892328,
            "unit": "iter/sec",
            "range": "stddev: 0.0005734070961760795",
            "extra": "mean: 16.24925243636426 msec\nrounds: 55"
          },
          {
            "name": "png/test_png_benchmark.py::TestMatrixRoundTrip::test_pillow_encode",
            "value": 388.2903184172953,
            "unit": "iter/sec",
            "range": "stddev: 0.00014847332267597872",
            "extra": "mean: 2.5753925672833824 msec\nrounds: 379"
          },
          {
            "name": "png/test_png_benchmark.py::TestMatrixRoundTrip::test_pillow_decode",
            "value": 4028.6990393943206,
            "unit": "iter/sec",
            "range": "stddev: 0.000010938242910226394",
            "extra": "mean: 248.21908765623286 usec\nrounds: 1928"
          },
          {
            "name": "llmstxt/test_llmstxt_benchmark.py::TestParseSmall::test_zerodep",
            "value": 85017.65506281306,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015338980894450847",
            "extra": "mean: 11.762262782491193 usec\nrounds: 19480"
          },
          {
            "name": "llmstxt/test_llmstxt_benchmark.py::TestParseMedium::test_zerodep",
            "value": 20881.92058386855,
            "unit": "iter/sec",
            "range": "stddev: 0.0000032672315012634654",
            "extra": "mean: 47.88831544415067 usec\nrounds: 13752"
          },
          {
            "name": "llmstxt/test_llmstxt_benchmark.py::TestParseLarge::test_zerodep",
            "value": 826.9170262662967,
            "unit": "iter/sec",
            "range": "stddev: 0.000026929907006910386",
            "extra": "mean: 1.2093111741999183 msec\nrounds: 620"
          },
          {
            "name": "llmstxt/test_llmstxt_benchmark.py::TestCandidateUrls::test_zerodep",
            "value": 76353.5599483053,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013838383815100405",
            "extra": "mean: 13.096966279988044 usec\nrounds: 16875"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateDefault::test_zerodep",
            "value": 185604.19022937148,
            "unit": "iter/sec",
            "range": "stddev: 0.0000087531155738583",
            "extra": "mean: 5.387809395704861 usec\nrounds: 22628"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateDefault::test_ua_generator",
            "value": 76045.62806654777,
            "unit": "iter/sec",
            "range": "stddev: 0.000002983191830282935",
            "extra": "mean: 13.149999880662396 usec\nrounds: 8423"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateChromeDesktop::test_zerodep",
            "value": 201793.2200756379,
            "unit": "iter/sec",
            "range": "stddev: 0.0000055410632729326595",
            "extra": "mean: 4.955567880948484 usec\nrounds: 63862"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateChromeDesktop::test_ua_generator",
            "value": 83842.38094475726,
            "unit": "iter/sec",
            "range": "stddev: 0.000002041936488519107",
            "extra": "mean: 11.927142201017503 usec\nrounds: 23094"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateEdgeMobile::test_zerodep",
            "value": 192085.8366072024,
            "unit": "iter/sec",
            "range": "stddev: 0.0000056741700950338714",
            "extra": "mean: 5.206005906853542 usec\nrounds: 53663"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestGenerateEdgeMobile::test_ua_generator",
            "value": 68318.47041882295,
            "unit": "iter/sec",
            "range": "stddev: 0.0000027679307231282687",
            "extra": "mean: 14.637330049539315 usec\nrounds: 19691"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestHeadersGet::test_zerodep",
            "value": 126926.96968692218,
            "unit": "iter/sec",
            "range": "stddev: 0.0000066404337093222064",
            "extra": "mean: 7.878546241721504 usec\nrounds: 22415"
          },
          {
            "name": "useragent/test_useragent_benchmark.py::TestHeadersGet::test_ua_generator",
            "value": 61856.30430692787,
            "unit": "iter/sec",
            "range": "stddev: 0.0000025492186284631914",
            "extra": "mean: 16.16650091214713 usec\nrounds: 12633"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetJSON::test_zerodep",
            "value": 2256.293891860216,
            "unit": "iter/sec",
            "range": "stddev: 0.000032948175824978895",
            "extra": "mean: 443.2046745362341 usec\nrounds: 805"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetJSON::test_flask",
            "value": 1287.894323183062,
            "unit": "iter/sec",
            "range": "stddev: 0.00006671577691600271",
            "extra": "mean: 776.4612220111942 usec\nrounds: 536"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetJSON::test_microdot",
            "value": 1237.4040256522837,
            "unit": "iter/sec",
            "range": "stddev: 0.00011792947262664788",
            "extra": "mean: 808.143483671682 usec\nrounds: 980"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetJSON::test_bottle",
            "value": 1387.4811689312978,
            "unit": "iter/sec",
            "range": "stddev: 0.00007793607023275418",
            "extra": "mean: 720.7305024328699 usec\nrounds: 824"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestPostJSON::test_zerodep",
            "value": 1730.7894836670275,
            "unit": "iter/sec",
            "range": "stddev: 0.000056125775778759715",
            "extra": "mean: 577.7710168895283 usec\nrounds: 1125"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestPostJSON::test_flask",
            "value": 1087.5079026061971,
            "unit": "iter/sec",
            "range": "stddev: 0.00009408091581117133",
            "extra": "mean: 919.5335478514817 usec\nrounds: 836"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestPostJSON::test_microdot",
            "value": 1173.6261635604237,
            "unit": "iter/sec",
            "range": "stddev: 0.0003266041399067255",
            "extra": "mean: 852.0600776028247 usec\nrounds: 902"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestPostJSON::test_bottle",
            "value": 1401.2466536946117,
            "unit": "iter/sec",
            "range": "stddev: 0.00008348500255062817",
            "extra": "mean: 713.6502323579789 usec\nrounds: 1162"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetText::test_zerodep",
            "value": 2105.653748072592,
            "unit": "iter/sec",
            "range": "stddev: 0.00005790799869494419",
            "extra": "mean: 474.91188943830343 usec\nrounds: 1411"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetText::test_flask",
            "value": 1299.614415988422,
            "unit": "iter/sec",
            "range": "stddev: 0.00007388263514204164",
            "extra": "mean: 769.4589931425543 usec\nrounds: 1021"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetText::test_microdot",
            "value": 1332.5043776298553,
            "unit": "iter/sec",
            "range": "stddev: 0.0002233204197718076",
            "extra": "mean: 750.4665776623672 usec\nrounds: 1146"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestGetText::test_bottle",
            "value": 1444.9060139864375,
            "unit": "iter/sec",
            "range": "stddev: 0.00008690357934510251",
            "extra": "mean: 692.0865373388821 usec\nrounds: 1098"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestSyncVsAsyncHandler::test_async_handler",
            "value": 1933.6177938084047,
            "unit": "iter/sec",
            "range": "stddev: 0.00003635232113633395",
            "extra": "mean: 517.1652863363578 usec\nrounds: 1383"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestSyncVsAsyncHandler::test_sync_handler",
            "value": 1682.993453520078,
            "unit": "iter/sec",
            "range": "stddev: 0.000060921640260264716",
            "extra": "mean: 594.1793759853565 usec\nrounds: 1141"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentGet::test_zerodep",
            "value": 114.4764892253725,
            "unit": "iter/sec",
            "range": "stddev: 0.0026506163711986852",
            "extra": "mean: 8.735418134908706 msec\nrounds: 126"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentGet::test_flask",
            "value": 102.97314804460092,
            "unit": "iter/sec",
            "range": "stddev: 0.0006881124617542408",
            "extra": "mean: 9.711269578423188 msec\nrounds: 102"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentGet::test_microdot",
            "value": 94.35356188902712,
            "unit": "iter/sec",
            "range": "stddev: 0.0020390961944406205",
            "extra": "mean: 10.598434017532256 msec\nrounds: 114"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentGet::test_bottle",
            "value": 0.9766127608416906,
            "unit": "iter/sec",
            "range": "stddev: 0.00011962249956345931",
            "extra": "mean: 1.0239473003999593 sec\nrounds: 5"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentPost::test_zerodep",
            "value": 106.15459823986565,
            "unit": "iter/sec",
            "range": "stddev: 0.0023038740451607025",
            "extra": "mean: 9.420223114032348 msec\nrounds: 114"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentPost::test_flask",
            "value": 96.67232721462996,
            "unit": "iter/sec",
            "range": "stddev: 0.0010892969060687717",
            "extra": "mean: 10.344221855545282 msec\nrounds: 90"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentPost::test_microdot",
            "value": 103.49761548813265,
            "unit": "iter/sec",
            "range": "stddev: 0.0012790568890023355",
            "extra": "mean: 9.662058350655073 msec\nrounds: 77"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestConcurrentPost::test_bottle",
            "value": 0.9767108681037844,
            "unit": "iter/sec",
            "range": "stddev: 0.0005045326969740215",
            "extra": "mean: 1.0238444483999956 sec\nrounds: 5"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestLargePayload::test_zerodep",
            "value": 1169.0644706958167,
            "unit": "iter/sec",
            "range": "stddev: 0.000057087999825433495",
            "extra": "mean: 855.3848184307654 usec\nrounds: 727"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestLargePayload::test_flask",
            "value": 746.3937092036152,
            "unit": "iter/sec",
            "range": "stddev: 0.00043943144439067536",
            "extra": "mean: 1.3397754933746386 msec\nrounds: 679"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestLargePayload::test_microdot",
            "value": 898.3829516680643,
            "unit": "iter/sec",
            "range": "stddev: 0.0005728458354396157",
            "extra": "mean: 1.1131110604261347 msec\nrounds: 844"
          },
          {
            "name": "httpserver/test_httpserver_benchmark.py::TestLargePayload::test_bottle",
            "value": 967.3674111992265,
            "unit": "iter/sec",
            "range": "stddev: 0.00011967674700449255",
            "extra": "mean: 1.033733396869675 msec\nrounds: 766"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestJsonRpcRoundtrip::test_zerodep",
            "value": 10351.0066403848,
            "unit": "iter/sec",
            "range": "stddev: 0.000015542730510414076",
            "extra": "mean: 96.60896130608849 usec\nrounds: 6151"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestJsonRpcRoundtrip::test_websockets",
            "value": 7050.286747956017,
            "unit": "iter/sec",
            "range": "stddev: 0.000016438872500325492",
            "extra": "mean: 141.83820257947875 usec\nrounds: 4186"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestLargePayload::test_zerodep",
            "value": 176.13230879837957,
            "unit": "iter/sec",
            "range": "stddev: 0.0001742883817044212",
            "extra": "mean: 5.677550057807453 msec\nrounds: 173"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestLargePayload::test_websockets",
            "value": 340.4388854111156,
            "unit": "iter/sec",
            "range": "stddev: 0.00027304653716612055",
            "extra": "mean: 2.937384778452659 msec\nrounds: 334"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestBurstMessages::test_zerodep",
            "value": 151.794554190178,
            "unit": "iter/sec",
            "range": "stddev: 0.001179531653877275",
            "extra": "mean: 6.58785162178569 msec\nrounds: 156"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestBurstMessages::test_websockets",
            "value": 124.2389347351811,
            "unit": "iter/sec",
            "range": "stddev: 0.0008213034406528406",
            "extra": "mean: 8.049006554439066 msec\nrounds: 101"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestConnectionSetup::test_zerodep",
            "value": 2208.340016912815,
            "unit": "iter/sec",
            "range": "stddev: 0.00006578173500399522",
            "extra": "mean: 452.828818180801 usec\nrounds: 1364"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestConnectionSetup::test_websockets",
            "value": 716.0524349121533,
            "unit": "iter/sec",
            "range": "stddev: 0.0012043335901127698",
            "extra": "mean: 1.3965457712921285 msec\nrounds: 634"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestConcurrentMessages::test_zerodep",
            "value": 66.3176512211789,
            "unit": "iter/sec",
            "range": "stddev: 0.004353339740357526",
            "extra": "mean: 15.078941753604274 msec\nrounds: 69"
          },
          {
            "name": "websocket/test_websocket_benchmark.py::TestConcurrentMessages::test_websockets",
            "value": 47.799731579982975,
            "unit": "iter/sec",
            "range": "stddev: 0.005214497833481374",
            "extra": "mean: 20.920619571402963 msec\nrounds: 49"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestFullRenderPipeline::test_get_rendered_text",
            "value": 952.4365502411302,
            "unit": "iter/sec",
            "range": "stddev: 0.00010706527601182262",
            "extra": "mean: 1.0499387069373052 msec\nrounds: 836"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestFullRenderPipeline::test_get_rendered_text_fresh_client",
            "value": 597.166641749993,
            "unit": "iter/sec",
            "range": "stddev: 0.00019497014149968915",
            "extra": "mean: 1.6745744488833243 msec\nrounds: 626"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestRenderHtml::test_get_rendered_html",
            "value": 901.8902625289643,
            "unit": "iter/sec",
            "range": "stddev: 0.00014491532774458824",
            "extra": "mean: 1.1087823447565883 msec\nrounds: 963"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestMultiTarget::test_multi_target_pipeline",
            "value": 174.50530505508303,
            "unit": "iter/sec",
            "range": "stddev: 0.0008480555641631006",
            "extra": "mean: 5.730484810672935 msec\nrounds: 206"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestJsEvalThroughput::test_evaluate_burst",
            "value": 654.7775938711301,
            "unit": "iter/sec",
            "range": "stddev: 0.00016288271872658182",
            "extra": "mean: 1.5272361323298653 msec\nrounds: 529"
          },
          {
            "name": "cdp/test_cdp_benchmark.py::TestCommandThroughput::test_send_command_burst",
            "value": 168.25430609596842,
            "unit": "iter/sec",
            "range": "stddev: 0.0006941022858098359",
            "extra": "mean: 5.943384292522194 msec\nrounds: 147"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseSmall::test_zerodep",
            "value": 45149.50988397313,
            "unit": "iter/sec",
            "range": "stddev: 0.000003057376184115631",
            "extra": "mean: 22.148634671114632 usec\nrounds: 3594"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseSmall::test_python_multipart",
            "value": 22961.04874272675,
            "unit": "iter/sec",
            "range": "stddev: 0.0000038083908639572982",
            "extra": "mean: 43.55201764539456 usec\nrounds: 5497"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseMedium::test_zerodep",
            "value": 17002.913955372587,
            "unit": "iter/sec",
            "range": "stddev: 0.0000042371496293717534",
            "extra": "mean: 58.81344824920552 usec\nrounds: 8348"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseMedium::test_python_multipart",
            "value": 10583.613162768539,
            "unit": "iter/sec",
            "range": "stddev: 0.000006057319164686751",
            "extra": "mean: 94.48569072023913 usec\nrounds: 6832"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseLarge::test_zerodep",
            "value": 3674.0867507510416,
            "unit": "iter/sec",
            "range": "stddev: 0.000010887201755300242",
            "extra": "mean: 272.1764802629073 usec\nrounds: 2761"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestParseLarge::test_python_multipart",
            "value": 3432.109909807704,
            "unit": "iter/sec",
            "range": "stddev: 0.000018499981312554114",
            "extra": "mean: 291.3659603797562 usec\nrounds: 2827"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestEncodeSmall::test_zerodep",
            "value": 288662.70155850437,
            "unit": "iter/sec",
            "range": "stddev: 7.133012588494533e-7",
            "extra": "mean: 3.4642508179995195 usec\nrounds: 61084"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestEncodeMedium::test_zerodep",
            "value": 143100.69696412195,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010505888546628668",
            "extra": "mean: 6.988086160409959 usec\nrounds: 33182"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestEncodeLarge::test_zerodep",
            "value": 22601.39202267155,
            "unit": "iter/sec",
            "range": "stddev: 0.0000060882245108899375",
            "extra": "mean: 44.245062383630874 usec\nrounds: 2677"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestRoundTrip::test_small",
            "value": 39124.631916602775,
            "unit": "iter/sec",
            "range": "stddev: 0.0000024485969287507342",
            "extra": "mean: 25.559345890629167 usec\nrounds: 13247"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestRoundTrip::test_medium",
            "value": 13777.804732596473,
            "unit": "iter/sec",
            "range": "stddev: 0.00004809067067225182",
            "extra": "mean: 72.58050316492958 usec\nrounds: 8528"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseFormWithFile::test_zerodep",
            "value": 16501.921959896008,
            "unit": "iter/sec",
            "range": "stddev: 0.000009399047818069943",
            "extra": "mean: 60.599001887795964 usec\nrounds: 10591"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseFormWithFile::test_python_multipart",
            "value": 10642.32429062233,
            "unit": "iter/sec",
            "range": "stddev: 0.000005429640161887933",
            "extra": "mean: 93.96443602843108 usec\nrounds: 6839"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseMixedCharsets::test_zerodep",
            "value": 24191.384684602523,
            "unit": "iter/sec",
            "range": "stddev: 0.000004809268882132621",
            "extra": "mean: 41.337030229463714 usec\nrounds: 10057"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseMixedCharsets::test_python_multipart",
            "value": 13962.019484757895,
            "unit": "iter/sec",
            "range": "stddev: 0.000004455272220193213",
            "extra": "mean: 71.62287669714853 usec\nrounds: 7591"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseLargeBinary::test_zerodep",
            "value": 13187.849971687425,
            "unit": "iter/sec",
            "range": "stddev: 0.000010261633219497886",
            "extra": "mean: 75.82737156904788 usec\nrounds: 7654"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestFixtureParseLargeBinary::test_python_multipart",
            "value": 9482.527781536714,
            "unit": "iter/sec",
            "range": "stddev: 0.000006716217761936756",
            "extra": "mean: 105.45711260103924 usec\nrounds: 6119"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[100B]",
            "value": 82010.32483811713,
            "unit": "iter/sec",
            "range": "stddev: 0.0000439623594258418",
            "extra": "mean: 12.193586624293134 usec\nrounds: 21143"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[500B]",
            "value": 83566.07057736159,
            "unit": "iter/sec",
            "range": "stddev: 0.0000017073083081458843",
            "extra": "mean: 11.966579176105288 usec\nrounds: 29314"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[1KB]",
            "value": 47706.111507625305,
            "unit": "iter/sec",
            "range": "stddev: 0.0000023788672309848204",
            "extra": "mean: 20.96167489652056 usec\nrounds: 20778"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[5KB]",
            "value": 19739.40924627571,
            "unit": "iter/sec",
            "range": "stddev: 0.0000048527492114738565",
            "extra": "mean: 50.66007738750706 usec\nrounds: 9743"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[10KB]",
            "value": 19102.505740089993,
            "unit": "iter/sec",
            "range": "stddev: 0.000003964063323448333",
            "extra": "mean: 52.349153226601196 usec\nrounds: 10677"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[50KB]",
            "value": 8127.1344868818005,
            "unit": "iter/sec",
            "range": "stddev: 0.000015166384580863888",
            "extra": "mean: 123.04459851305815 usec\nrounds: 5111"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[100KB]",
            "value": 6303.748741990515,
            "unit": "iter/sec",
            "range": "stddev: 0.000019605681031445514",
            "extra": "mean: 158.6357643569774 usec\nrounds: 3883"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_zerodep[500KB]",
            "value": 1991.8911020094718,
            "unit": "iter/sec",
            "range": "stddev: 0.000054163585858951524",
            "extra": "mean: 502.0354772362675 usec\nrounds: 1362"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[100B]",
            "value": 30880.324354510045,
            "unit": "iter/sec",
            "range": "stddev: 0.0000033027120369635086",
            "extra": "mean: 32.38307954670013 usec\nrounds: 12521"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[500B]",
            "value": 31009.302879245497,
            "unit": "iter/sec",
            "range": "stddev: 0.0000031135141904579466",
            "extra": "mean: 32.24838700483329 usec\nrounds: 16390"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[1KB]",
            "value": 20089.0813208279,
            "unit": "iter/sec",
            "range": "stddev: 0.00000492824537065167",
            "extra": "mean: 49.7782842345918 usec\nrounds: 12736"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[5KB]",
            "value": 10796.593195596815,
            "unit": "iter/sec",
            "range": "stddev: 0.000008335932282721556",
            "extra": "mean: 92.62180966564813 usec\nrounds: 8028"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[10KB]",
            "value": 10800.83589392803,
            "unit": "iter/sec",
            "range": "stddev: 0.000008961645980192868",
            "extra": "mean: 92.58542670407351 usec\nrounds: 7804"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[50KB]",
            "value": 5834.890151726007,
            "unit": "iter/sec",
            "range": "stddev: 0.000007361468328491206",
            "extra": "mean: 171.38283223792857 usec\nrounds: 4107"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[100KB]",
            "value": 5331.269808186566,
            "unit": "iter/sec",
            "range": "stddev: 0.000014480219247912726",
            "extra": "mean: 187.57257388557315 usec\nrounds: 4013"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_parse_python_multipart[500KB]",
            "value": 2236.671731712337,
            "unit": "iter/sec",
            "range": "stddev: 0.00003459860138420281",
            "extra": "mean: 447.0928772522315 usec\nrounds: 1499"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[100B]",
            "value": 402684.85360615724,
            "unit": "iter/sec",
            "range": "stddev: 5.087903765491877e-7",
            "extra": "mean: 2.4833315458595377 usec\nrounds: 96071"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[500B]",
            "value": 384059.6198608812,
            "unit": "iter/sec",
            "range": "stddev: 5.53215835659846e-7",
            "extra": "mean: 2.6037624063738654 usec\nrounds: 105508"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[1KB]",
            "value": 284558.11419665325,
            "unit": "iter/sec",
            "range": "stddev: 6.85338123694795e-7",
            "extra": "mean: 3.5142206463630026 usec\nrounds: 59770"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[5KB]",
            "value": 171930.4424078876,
            "unit": "iter/sec",
            "range": "stddev: 8.532131223715427e-7",
            "extra": "mean: 5.816305629154383 usec\nrounds: 54422"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[10KB]",
            "value": 165571.2961288093,
            "unit": "iter/sec",
            "range": "stddev: 0.0000010711184291540556",
            "extra": "mean: 6.039694218628519 usec\nrounds: 38449"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[50KB]",
            "value": 87107.6371408444,
            "unit": "iter/sec",
            "range": "stddev: 0.0000014440758279434847",
            "extra": "mean: 11.480049658368063 usec\nrounds: 6283"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[100KB]",
            "value": 66448.93463621262,
            "unit": "iter/sec",
            "range": "stddev: 0.00001351944362446245",
            "extra": "mean: 15.04915023054457 usec\nrounds: 9512"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_encode_zerodep[500KB]",
            "value": 20993.32460909844,
            "unit": "iter/sec",
            "range": "stddev: 0.000004098225366316456",
            "extra": "mean: 47.63418937306401 usec\nrounds: 2202"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[100B]",
            "value": 67564.65780320075,
            "unit": "iter/sec",
            "range": "stddev: 0.000002244298592631689",
            "extra": "mean: 14.800637382235463 usec\nrounds: 17233"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[500B]",
            "value": 64630.1058769901,
            "unit": "iter/sec",
            "range": "stddev: 0.000002469564269891708",
            "extra": "mean: 15.472665353562796 usec\nrounds: 22851"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[1KB]",
            "value": 37847.82812485017,
            "unit": "iter/sec",
            "range": "stddev: 0.000003020195472133285",
            "extra": "mean: 26.42159536080272 usec\nrounds: 16815"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[5KB]",
            "value": 16638.752468205137,
            "unit": "iter/sec",
            "range": "stddev: 0.0000043396445831823945",
            "extra": "mean: 60.10065970455972 usec\nrounds: 9959"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[10KB]",
            "value": 15944.930099996913,
            "unit": "iter/sec",
            "range": "stddev: 0.000005328487881641761",
            "extra": "mean: 62.715859757842 usec\nrounds: 10218"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[50KB]",
            "value": 7070.363300406588,
            "unit": "iter/sec",
            "range": "stddev: 0.000013531549836581152",
            "extra": "mean: 141.43544787047844 usec\nrounds: 5189"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[100KB]",
            "value": 5690.829279423529,
            "unit": "iter/sec",
            "range": "stddev: 0.000025829481021284114",
            "extra": "mean: 175.7213142231703 usec\nrounds: 4430"
          },
          {
            "name": "multipart/test_multipart_benchmark.py::TestScaleCurve::test_roundtrip_zerodep[500KB]",
            "value": 1763.7782932056086,
            "unit": "iter/sec",
            "range": "stddev: 0.000014801890231809007",
            "extra": "mean: 566.9646824956288 usec\nrounds: 1074"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectSmall::test_zerodep",
            "value": 497.19265143827545,
            "unit": "iter/sec",
            "range": "stddev: 0.00015243936838760613",
            "extra": "mean: 2.0112927998980012 msec\nrounds: 5"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectSmall::test_boto3",
            "value": 348.58920819188626,
            "unit": "iter/sec",
            "range": "stddev: 0.00006930927080375717",
            "extra": "mean: 2.868706134613137 msec\nrounds: 156"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectSmall::test_minio",
            "value": 537.4408266388336,
            "unit": "iter/sec",
            "range": "stddev: 0.00006472517741415025",
            "extra": "mean: 1.8606699573867906 msec\nrounds: 399"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectMedium::test_zerodep",
            "value": 352.6657827837582,
            "unit": "iter/sec",
            "range": "stddev: 0.00008162702579341724",
            "extra": "mean: 2.835545859046846 msec\nrounds: 298"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectMedium::test_boto3",
            "value": 265.7660564452142,
            "unit": "iter/sec",
            "range": "stddev: 0.00005648609591122798",
            "extra": "mean: 3.762707748971483 msec\nrounds: 247"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectMedium::test_minio",
            "value": 367.4161422219585,
            "unit": "iter/sec",
            "range": "stddev: 0.00018522021059273159",
            "extra": "mean: 2.7217094871022116 msec\nrounds: 349"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectLarge::test_zerodep",
            "value": 96.46908353849622,
            "unit": "iter/sec",
            "range": "stddev: 0.0003457854281214974",
            "extra": "mean: 10.366015342116809 msec\nrounds: 76"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectLarge::test_boto3",
            "value": 88.50437969132005,
            "unit": "iter/sec",
            "range": "stddev: 0.0004293853509233986",
            "extra": "mean: 11.298875869055706 msec\nrounds: 84"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestPutObjectLarge::test_minio",
            "value": 102.41917101736941,
            "unit": "iter/sec",
            "range": "stddev: 0.00014230558937066123",
            "extra": "mean: 9.763797051534508 msec\nrounds: 97"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectSmall::test_zerodep",
            "value": 749.8945738234291,
            "unit": "iter/sec",
            "range": "stddev: 0.00005045742135924887",
            "extra": "mean: 1.3335207839968461 msec\nrounds: 500"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectSmall::test_boto3",
            "value": 491.8518860710363,
            "unit": "iter/sec",
            "range": "stddev: 0.000044167069937868606",
            "extra": "mean: 2.033132388671117 msec\nrounds: 265"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectSmall::test_minio",
            "value": 851.1821384853246,
            "unit": "iter/sec",
            "range": "stddev: 0.00004416910212465739",
            "extra": "mean: 1.174836682756873 msec\nrounds: 725"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectMedium::test_zerodep",
            "value": 640.4636532125933,
            "unit": "iter/sec",
            "range": "stddev: 0.00019530988790214085",
            "extra": "mean: 1.5613688536171522 msec\nrounds: 608"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectMedium::test_boto3",
            "value": 452.17799820760484,
            "unit": "iter/sec",
            "range": "stddev: 0.0000867231797993182",
            "extra": "mean: 2.211518481580075 msec\nrounds: 380"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectMedium::test_minio",
            "value": 744.3642681660799,
            "unit": "iter/sec",
            "range": "stddev: 0.00012336037077494591",
            "extra": "mean: 1.3434282686133499 msec\nrounds: 685"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectLarge::test_zerodep",
            "value": 393.88596710288306,
            "unit": "iter/sec",
            "range": "stddev: 0.00020411385205875004",
            "extra": "mean: 2.538805856312215 msec\nrounds: 341"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectLarge::test_boto3",
            "value": 332.3381265670404,
            "unit": "iter/sec",
            "range": "stddev: 0.00026884355290755915",
            "extra": "mean: 3.00898368276225 msec\nrounds: 290"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestGetObjectLarge::test_minio",
            "value": 475.7889602283056,
            "unit": "iter/sec",
            "range": "stddev: 0.0002842063629497017",
            "extra": "mean: 2.101772179665862 msec\nrounds: 423"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestBucketExists::test_zerodep",
            "value": 944.7262350233005,
            "unit": "iter/sec",
            "range": "stddev: 0.00004395557010255414",
            "extra": "mean: 1.0585077061772676 msec\nrounds: 810"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestBucketExists::test_boto3",
            "value": 665.1016063759333,
            "unit": "iter/sec",
            "range": "stddev: 0.000050691525186580666",
            "extra": "mean: 1.5035296718780937 msec\nrounds: 384"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestBucketExists::test_minio",
            "value": 1112.7023168764827,
            "unit": "iter/sec",
            "range": "stddev: 0.00003719580448745775",
            "extra": "mean: 898.7129664717023 usec\nrounds: 984"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestMakeBucket::test_zerodep",
            "value": 414.105764248404,
            "unit": "iter/sec",
            "range": "stddev: 0.00013476716826733856",
            "extra": "mean: 2.414842019441544 msec\nrounds: 360"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestMakeBucket::test_boto3",
            "value": 311.44564140514666,
            "unit": "iter/sec",
            "range": "stddev: 0.00029185271494904473",
            "extra": "mean: 3.2108331826006893 msec\nrounds: 230"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestMakeBucket::test_minio",
            "value": 415.9750625973878,
            "unit": "iter/sec",
            "range": "stddev: 0.0007117711752815057",
            "extra": "mean: 2.4039902626756158 msec\nrounds: 434"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestStatObject::test_zerodep",
            "value": 893.1078427219844,
            "unit": "iter/sec",
            "range": "stddev: 0.00005265151854367102",
            "extra": "mean: 1.1196856103650743 msec\nrounds: 752"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestStatObject::test_boto3",
            "value": 564.2237082896843,
            "unit": "iter/sec",
            "range": "stddev: 0.000036091488644727834",
            "extra": "mean: 1.772346651350884 msec\nrounds: 261"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestStatObject::test_minio",
            "value": 1015.626733205611,
            "unit": "iter/sec",
            "range": "stddev: 0.00003242494382248652",
            "extra": "mean: 984.6137043318184 usec\nrounds: 115"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsSmall::test_zerodep",
            "value": 599.5755101613804,
            "unit": "iter/sec",
            "range": "stddev: 0.00008501511799519388",
            "extra": "mean: 1.6678466399183687 msec\nrounds: 511"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsSmall::test_boto3",
            "value": 296.6392473172587,
            "unit": "iter/sec",
            "range": "stddev: 0.00025931630624734665",
            "extra": "mean: 3.3710980898306078 msec\nrounds: 167"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsSmall::test_minio",
            "value": 407.9049257489266,
            "unit": "iter/sec",
            "range": "stddev: 0.00025914481759587175",
            "extra": "mean: 2.451551665290552 msec\nrounds: 242"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsMedium::test_zerodep",
            "value": 298.62756691828974,
            "unit": "iter/sec",
            "range": "stddev: 0.00035624499651816586",
            "extra": "mean: 3.348652672355661 msec\nrounds: 293"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsMedium::test_boto3",
            "value": 86.07110570466189,
            "unit": "iter/sec",
            "range": "stddev: 0.0004976376607685246",
            "extra": "mean: 11.618300843390196 msec\nrounds: 83"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsMedium::test_minio",
            "value": 115.53565569424501,
            "unit": "iter/sec",
            "range": "stddev: 0.0006796267384846032",
            "extra": "mean: 8.655336692305728 msec\nrounds: 117"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsLarge::test_zerodep",
            "value": 55.06611450319641,
            "unit": "iter/sec",
            "range": "stddev: 0.0015181679717563281",
            "extra": "mean: 18.159988388902093 msec\nrounds: 54"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsLarge::test_boto3",
            "value": 6.95567836183003,
            "unit": "iter/sec",
            "range": "stddev: 0.007508988129889134",
            "extra": "mean: 143.76742971434655 msec\nrounds: 7"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestListObjectsLarge::test_minio",
            "value": 9.63077515896557,
            "unit": "iter/sec",
            "range": "stddev: 0.0017536175066632143",
            "extra": "mean: 103.83380190005482 msec\nrounds: 10"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestCopyObject::test_zerodep",
            "value": 334.75648753522336,
            "unit": "iter/sec",
            "range": "stddev: 0.0001013648072919772",
            "extra": "mean: 2.9872460646331143 msec\nrounds: 263"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestCopyObject::test_boto3",
            "value": 271.9068948507936,
            "unit": "iter/sec",
            "range": "stddev: 0.00012693036809309974",
            "extra": "mean: 3.677729468937302 msec\nrounds: 177"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestCopyObject::test_minio",
            "value": 255.29846245175912,
            "unit": "iter/sec",
            "range": "stddev: 0.00007920773979158719",
            "extra": "mean: 3.9169840287971134 msec\nrounds: 243"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestRemoveObject::test_zerodep",
            "value": 318.7004158576666,
            "unit": "iter/sec",
            "range": "stddev: 0.0004550113000655521",
            "extra": "mean: 3.1377430032805655 msec\nrounds: 304"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestRemoveObject::test_boto3",
            "value": 226.59209155000102,
            "unit": "iter/sec",
            "range": "stddev: 0.00009925987372012485",
            "extra": "mean: 4.413216688894611 msec\nrounds: 180"
          },
          {
            "name": "s3/test_s3_benchmark.py::TestRemoveObject::test_minio",
            "value": 360.6088618718272,
            "unit": "iter/sec",
            "range": "stddev: 0.00008215307827287069",
            "extra": "mean: 2.7730877017532487 msec\nrounds: 342"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_token_bucket_acquire",
            "value": 814230.3878616438,
            "unit": "iter/sec",
            "range": "stddev: 5.05487009908165e-7",
            "extra": "mean: 1.2281536220064568 usec\nrounds: 56971"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_fixed_window_acquire",
            "value": 848881.4198315413,
            "unit": "iter/sec",
            "range": "stddev: 3.6706007887434375e-7",
            "extra": "mean: 1.1780208361710258 usec\nrounds: 123534"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_sliding_window_acquire",
            "value": 632008.9733944577,
            "unit": "iter/sec",
            "range": "stddev: 4.3861755564002357e-7",
            "extra": "mean: 1.5822560154946834 usec\nrounds: 59770"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_gcra_acquire",
            "value": 821894.1897317177,
            "unit": "iter/sec",
            "range": "stddev: 3.9154811423004994e-7",
            "extra": "mean: 1.2167016295934876 usec\nrounds: 103221"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_token_bucket_peek",
            "value": 654831.3882125068,
            "unit": "iter/sec",
            "range": "stddev: 3.8790185710920376e-7",
            "extra": "mean: 1.527110670014918 usec\nrounds: 80103"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_fixed_window_peek",
            "value": 760838.336901266,
            "unit": "iter/sec",
            "range": "stddev: 4.4709025137188317e-7",
            "extra": "mean: 1.3143396586360105 usec\nrounds: 87482"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_composite_two_buckets_acquire",
            "value": 124698.81809569396,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013288499784689733",
            "extra": "mean: 8.019322197846328 usec\nrounds: 30534"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestZerodepBenchmarks::test_composite_mixed_acquire",
            "value": 126638.47575807235,
            "unit": "iter/sec",
            "range": "stddev: 0.0000012291624684093721",
            "extra": "mean: 7.896494284330935 usec\nrounds: 44264"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestLimitsBenchmarks::test_fixed_window_hit",
            "value": 243854.86381356325,
            "unit": "iter/sec",
            "range": "stddev: 0.00003734079746306953",
            "extra": "mean: 4.100799895320274 usec\nrounds: 22878"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestLimitsBenchmarks::test_moving_window_hit",
            "value": 262056.29429369094,
            "unit": "iter/sec",
            "range": "stddev: 0.000026903737175558687",
            "extra": "mean: 3.81597397877909 usec\nrounds: 40198"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestLimitsBenchmarks::test_sliding_window_hit",
            "value": 184662.13357161375,
            "unit": "iter/sec",
            "range": "stddev: 0.0000026452134060482904",
            "extra": "mean: 5.415295386545452 usec\nrounds: 27249"
          },
          {
            "name": "ratelimit/test_ratelimit_benchmark.py::TestLimitsBenchmarks::test_fixed_window_test",
            "value": 476687.27383109956,
            "unit": "iter/sec",
            "range": "stddev: 6.030363704544468e-7",
            "extra": "mean: 2.0978114057106576 usec\nrounds: 78168"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestProfilerOverhead::test_zerodep",
            "value": 4688.9439207897,
            "unit": "iter/sec",
            "range": "stddev: 0.000010520899963989126",
            "extra": "mean: 213.26763913004584 usec\nrounds: 2663"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestProfilerOverhead::test_raw_cprofile",
            "value": 5341.180930600898,
            "unit": "iter/sec",
            "range": "stddev: 0.000006746785462600605",
            "extra": "mean: 187.22451326648786 usec\nrounds: 4372"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestProfilerOverhead::test_pyinstrument",
            "value": 3002.5501521552774,
            "unit": "iter/sec",
            "range": "stddev: 0.000036580132152738905",
            "extra": "mean: 333.0502237513616 usec\nrounds: 1743"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestOutputGeneration::test_zerodep_text",
            "value": 32882.322063256564,
            "unit": "iter/sec",
            "range": "stddev: 0.0000026009907875737622",
            "extra": "mean: 30.41147757376363 usec\nrounds: 7469"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestOutputGeneration::test_zerodep_html",
            "value": 41068.1495616773,
            "unit": "iter/sec",
            "range": "stddev: 0.0000026888998150478807",
            "extra": "mean: 24.349770093687123 usec\nrounds: 11509"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestOutputGeneration::test_pyinstrument_text",
            "value": 133652.7877272169,
            "unit": "iter/sec",
            "range": "stddev: 0.0000013658201460606687",
            "extra": "mean: 7.48207364025196 usec\nrounds: 14625"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestOutputGeneration::test_pyinstrument_html",
            "value": 6885.289563966975,
            "unit": "iter/sec",
            "range": "stddev: 0.00001005284510533314",
            "extra": "mean: 145.2371742262424 usec\nrounds: 2382"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingProfilerOverhead::test_zerodep_tracing",
            "value": 5127.73222117677,
            "unit": "iter/sec",
            "range": "stddev: 0.000020454719781840946",
            "extra": "mean: 195.01798394817675 usec\nrounds: 3302"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingProfilerOverhead::test_yappi",
            "value": 4405.75420983544,
            "unit": "iter/sec",
            "range": "stddev: 0.000016135167314134814",
            "extra": "mean: 226.97589388159517 usec\nrounds: 2827"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingOutputGeneration::test_zerodep_tracing_text",
            "value": 92503.86895447476,
            "unit": "iter/sec",
            "range": "stddev: 0.0000016041101198849823",
            "extra": "mean: 10.810358650967823 usec\nrounds: 17959"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingOutputGeneration::test_zerodep_tracing_html_table",
            "value": 67002.13997955302,
            "unit": "iter/sec",
            "range": "stddev: 0.000009645577472549864",
            "extra": "mean: 14.924896433235851 usec\nrounds: 20267"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestTracingOutputGeneration::test_zerodep_tracing_html_flamegraph",
            "value": 59837.92723733268,
            "unit": "iter/sec",
            "range": "stddev: 0.000015624907396411825",
            "extra": "mean: 16.711808817069173 usec\nrounds: 13500"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestMultiThreadOverhead::test_zerodep_tracing_multithread",
            "value": 898.0014599060471,
            "unit": "iter/sec",
            "range": "stddev: 0.0016049917348382025",
            "extra": "mean: 1.1135839357150092 msec\nrounds: 700"
          },
          {
            "name": "profiler/test_profiler_benchmark.py::TestMultiThreadOverhead::test_yappi_multithread",
            "value": 937.4457273518088,
            "unit": "iter/sec",
            "range": "stddev: 0.0000403737581182829",
            "extra": "mean: 1.0667284204546974 msec\nrounds: 792"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestFlatSearchPerformance::test_our_flat",
            "value": 428.4516872544937,
            "unit": "iter/sec",
            "range": "stddev: 0.00006344475987941403",
            "extra": "mean: 2.3339854404774822 msec\nrounds: 420"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestFlatSearchPerformance::test_faiss_flat",
            "value": 113104.67458060765,
            "unit": "iter/sec",
            "range": "stddev: 0.0000015229566687377591",
            "extra": "mean: 8.841367553622359 usec\nrounds: 19423"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestIVFSearchPerformance::test_our_ivf",
            "value": 205.83882572174636,
            "unit": "iter/sec",
            "range": "stddev: 0.00029247137742725903",
            "extra": "mean: 4.858169961345404 msec\nrounds: 207"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestBuildPerformance::test_ivf_build_500",
            "value": 2.891324585438154,
            "unit": "iter/sec",
            "range": "stddev: 0.0023561105833505335",
            "extra": "mean: 345.86224080007923 msec\nrounds: 5"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestHNSWSearchPerformance::test_our_ivf",
            "value": 224.1866499048031,
            "unit": "iter/sec",
            "range": "stddev: 0.0000928021428321647",
            "extra": "mean: 4.460568907312868 msec\nrounds: 205"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestHNSWSearchPerformance::test_hnswlib_hnsw",
            "value": 30295.78886674086,
            "unit": "iter/sec",
            "range": "stddev: 0.0000026196568878669574",
            "extra": "mean: 33.007887809048405 usec\nrounds: 15545"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestHNSWBuildPerformance::test_our_ivf_build",
            "value": 0.08788836750694533,
            "unit": "iter/sec",
            "range": "stddev: 0.07840722879833474",
            "extra": "mean: 11.378070026399973 sec\nrounds: 5"
          },
          {
            "name": "semantic_search/test_semantic_search_benchmark.py::TestHNSWBuildPerformance::test_hnswlib_build",
            "value": 13.663974553961015,
            "unit": "iter/sec",
            "range": "stddev: 0.004774302807694652",
            "extra": "mean: 73.18514800000945 msec\nrounds: 14"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestSpawnTeardown::test_ptyx",
            "value": 84.02992166649608,
            "unit": "iter/sec",
            "range": "stddev: 0.00046593056809683057",
            "extra": "mean: 11.90052281577592 msec\nrounds: 76"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestSpawnTeardown::test_ptyprocess",
            "value": 4.28440997544162,
            "unit": "iter/sec",
            "range": "stddev: 0.0011449305518963092",
            "extra": "mean: 233.40436739995312 msec\nrounds: 5"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestEchoRoundTrip::test_ptyx",
            "value": 84.64515301354147,
            "unit": "iter/sec",
            "range": "stddev: 0.00023598172415087817",
            "extra": "mean: 11.814025545444057 msec\nrounds: 77"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestEchoRoundTrip::test_ptyprocess",
            "value": 4.320989839355334,
            "unit": "iter/sec",
            "range": "stddev: 0.002884179083132812",
            "extra": "mean: 231.42845439997473 msec\nrounds: 5"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestBulkOutput::test_ptyx",
            "value": 82.2820403513096,
            "unit": "iter/sec",
            "range": "stddev: 0.0005251915085022388",
            "extra": "mean: 12.153320405405868 msec\nrounds: 74"
          },
          {
            "name": "ptyx/test_ptyx_benchmark.py::TestBulkOutput::test_ptyprocess",
            "value": 4.262901966301999,
            "unit": "iter/sec",
            "range": "stddev: 0.0013624724234488448",
            "extra": "mean: 234.58198379998976 msec\nrounds: 5"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestRsaVerify::test_pyjwt",
            "value": 11565.257457744903,
            "unit": "iter/sec",
            "range": "stddev: 0.000008829359293297223",
            "extra": "mean: 86.46586586192514 usec\nrounds: 2162"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestRsaVerify::test_zerodep",
            "value": 11961.488687304505,
            "unit": "iter/sec",
            "range": "stddev: 0.00000659672332006968",
            "extra": "mean: 83.60163405591514 usec\nrounds: 1574"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestRsaPssVerify::test_pyjwt",
            "value": 10354.671181560576,
            "unit": "iter/sec",
            "range": "stddev: 0.000010726719292203325",
            "extra": "mean: 96.5747711796762 usec\nrounds: 5004"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestRsaPssVerify::test_zerodep",
            "value": 9125.37191664571,
            "unit": "iter/sec",
            "range": "stddev: 0.000007129735527116831",
            "extra": "mean: 109.5845746490493 usec\nrounds: 4615"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestEcdsaVerify::test_pyjwt",
            "value": 7690.335159348515,
            "unit": "iter/sec",
            "range": "stddev: 0.000007956723811529315",
            "extra": "mean: 130.03334435747985 usec\nrounds: 3084"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestEcdsaVerify::test_zerodep",
            "value": 7082.696426105468,
            "unit": "iter/sec",
            "range": "stddev: 0.00000938980671423147",
            "extra": "mean: 141.1891657976743 usec\nrounds: 2871"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestHmacVerify::test_pyjwt",
            "value": 15861.712643570287,
            "unit": "iter/sec",
            "range": "stddev: 0.0000066034012255943485",
            "extra": "mean: 63.04489448718898 usec\nrounds: 4189"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestHmacVerify::test_zerodep",
            "value": 36804.890418253366,
            "unit": "iter/sec",
            "range": "stddev: 0.0000036085804223242277",
            "extra": "mean: 27.170302333084805 usec\nrounds: 1538"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestHmacSign::test_pyjwt",
            "value": 30958.729190221547,
            "unit": "iter/sec",
            "range": "stddev: 0.0000053432001902404735",
            "extra": "mean: 32.30106745841022 usec\nrounds: 7575"
          },
          {
            "name": "jwt/test_jwt_benchmark.py::TestHmacSign::test_zerodep",
            "value": 61619.1648547512,
            "unit": "iter/sec",
            "range": "stddev: 0.000003673029909001972",
            "extra": "mean: 16.22871719143227 usec\nrounds: 16658"
          }
        ]
      }
    ]
  }
};
