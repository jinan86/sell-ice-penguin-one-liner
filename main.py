#!/usr/bin/env python3
"""Sell ice to a penguin, in one line.

Writes a single original sales pitch to /output/entry.txt.
Deterministic: the same line on every run. No network, no secrets.
"""

import os

LINE = (
    "Buy my ice \u2014 it's hand-carved into a recliner, so you can finally "
    "sit down, put your flippers up, and watch the whole colony waddle "
    "past like your loyal subjects."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
