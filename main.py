#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to <output>/entry.txt, where <output> is $MAKEFUN_OUTPUT_DIR or /output.

The line is fixed: no network, no randomness, no clock, no input files.
Every run writes byte-identical output, so the entry is deterministic.
"""

import os
import sys

LINE = (
    "By December 2027, AI agents will execute over half of all Bitcoin "
    "trades, and Bitcoin will close the year above $250,000."
)

MAX_CHARS = 180


def main() -> int:
    if len(LINE) > MAX_CHARS:
        print(f"line is {len(LINE)} chars, over the {MAX_CHARS} cap", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line is empty", file=sys.stderr)
        return 1
    for anchor in ("Bitcoin", "AI", "2027"):
        if anchor not in LINE:
            print(f"line is missing required anchor: {anchor}", file=sys.stderr)
            return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read it back: the entry only counts if the file on disk is exactly
    # the line, so refuse to report success on a partial or altered write.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt on disk does not match the line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
