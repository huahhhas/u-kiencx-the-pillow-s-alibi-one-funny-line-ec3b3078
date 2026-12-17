#!/usr/bin/env python3
"""The Pillow's Alibi: one funny line, spoken by a guilty pillow."""

import os
import sys

LINE = (
    "Yes, I made him late: he promised me a wash in 2019, "
    "so I kept his head down collecting six years of interest, paid in naps."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
