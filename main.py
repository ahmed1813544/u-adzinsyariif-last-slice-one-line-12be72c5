#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

Writes a single one-liner, spoken by the last slice of pizza left
in the box that nobody took, to /output/entry.txt.
Python 3.13 stdlib only, no network, fully deterministic.
"""

import os
import sys


LINE = "At 3 a.m. the fridge light came on, someone stared at me, sighed, and grabbed the salad \u2014 I'm the last slice, and I just lost to lettuce."


def main() -> int:
    # Gate: the entry must be 1-140 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
