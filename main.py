#!/usr/bin/env python3
"""Write the dinner-table-argument entry line to /output/entry.txt.

The submission line is fixed text. This script validates its length
against the bounty gate, writes it verbatim (explicit UTF-8, no added
newline), and then reads the file back to verify the written content
matches the line exactly.
"""

import os

# The exact submission line — do not change a single character.
LINE = "Pineapple on pizza isn't a topping, it's a cry for help from a fruit that lost its way."

# Output destination — do not change.
OUTPUT_PATH = "/output/entry.txt"

# Length gate for the entry line (inclusive).
MIN_LENGTH = 1
MAX_LENGTH = 180


def validate_line(line: str) -> None:
    """Check the entry line against the 1–180 character gate.

    Raises:
        ValueError: If the line is empty or exceeds the gate.
    """
    length = len(line)
    if not MIN_LENGTH <= length <= MAX_LENGTH:
        raise ValueError(
            f"Entry line is {length} characters, outside the allowed "
            f"{MIN_LENGTH}–{MAX_LENGTH} range; refusing to write."
        )


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the line verbatim to ``path`` using explicit UTF-8."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


def verify_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Read ``path`` back and confirm it matches the line exactly.

    Raises:
        RuntimeError: If the file content differs from the line.
    """
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise RuntimeError(
            "Verify-after-write failed: /output/entry.txt content does not "
            "match the entry line exactly."
        )


def main() -> None:
    """Validate, write, and verify the dinner-table-argument entry."""
    validate_line(LINE)
    write_entry(LINE)
    verify_entry(LINE)
    print(f"Wrote {len(LINE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
