#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Elevator Gave - one-liner for make.fun.

First-person elevator grudge: wet shoes, a close-door button pressed like
a debt collector, and one quiet minute stolen between floors 4 and 5.
"""
import os
from pathlib import Path

LINE = "I stopped between 4 and 5 because the man in the wet shoes presses 'close door' like it owes him money, and I needed one quiet minute to not."
LIMIT = 160


def emit() -> str:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
