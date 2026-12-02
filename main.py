#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text message a thirsty houseplant sends its owner
after a week without water, to /output/entry.txt.

The line is a fixed, hand-written string: no randomness, no clock, no
network, no input files. Two runs therefore produce byte-identical
output. It respects the competition gate: one line, at most 20 words,
1 to 140 characters, plain UTF-8 text. A single trailing newline is
written after the line, as a normal text file ends; it stays inside
the 140-character gate.
"""

import os
import sys

# The complaint, in the plant's own voice: a deadpan formal accusation.
# Leaves, soil and light carry the neglect; the strongest word lands last.
LINE = (
    "My leaves filed a formal complaint. "
    "The soil is dust, the light is a rumor, "
    "and you are the defendant."
)

MAX_WORDS = 20
MAX_CHARS = 140


def main() -> int:
    words = LINE.split()
    if len(words) > MAX_WORDS:
        print(f"line has {len(words)} words, over the {MAX_WORDS} limit",
              file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"line has {len(LINE)} characters, outside 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
