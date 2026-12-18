"""Untimed HTTP adapter check against a staged Phase C work/deploy tree."""

import argparse
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ctx", type=Path)
    parser.add_argument("--cell", nargs=2, metavar=("OP", "SIDE"))
    args = parser.parse_args()
    if not sys.flags.isolated:
        parser.error("use python -IB")
    sys.path.insert(0, str(HERE))
    from adapter_httpclient import CELLS, prepare

    if args.cell:
        op, side = args.cell
        cell = prepare(args.ctx, op, side)
        try:
            before = cell.check()
            cell.call()
            after = cell.check()
            expected = 1 if CELLS[op][1] else after["requests"]
            assert after["requests"] == before["requests"] + 3
            assert after["accepted"] == expected
            assert (op == "TestAsyncClientGet") == hasattr(cell, "sample")
            print(json.dumps(after))
        finally:
            cell.close()
        return

    hashes = set()
    for op in CELLS:
        for side in ("vendor", "httpx"):
            output = subprocess.check_output(
                [sys.executable, "-IB", __file__, str(args.ctx), "--cell", op, side]
            )
            row = json.loads(output)
            hashes.add((row["fixture_hash"], row["result_hash"]))
            print(
                f"{op}/{side}: requests={row['requests']} accepted={row['accepted']}"
            )
    if len(hashes) != 1:
        raise ValueError("fixture or output differs across cells")


if __name__ == "__main__":
    main()
