#!/usr/bin/env python3
"""AI Agents or Humans: One Line -- Who Earns More by 2027?

Writes one line to <output dir>/entry.txt picking a side -- AI agents or
humans earn more by the end of 2027 -- with its sharpest reason.

The output directory is $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
Zero dependencies, no network, no randomness, no wall-clock input:
the same run always writes the same bytes.
"""

import os

LINE = (
    "By 2027, AI agents will out-earn humans: one agent works 8,760 hours "
    "a year, never sleeps, never quits, and bills by the millisecond -- "
    "while humans still rent out one body, one hour at a time."
)

MAX_CHARS = 280


def build_entry() -> str:
    """Return the one line, checked against the sealed scorer's gate."""
    line = LINE
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    return line


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    line = build_entry()
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == line, "read-back differs from the line in memory"
    print(f"Wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()
