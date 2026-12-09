#!/usr/bin/env python3
"""Split pytest targets into parallel and serial groups for pytest-xdist.

The changed-module selector writes one test path per line to a targets file.
Most files are safe to run across xdist workers.  A few are not: they measure
wall-clock timing, own a fixed port, share a socket or a thread, or mutate
process-wide state.  ``xdist_serial.txt`` lists those files.  This script
subtracts that list from the targets and writes two files, one path per line:

- ``parallel.txt``: targets safe for a ``pytest -n auto`` pass
- ``serial.txt``: quarantined targets, run by a non-parallel ``pytest -n 0``
  pass

The split fails open.  If the serial list cannot be read, every target stays
in the parallel group, so a broken quarantine file can never drop a test.
Serial entries that match no target are ignored.  An empty targets file writes
nothing and exits 0, so the caller never runs pytest over an empty list.
"""

from __future__ import annotations

import argparse
import os
import sys
from typing import Optional, Sequence

DEFAULT_SERIAL_LIST = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "xdist_serial.txt"
)


def normalise(path: str) -> str:
    """Normalise one path line to the selector's forward-slash form."""
    path = path.strip().replace("\\", "/")
    while path.startswith("./"):
        path = path[2:]
    return path


def _entries(lines: Sequence[str]) -> list[str]:
    """Return the path entries in *lines*, dropping comments and blanks."""
    found: list[str] = []
    seen: set[str] = set()
    for line in lines:
        entry = normalise(line.split("#", 1)[0])
        if not entry or entry in seen:
            continue
        seen.add(entry)
        found.append(entry)
    return found


def read_targets(path: str) -> list[str]:
    """Return the target paths in *path*, in order, without duplicates."""
    with open(path, encoding="utf-8") as handle:
        return _entries(handle.readlines())


def read_serial(path: str) -> Optional[set[str]]:
    """Return the serial entries, or None when the list cannot be read."""
    try:
        with open(path, encoding="utf-8") as handle:
            entries = _entries(handle.readlines())
    except OSError as exc:
        print(
            "xdist_split: cannot read serial list %s (%s); "
            "running every target in parallel" % (path, exc),
            file=sys.stderr,
        )
        return None
    return set(entries)


def is_serial(target: str, serial: set[str]) -> bool:
    """Return True when *target* is quarantined by *serial*."""
    if target in serial:
        return True
    # A directory entry ("httpclient/") quarantines every target below it.
    return any(entry.endswith("/") and target.startswith(entry) for entry in serial)


def split(
    targets: Sequence[str], serial: Optional[set[str]]
) -> tuple[list[str], list[str]]:
    """Return ``(parallel, serial)`` target lists.

    ``serial=None`` means the list was unreadable, so nothing is quarantined.
    """
    if serial is None:
        return list(targets), []
    parallel: list[str] = []
    quarantined: list[str] = []
    for target in targets:
        if is_serial(target, serial):
            quarantined.append(target)
        else:
            parallel.append(target)
    return parallel, quarantined


def write_lines(path: str, lines: Sequence[str]) -> None:
    """Write *lines* to *path*, one per line."""
    with open(path, "w", encoding="utf-8") as handle:
        for line in lines:
            handle.write(line + "\n")


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Split the targets file and write the parallel and serial outputs."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--targets", required=True)
    parser.add_argument("--serial-list", default=DEFAULT_SERIAL_LIST)
    parser.add_argument("--parallel-out", required=True)
    parser.add_argument("--serial-out", required=True)
    args = parser.parse_args(argv)

    try:
        targets = read_targets(args.targets)
    except OSError as exc:
        print(
            "xdist_split: cannot read targets %s (%s)" % (args.targets, exc),
            file=sys.stderr,
        )
        return 1

    if not targets:
        # Nothing to split.  Write no files so the caller does not run pytest
        # over an empty argument list (which would collect the whole tree).
        return 0

    serial = read_serial(args.serial_list)
    parallel, quarantined = split(targets, serial)
    write_lines(args.parallel_out, parallel)
    write_lines(args.serial_out, quarantined)
    count = "unreadable" if serial is None else str(len(serial))
    print(
        "xdist_split: %d parallel, %d serial (%s quarantined entries)"
        % (len(parallel), len(quarantined), count),
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
