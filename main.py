#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes the single-line excuse to /output/entry.txt (UTF-8, one line,
no trailing newline), after validating it against the competition gate:
1-140 characters, not only white space, single line.
"""

import os
import sys

LINE = "Sorry, I have to skip \u2014 my cat walked across my keyboard and approved a $40,000 budget I now have to spend the afternoon un-approving."


def _validate(line: str) -> None:
    """Check the line against the competition gate: 1-140 chars, one line."""
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-blank line")
    if any(ord(ch) < 32 and ch != "\t" for ch in line):
        raise ValueError("entry must not contain control characters")


def main() -> None:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    _validate(LINE)
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read the file back and confirm it holds exactly the validated line:
    # a write that silently changed the text must fail loudly, not ship.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt does not match the validated line")
    _validate(written)


if __name__ == "__main__":
    main()
