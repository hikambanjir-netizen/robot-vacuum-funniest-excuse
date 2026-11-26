#!/usr/bin/env python3
"""Robot vacuum's funniest excuse, for make.fun.

Writes one line -- the excuse a robot vacuum gives for missing a spot --
to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).

Pure Python standard library, deterministic, no network, no input files.
"""

import os
import sys

# The excuse: the vacuum mapped the spot, then the cat claimed it --
# a machine deferring to the household's true authority. The joke lands
# in one read: sensor talk up front, surrender at the end.
# 91 characters, one line, plain ASCII.
EXCUSE = "I found the spot, I measured the spot, and then the cat sat on it. I respect the hierarchy."

MIN_CHARS = 1
MAX_CHARS = 120


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")

    text = EXCUSE
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"gate failed: {len(text)} chars, need {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if text != text.strip() or not text.strip():
        print("gate failed: blank or padded line", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate failed: more than one line", file=sys.stderr)
        return 1
    text.encode("utf-8")  # gate failed if this raises

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
