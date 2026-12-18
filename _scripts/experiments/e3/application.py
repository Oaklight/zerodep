"""Measure the pinned CrossPoint manifest command, not the entire release workflow."""

import argparse
import hashlib
import json
import os
import re
import struct
import subprocess
import sys
import sysconfig
import tempfile
import zlib
from importlib import metadata
from pathlib import Path

CONSUMER = "282514f755421d4b07676a922eaf1a934f39012d"
LIBRARY = "59053f151dc4da376a61d089ff600407fa094350"
CLI = "scripts/generate-font-manifest.py"
CONFIG = "lib/EpdFont/scripts/sd-fonts.yaml"
HELPER = "lib/EpdFont/scripts/cpfont_version.py"
BASE = "https://fixture.invalid/fonts/"
FONT = "Literata_16.cpfont"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def dump(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def blob(repo, rev, path):
    return subprocess.check_output(
        ["git", "-C", repo, "cat-file", "blob", f"{rev}:{path}"]
    )


def inventory(app):
    roots = {"app": app, "site": Path(sysconfig.get_path("purelib"))}
    if (
        roots["site"] != Path(sysconfig.get_path("platlib"))
        or sys.prefix == sys.base_prefix
    ):
        raise ValueError("expected one private site-packages root in a fresh venv")
    seen, files, native = set(), {}, {}
    for label, root in roots.items():
        for file in sorted(root.rglob("*")):
            if file.is_symlink():
                raise ValueError(f"unexpected symlink in payload: {file}")
            if (
                not file.is_file()
                or "__pycache__" in file.parts
                or file.suffix == ".pyc"
            ):
                continue
            stat = file.stat()
            inode = stat.st_dev, stat.st_ino
            files[f"{label}/{file.relative_to(root)}"] = {
                "counted_bytes": 0 if inode in seen else stat.st_size,
                "sha256": sha(file.read_bytes()),
            }
            if ".so" in file.suffixes:
                dynamic = subprocess.check_output(["readelf", "-d", file], text=True)
                native[f"{label}/{file.relative_to(root)}"] = re.findall(
                    r"\(NEEDED\).*?\[(.*?)\]", dynamic
                )
            seen.add(inode)
    dists = {
        re.sub("[-_.]+", "-", d.metadata["Name"]).lower(): d.version
        for d in metadata.distributions(path=[str(roots["site"])])
    }
    helper = (app / HELPER).parent
    sys.path.insert(0, str(helper))  # Same directory the consumer prepends.
    if (helper / "vendored_yaml.py").exists():
        import vendored_yaml as parser

        expected = helper / "vendored_yaml.py"
        if metadata.packages_distributions().get("yaml"):
            raise ValueError("unexpected installed yaml provider")
        origin = "app/" + str(expected.relative_to(app))
    else:
        import yaml as parser

        expected = roots["site"] / "yaml/__init__.py"
        origin = "site/yaml/__init__.py"
    if Path(parser.__file__).resolve() != expected.resolve():
        raise ValueError("unexpected parser origin")
    return {
        "native_needed": native,
        "parser_origin": origin,
        "libyaml_available": getattr(parser, "__with_libyaml__", None),
        "files": files,
        "distributions": dists,
        "bytes": sum(f["counted_bytes"] for f in files.values()),
        "interpreter_sha256": sha(Path(sys.executable).read_bytes()),
        "python": sys.version,
    }


def run(args):
    wheel = args.wheel.resolve()
    if sha(wheel.read_bytes()) != args.wheel_sha256 or not re.fullmatch(
        "pyyaml-6\\.0\\.3-.+\\.whl", wheel.name, re.I
    ):
        raise ValueError(
            "expected an approved PyYAML 6.0.3 wheel matching the supplied SHA-256"
        )
    cpython = str(args.python.resolve())
    if (
        subprocess.check_output(
            [
                cpython,
                "-I",
                "-B",
                "-c",
                "import platform as p; print(p.python_implementation(), "
                "p.python_version_tuple()[:2])",
            ]
        ).strip()
        != b"CPython ('3', '14')"
    ):
        raise ValueError("expected CPython 3.14")
    out = args.out.resolve()
    out.mkdir()  # Never replace a prior measurement or failure.
    env = {
        "PATH": os.defpath,
        "LANG": "C",
        "LC_ALL": "C",
        "TZ": "UTC",
        "PIP_CONFIG_FILE": os.devnull,
    }

    def command(cmd, log, cwd):
        result = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True)
        dump(
            log,
            {
                "exit": result.returncode,
                "stdout": result.stdout.decode(),
                "stderr": result.stderr.decode(),
            },
        )
        return result

    payload = (
        struct.pack("<8sHHB19x", b"CPFONT\0\0", 4, 0, 1)
        + struct.pack("<B31x", 0)
        + bytes(range(256)) * 256
    )
    expected = {
        "version": 1,
        "baseUrl": BASE,
        "families": [
            {
                "name": "Literata",
                "description": "Screen-optimized serif (Latin, Greek, Cyrillic)",
                "styles": ["regular"],
                "files": [
                    {"name": FONT, "size": len(payload), "crc32": zlib.crc32(payload)}
                ],
            }
        ],
    }
    results = []
    dump(
        out / "inputs.json",
        {
            "consumer": CONSUMER,
            "library": LIBRARY,
            "wheel": wheel.name,
            "wheel_sha256": args.wheel_sha256,
            "font_sha256": sha(payload),
            "interpreter_sha256": sha(Path(cpython).read_bytes()),
        },
    )
    for trial in range(1, 4):
        observed = []
        for arm in ("before", "after"):
            record = out / f"{trial}-{arm}"
            record.mkdir()
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                app = root / "app"
                venv = root / "venv"
                command(
                    [cpython, "-IBm", "venv", "--without-pip", venv],
                    record / "venv.json",
                    root,
                ).check_returncode()
                python = venv / "bin/python"
                for path in (CLI, CONFIG, HELPER):
                    dest = app / path
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(blob(args.consumer, CONSUMER, path))
                if arm == "before":
                    command(
                        [
                            sys.executable,
                            "-IBm",
                            "pip",
                            "--isolated",
                            "--disable-pip-version-check",
                            "--python",
                            python,
                            "install",
                            "--no-index",
                            "--no-compile",
                            wheel,
                        ],
                        record / "install.json",
                        root,
                    ).check_returncode()
                else:
                    src = (app / CLI).read_bytes()
                    if src.count(b"        import yaml\n") != 1:
                        raise ValueError("unexpected YAML import")
                    (app / CLI).write_bytes(
                        src.replace(
                            b"        import yaml\n",
                            b"        import vendored_yaml as yaml\n",
                        )
                    )
                    (app / HELPER).with_name("vendored_yaml.py").write_bytes(
                        blob(args.library, LIBRARY, "yaml/yaml.py")
                    )
                inv = json.loads(
                    subprocess.check_output(
                        [python, "-IB", Path(__file__).resolve(), "--inventory", app],
                        env=env,
                    )
                )
                dump(record / "environment.json", inv)
                if inv["distributions"] != (
                    {"pyyaml": "6.0.3"} if arm == "before" else {}
                ):
                    raise ValueError("unexpected resolved distribution inventory")
                (app / "fonts").mkdir()
                (app / "fonts" / FONT).write_bytes(payload)
                args_cli = [
                    python,
                    "-IB",
                    CLI,
                    "--base-url",
                    BASE,
                    "--descriptions-from",
                    CONFIG,
                    "--output",
                    "manifest.json",
                    "--input",
                ]
                pos = command([*args_cli, "fonts"], record / "positive.json", app)
                pos.check_returncode()
                manifest = (app / "manifest.json").read_bytes()
                (record / "manifest.json").write_bytes(manifest)
                if pos.stderr or json.loads(manifest) != expected:
                    raise ValueError("positive fixture failed")
                (app / "manifest.json").unlink()
                neg = command([*args_cli, "missing"], record / "negative.json", app)
                if not neg.returncode or (app / "manifest.json").exists():
                    raise ValueError("negative fixture failed")
                observed.append(
                    (pos.stdout, manifest, neg.returncode, neg.stdout, neg.stderr, inv)
                )
        before, after = observed
        if before[:-1] != after[:-1]:
            raise ValueError("observable CLI behavior differs")
        a, b = before[-1], after[-1]
        results.append(
            {
                "trial": trial,
                "before_bytes": a["bytes"],
                "after_bytes": b["bytes"],
                "delta_bytes": b["bytes"] - a["bytes"],
                "removed": sorted(
                    a["distributions"].keys() - b["distributions"].keys()
                ),
                "added": sorted(b["distributions"].keys() - a["distributions"].keys()),
                "manifest_sha256": sha(before[1]),
            }
        )
    dump(
        out / "application_dependency_diff.json",
        {
            "status": "measured",
            "scope": "manifest command only",
            "trials": results,
            "full_job": "not measured; build-sd-fonts.py still imports PyYAML",
        },
    )


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--inventory":
        print(json.dumps(inventory(Path(sys.argv[2]))))
    else:
        parser = argparse.ArgumentParser(description=__doc__)
        for arg in ("consumer", "library", "python", "wheel", "out"):
            parser.add_argument(arg, type=Path)
        parser.add_argument("wheel_sha256")
        run(parser.parse_args())
