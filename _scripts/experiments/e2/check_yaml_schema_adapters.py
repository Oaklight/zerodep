"""Exercise all YAML and schema cells without timing or a Phase C host claim."""

import importlib
import json
import shutil
import subprocess
import sys
import tempfile
from importlib import metadata
from pathlib import Path

HERE = Path(__file__).resolve().parent
REV = "4e731c6b0481b6a36e74ea8baeb0343d38a2b836"


def main(repo):
    """Stage release source and installed reference files for an untimed check."""
    if not sys.flags.isolated:
        raise ValueError("Run with python -IB")
    sys.path.insert(0, str(HERE))
    from e2_common import Ineligible

    cases = json.loads((HERE / "cases.json").read_text())["cases"]
    with tempfile.TemporaryDirectory() as tmp:
        ctx = Path(tmp)
        total = 0
        rejected = set()
        for module, distname, version, variants in [
            ("yaml", "PyYAML", "6.0.3", ("vendor", "safe", "c-safe")),
            (
                "jsonschema",
                "jsonschema",
                "4.23.0",
                ("vendor", "top-level", "reused", "setup"),
            ),
        ]:
            dist = metadata.distribution(distname)
            if dist.version != version:
                raise ValueError("Wrong local reference version")
            root = ctx / "work" / "deploy" / module
            ref = root / distname.lower()
            site = Path(dist.locate_file("")).resolve()
            for f in dist.files or []:
                source = Path(f.locate()).resolve()
                if (
                    not source.is_relative_to(site)
                    or not source.is_file()
                    or source.suffix in (".pyc", ".pyo")
                ):
                    continue
                dest = ref / source.relative_to(site)
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, dest)
            suite = ctx / "work" / "suite" / module
            files = [
                (f"{module}.py", root / "vendor" / "vend" / f"{module}.py"),
                (f"test_{module}_benchmark.py", suite / f"test_{module}_benchmark.py"),
            ]
            if module == "yaml":
                for name in ["github-actions", "docker-compose", "k8s-deployment"]:
                    files.append(
                        (f"fixtures/{name}.yml", suite / "fixtures" / f"{name}.yml")
                    )
            for rel, dest in files:
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(
                    subprocess.check_output(
                        ["git", "-C", repo, "show", f"{REV}:{module}/{rel}"]
                    )
                )
            prepare = importlib.import_module(f"adapter_{module}").prepare
            for case in cases:
                if case["module"] != module:
                    continue
                op = case["operation"]
                signatures = set()
                for variant in variants:
                    cell = prepare(ctx, op, variant)
                    try:
                        evidence = cell.check()
                        signatures.add(
                            (evidence["fixture_hash"], evidence["result_hash"])
                        )
                    except Ineligible as exc:
                        rejected.add((op, variant))
                        print("ineligible", op, variant, str(exc).splitlines()[0])
                    finally:
                        cell.close()
                    total += 1
                if len(signatures) != 1:
                    raise ValueError(f"Cross-variant fixture/result mismatch: {op}")
        expected = {
            (f"TestFixture{x}", "vendor")
            for x in ["DumpGithubActions", "LoadDockerCompose", "LoadK8sDeployment"]
        }
        if total != 92 or rejected != expected:
            raise ValueError(f"Unexpected count/exclusions: {total}, {rejected}")
        print(
            f"{total} untimed checks; {len(rejected)} expected discrepancies, "
            "all other variants agree."
        )


if __name__ == "__main__":
    main(Path(sys.argv[1]))
