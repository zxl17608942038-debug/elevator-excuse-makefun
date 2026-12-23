#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Elevator Gave - one-liner for make.fun.

First-person elevator grudge: wet shoes, a close-door button pressed like
a debt collector, and one quiet minute stolen between floors 4 and 5.

Construction: the excuse is a confession, not a malfunction report. A
specific repeat offender (wet shoes, violent close-door pressing) gives
the elevator a motive, and the trailing "to not" leaves the threatened
act unsaid -- the reader fills in something worse than stopping.
"""
import os
from pathlib import Path

LINE = "I stopped between 4 and 5 because the man in the wet shoes presses 'close door' like it owes him money, and I needed one quiet minute to not."
LIMIT = 160


def validate(line: str) -> str:
    """Guard the contest format: one line, no padding, within limit."""
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing spaces")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, limit is {LIMIT}")
    return line


def emit() -> str:
    validate(LINE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
