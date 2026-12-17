#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight.

Writes one short funny line -- a midnight text from a pillow to the
person sleeping on it -- to /output/entry.txt (override with the
OUTPUT_PATH environment variable).
"""

import os
from pathlib import Path

LINE = (
    "u up, because you cried on my cool side at 11, drooled by 12, "
    "and somehow i'm the one who needs therapy."
)


def validate(line: str) -> None:
    """Enforce the entry gate before anything is written.

    Explicit checks (not ``assert``) so validation still runs under
    ``python3 -O``.
    """
    if line != line.strip() or "  " in line:
        raise ValueError("line must have no stray or double spaces")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.endswith("."):
        raise ValueError("line must finish with a period")
    if len(line) > 140:
        raise ValueError(f"line is {len(line)} chars, over the 140 gate")


def main() -> None:
    validate(LINE)

    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
