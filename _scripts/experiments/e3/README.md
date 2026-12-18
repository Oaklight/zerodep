# E3: deployment closure

The 39 names come from `modules` in `_scripts/experiments/results/install_footprint.json` (SHA-256 `df05ea1af0f0f83f514c3f346a50a467ef4ed0bd7bab0e0dbb0080dbc80bd9de`). Its September byte observations remain in that file; the survey did not record a source commit. Every byte count in `sibling_closure.csv` is a new measurement at the Phase C release `4e731c6b0481b6a36e74ea8baeb0343d38a2b836`.

`closure.py` walks the release manifest's declared `deps` recursively and counts unique deployed source paths from `files`. The entry is `primary_file`; sibling bytes are all other files. Counts represent logical Git blob bytes, not filesystem allocation or a distribution install. With this revision every module lists one file. An invalid edge, cycle or missing blob produces a blocked row with no numerical result and a nonzero exit. Each row includes the deployed file paths and SHA-256 hashes. This does not establish that every runtime import was declared.

39/39 closures resolved. Eight include siblings; 31 consist of the entry file alone. `sse` adds 169,883 bytes of `httpclient`. `config` requires four files totaling 110,817 bytes. The September archive is not a second measurement at the Phase C revision.

From the repository root, with the `zerodep` environment active:

```sh
D=_scripts/experiments/e3
python -IB "$D/closure.py" . _scripts/experiments/results/install_footprint.json | cmp - "$D/sibling_closure.csv"
python -IB "$D/verify.py"
python -IB "$D/verify_trials.py"
(cd "$D" && sha256sum -c SHA256SUMS)
```

## Application measurement protocol

The unit is the manifest-generation command used by CrossPoint Reader, not its firmware, released device, or entire font build. The companion paper's `arxiv/experiments/application-ab/protocol.txt` and `dry_check.py` specify the application pins: consumer `282514f755421d4b07676a922eaf1a934f39012d`; vendored YAML `59053f151dc4da376a61d089ff600407fa094350`. The YAML Git blob at the application pin and the Phase C release has the same SHA-256 (`6565e7d29e157c2c380ee8799bbcf9614bc2ca584ccd57de1682fee52c28e279`). A stages the pinned CLI, version helper, genuine font-family configuration and PyYAML 6.0.3. B stages the same inputs with the one parser import changed and the vendored YAML file added. All staging is in temporary directories. No consumer checkout is modified.

In `smoke.json`, the archived dry-check runner replayed both arms on the same 65,600-byte synthetic `.cpfont`. Both exited successfully without diagnostics. Both produced identical stdout and manifest bytes. The independent expected manifest checks description, styles, size and CRC. This smoke check copied the installed PyYAML package and ran with `-S`; it supplies no deployment measurements and used a different interpreter than the planned measurement.

For the fresh-environment comparison, use a new output directory and an approved local CPython 3.14 Linux PyYAML 6.0.3 wheel. Supply its independently verified SHA-256. The controlling interpreter must have `pip` with `--python` support. The target interpreter and installer are distinct. No network is needed. Run offline:

```sh
python -IB "$D/application.py" /path/to/crosspoint-reader "$PWD" /path/to/python3.14 "$WHEEL" /path/to/new-output "$WHEEL_SHA256"
```

Set `WHEEL` to the absolute path of the approved wheel. Install GNU `readelf` on the measuring host. Each of three trials creates two clean venvs without pip or shared site packages, using the same interpreter. The controller installs the single approved local wheel in A with no index; resolution must succeed without acquiring another package. The runner requires exactly the expected distributions and parser origins. Before fixtures are written it records installed runtime payload by apparent file size, including distribution metadata, extensions, config, helper, script and vendored code. Hard links count once, symlinks fail the gate, bytecode is excluded, and shared interpreter, stdlib, fixtures, output, build tools and external shared libraries are outside the size estimand. Absolute environment paths can affect installer metadata sizes; use a common `TMPDIR` and retain per-trial totals. For each shared object, `readelf -d` records its declared `NEEDED` libraries; this is not a resolved system-library inventory.

The runner checks a positive case against the independent manifest and a missing-input negative control. It compares both arms' stdout, stderr, exit status and resulting manifest bytes. Each arm's environment manifest contains file hashes, sizes, interpreter hash, parser provenance and resolved distributions. On failure the process stops; written logs and manifests are retained. On success `application_dependency_diff.json` in the new output directory contains all three paired byte totals and added/removed distributions. The checked-in summary links the measured inputs. The original preparation-only status is retained in `initial-preparation.json`.

At the pinned consumer revision, `.github/workflows/release-fonts.yml:30` installs `freetype-py`, `fonttools` and `pyyaml`. Line 43 runs the font builder, which separately imports `yaml` at `lib/EpdFont/scripts/build-sd-fonts.py:40`. Substituting only the manifest command does not remove the release job's PyYAML requirement. Neither a loss of full-application dependencies nor a security benefit was measured.

Protocol amendment log: no change to cohort, revision, or planned deployment gates. The package-copy smoke check is separately labeled and is not an installation trial. Application timing and real release-font corpus performance are outside E3.

## Fresh installation results

Three paired trials ran under system CPython 3.14.10 on x86-64 Linux. `reference-wheel.json` records the official PyPI JSON release metadata entry for PyYAML 6.0.3 and its published SHA-256. The wheel from files.pythonhosted.org matched that digest before the six offline deployments. Every trial measured 2,870,339 bytes and one distribution (`pyyaml` 6.0.3) before substitution; each measured 64,035 bytes and no installed distributions afterward. The command-only delta was −2,806,304 bytes and −1 distribution in each trial. The shared interpreter is excluded from both totals.

All six positive calls exited 0 with identical stdout and manifest bytes (SHA-256 `332541862181dc2c503b8799d2a2823e76e8de8e02e7507149c19f937266696d`). All six missing-input calls exited 1, emitted the same error and produced no manifest. `trials/` contains the before/after manifests, per-command outcomes, and installer records. The full release job was not deployed or measured. Its separately observed PyYAML requirement remains.
