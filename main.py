#!/usr/bin/env python3
"""Standup Alibi Sprint — one-line excuse for missing the morning standup.

Writes a single original excuse to /output/entry.txt.
Python 3, standard library only, deterministic.
"""

import os

ENTRY = (
    "Sorry I missed standup \u2014 I went down for coffee at 8:59 and got stuck "
    "in the lift with a delivery driver who pitched me his startup for forty minutes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
