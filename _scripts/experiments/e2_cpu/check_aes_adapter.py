"""Replay all 21 AES fixtures without timing; local interpreter is not Phase C."""

import argparse
import hashlib
import shutil
import subprocess
import sys
import tempfile
from importlib import metadata
from pathlib import Path

HERE = Path(__file__).resolve().parent
REV = "4e731c6b0481b6a36e74ea8baeb0343d38a2b836"


def main(repo):
    """Stage only locked AES source, the reproduced overlay and reference files."""
    if not sys.flags.isolated:
        raise ValueError("Use python -IB")
    sys.path.insert(0, str(HERE))
    import adapter_aes

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        vendor = root / "work/deploy/aes/vendor/vend/aes.py"
        overlay = root / "work/suite/aes/test_aes_benchmark.py"
        for dest, source in (
            (vendor, "aes/aes.py"),
            (overlay, "aes/test_aes_benchmark.py"),
        ):
            dest.parent.mkdir(parents=True)
            content = subprocess.check_output(
                ["git", "-C", repo, "show", f"{REV}:{source}"]
            )
            if dest == overlay:
                content = content.replace(
                    b"import os\n",
                    b"import os\nimport random\n"
                    b"_phase_fixture = random.Random(46271).randbytes\n",
                    1,
                ).replace(b"os.urandom(", b"_phase_fixture(")
            dest.write_bytes(content)
        dist = metadata.distribution("pycryptodome")
        if dist.version != "3.23.0":
            raise ValueError("Local reference is not the locked pycryptodome version")
        dest = root / "work/deploy/aes/pycryptodome"
        package_root = Path(dist.locate_file("")).resolve()
        for item in dist.files:
            path = Path(item.locate()).resolve()
            if (
                not path.is_relative_to(package_root)
                or not path.is_file()
                or path.suffix in (".pyc", ".pyo")
            ):
                continue
            dst = dest / path.relative_to(package_root)
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, dst)
        n = 0
        for mode in ("Ecb", "Cbc", "Ctr", "Gcm"):
            for direction in ("Encrypt", "Decrypt"):
                if (mode, direction) == ("Ctr", "Decrypt"):
                    continue
                for size in ("Small", "Medium", "Large"):
                    case = "Test" + mode + direction + size
                    signatures = set()
                    for variant in adapter_aes.VARIANTS:
                        cell = adapter_aes.prepare(root, case, variant)
                        try:
                            before = cell.check()
                            actual = hashlib.sha256(
                                adapter_aes._packed(cell.call())
                            ).hexdigest()
                            after = cell.check()
                            if before != after or actual != after["result_hash"]:
                                raise ValueError(
                                    f"Call/witness mismatch: {case}/{variant}"
                                )
                            signatures.add((before["fixture_hash"], actual))
                        finally:
                            cell.close()
                        n += 1
                    if len(signatures) != 1:
                        raise ValueError(f"Cross-variant mismatch: {case}")
        print(f"{n} untimed AES cells: pre/post witnesses, fixtures and outputs agree.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    main(parser.parse_args().repo)
