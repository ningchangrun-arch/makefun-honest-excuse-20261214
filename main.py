#!/usr/bin/env python3
"""Write one honest excuse for a missed deadline to /output/entry.txt."""

import os
import sys
from pathlib import Path

OPENING = "I missed the deadline because I spent Tuesday making the spreadsheet beautiful"
MIDDLE = "Wednesday defending that decision in a meeting about the spreadsheet"
ENDING = "Thursday discovering the numbers in it were from March"
MIN_CHARS = 1
MAX_CHARS = 280
DEFAULT_TARGET = Path("/output/entry.txt")


def compose_excuse() -> str:
    """Join the three beats into the single submitted sentence."""
    return f"{OPENING}, {MIDDLE}, and {ENDING}."


def check_bounds(text: str) -> int:
    """Return the character count, rejecting anything out of range."""
    count = len(text)
    if not text.strip():
        raise ValueError("excuse must not be blank")
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(f"excuse is {count} chars, outside {MIN_CHARS}-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be exactly one line")
    if text != text.strip():
        raise ValueError("excuse must not have leading or trailing space")
    text.encode("utf-8")  # fail early if it cannot be written as UTF-8
    return count


def emit(text: str, target: Path) -> None:
    """Create the output folder, write UTF-8 text, and set mode 0644."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


def main() -> int:
    line = compose_excuse()
    count = check_bounds(line)
    # ENTRY_OUTPUT only aids local smoke tests; unset means grader path.
    target = Path(os.environ.get("ENTRY_OUTPUT", str(DEFAULT_TARGET)))
    emit(line, target)
    print(line)
    print(f"characters: {count}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
