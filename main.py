#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line, the Moon reviewing Earth, to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3 stdlib only. No network, no clock.
"""

import os

LINE = "Four billion years pulling your tides, and the first thing you made that stares back at me is a camera."


def main():
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.endswith("."), "line must end with a period"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
