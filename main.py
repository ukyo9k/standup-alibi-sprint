#!/usr/bin/env python3
"""Standup alibi sprint entry.

Writes the one-line alibi to /output/entry.txt. Python 3 stdlib only.
"""

import os

ENTRY_PARTS = (
    "Sorry I missed standup — I went down for coffee at 8:59 and got ",
    "stuck in the lift with a delivery driver who pitched me his startup ",
    "for forty minutes.",
)

# The entry is exactly 150 characters; guard against accidental edits.
EXPECTED_LENGTH = 150
ENTRY = "".join(ENTRY_PARTS)
assert len(ENTRY) == EXPECTED_LENGTH, f"entry length {len(ENTRY)} != {EXPECTED_LENGTH}"

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
