#!/usr/bin/env python3
"""Describe Your Cat in One Line.

Writes one line (<=200 characters) describing a very specific cat
to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "Biscuit, my one-eyed ginger tabby, wakes me at 4:07 a.m. by "
    "tapping my forehead with one paw, then shoves my basil plant "
    "off the windowsill and claims my chair like the rent was paid."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    # Write exactly the line, with no trailing newline, so the file
    # holds precisely the judged text and nothing else.
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
