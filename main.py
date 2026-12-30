#!/usr/bin/env python3
"""Write the bus's one-sentence excuse to /output/entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "I saw you waving in my wing mirror, honest, but I was four minutes "
    "late, my doors had sighed shut, and stopping meant admitting the "
    "laminated timetable above my driver is decoration."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 280:
        raise ValueError(f"excuse must be 1-280 chars, got {len(EXCUSE)}")
    if EXCUSE.count(".") != 1 or not EXCUSE.endswith("."):
        raise ValueError("excuse must be exactly one sentence ending in '.'")
    os.umask(0o022)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(EXCUSE + "\n", encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
