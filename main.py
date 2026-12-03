#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single office joke, one line, at most 200 characters,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys

JOKE = (
    "I asked my manager for a mental health day, and he booked a meeting "
    "to discuss my workload \u2014 turns out the meeting was the workload."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = JOKE.strip()
    # One line, one sentence, 1-200 chars per the gate.
    if not (1 <= len(text) <= 200):
        print(f"entry length {len(text)} out of range 1-200", file=sys.stderr)
        return 1
    if text.count("\n"):
        print("entry must be a single line", file=sys.stderr)
        return 1
    if sum(text.count(c) for c in ".!?") != 1:
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
