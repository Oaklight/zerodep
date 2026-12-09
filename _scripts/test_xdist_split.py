"""Tests for the pytest-xdist target splitter in ``xdist_split.py``."""

import importlib.util
from pathlib import Path

_SCRIPT = Path(__file__).resolve().with_name("xdist_split.py")
_SPEC = importlib.util.spec_from_file_location("xdist_split", _SCRIPT)
assert _SPEC is not None and _SPEC.loader is not None
xdist_split = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(xdist_split)


def _write(path, text):
    """Write *text* to *path* and return *path*."""
    path.write_text(text, encoding="utf-8")
    return path


def _split_files(tmp_path, targets_text, serial_text=None, serial_name=None):
    """Write the input files and return the split result."""
    targets = _write(tmp_path / "targets.txt", targets_text)
    if serial_text is None:
        serial = tmp_path / "missing.txt"
    else:
        serial = _write(tmp_path / (serial_name or "serial.txt"), serial_text)
    return xdist_split.split(
        xdist_split.read_targets(str(targets)),
        xdist_split.read_serial(str(serial)),
    )


def test_empty_targets_writes_nothing(tmp_path):
    targets = _write(tmp_path / "targets.txt", "")
    serial = _write(tmp_path / "serial.txt", "a/test_a.py\n")
    parallel_out = tmp_path / "parallel.txt"
    serial_out = tmp_path / "serial.out.txt"

    code = xdist_split.main(
        [
            "--targets",
            str(targets),
            "--serial-list",
            str(serial),
            "--parallel-out",
            str(parallel_out),
            "--serial-out",
            str(serial_out),
        ]
    )

    assert code == 0
    assert not parallel_out.exists()
    assert not serial_out.exists()


def test_serial_targets_are_subtracted(tmp_path):
    parallel, serial = _split_files(
        tmp_path,
        "a/test_a.py\nb/test_b.py\n",
        "b/test_b.py\n",
    )

    assert parallel == ["a/test_a.py"]
    assert serial == ["b/test_b.py"]


def test_unknown_serial_entries_are_ignored(tmp_path):
    parallel, serial = _split_files(
        tmp_path,
        "a/test_a.py\n",
        "gone/test_gone.py\n",
    )

    assert parallel == ["a/test_a.py"]
    assert serial == []


def test_unreadable_serial_list_fails_open(tmp_path):
    parallel, serial = _split_files(tmp_path, "a/test_a.py\n")

    assert parallel == ["a/test_a.py"]
    assert serial == []


def test_comments_and_blank_lines_are_ignored(tmp_path):
    parallel, serial = _split_files(
        tmp_path,
        "# a comment\n\na/test_a.py\n   \nb/test_b.py\n",
        "# quarantine\n\nb/test_b.py  # trailing comment\n",
    )

    assert parallel == ["a/test_a.py"]
    assert serial == ["b/test_b.py"]


def test_duplicate_targets_are_dropped(tmp_path):
    parallel, serial = _split_files(
        tmp_path,
        "a/test_a.py\na/test_a.py\n",
        "",
    )

    assert parallel == ["a/test_a.py"]
    assert serial == []


def test_directory_entry_quarantines_targets_below_it(tmp_path):
    parallel, serial = _split_files(
        tmp_path,
        "httpclient/test_timing.py\nhttpclient/test_pooling.py\nxml/test_xml.py\n",
        "httpclient/\n",
    )

    assert parallel == ["xml/test_xml.py"]
    assert serial == [
        "httpclient/test_timing.py",
        "httpclient/test_pooling.py",
    ]


def test_main_writes_both_outputs(tmp_path):
    targets = _write(
        tmp_path / "targets.txt", "a/test_a.py\nb/test_b.py\nc/test_c.py\n"
    )
    serial = _write(tmp_path / "serial.txt", "b/test_b.py\n")
    parallel_out = tmp_path / "parallel.txt"
    serial_out = tmp_path / "serial.out.txt"

    code = xdist_split.main(
        [
            "--targets",
            str(targets),
            "--serial-list",
            str(serial),
            "--parallel-out",
            str(parallel_out),
            "--serial-out",
            str(serial_out),
        ]
    )

    assert code == 0
    assert parallel_out.read_text(encoding="utf-8") == ("a/test_a.py\nc/test_c.py\n")
    assert serial_out.read_text(encoding="utf-8") == "b/test_b.py\n"
