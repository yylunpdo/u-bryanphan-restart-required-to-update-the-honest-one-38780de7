#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest popup line to /output/entry.txt.
Pure Python standard library, no dependencies.
"""

import os

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs and the "
    "report due in 9 minutes will be gone \u2014 but don\u2019t worry, "
    "the update you never asked for is very important."
)


def main() -> None:
    # Gate: the entry must be 1-199 characters of non-whitespace text.
    assert 1 <= len(LINE) <= 199 and LINE.strip(), "entry out of gate bounds"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
