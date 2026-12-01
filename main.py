#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes a single sales-pitch line to /output/entry.txt.
Python standard library only; deterministic output.
"""

import os

LINE = (
    "Sir, this isn't the ice under your feet — it's single-origin, "
    "hand-carved Antarctic glacier ice, aged ten thousand years, "
    "and I only brought one cube, so your colony will have to fight over it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
