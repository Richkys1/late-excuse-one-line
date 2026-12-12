#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — make.fun entry.

Writes exactly one line (max 120 characters) to /output/entry.txt.
Standard library only, no network, no arguments.
"""
from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 I left assuming the train would be delayed, "
    "and it chose today to develop a work ethic."
)

OUTPUT = Path("/output/entry.txt")


def check(line: str) -> str:
    """Enforce the competition gate before anything is written."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry must be 1-120 chars, got {len(line)}")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def main() -> None:
    check(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
