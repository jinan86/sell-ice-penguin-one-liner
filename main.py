#!/usr/bin/env python3
"""One-line pitch: sell ice to a penguin.

Running this script produces /output/entry.txt holding exactly one
sentence: a sales pitch for hand-carved ice shaped like a recliner.
The output is fully deterministic and the script needs no network
access, no credentials, and no input files.
"""

from pathlib import Path

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

PITCH = (
    "Buy my ice \u2014 it's hand-carved into a recliner, so you can finally "
    "sit down, put your flippers up, and watch the whole colony waddle "
    "past like your loyal subjects."
)


def write_entry(path: Path = OUTPUT_FILE) -> None:
    """Write the pitch as a single line (plus trailing newline)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(PITCH + "\n", encoding="utf-8")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
