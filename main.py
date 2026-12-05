#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes a single warning to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt): the line I wish I could send
back to myself moments before opening that 100x long.

Deterministic, no network, no dependencies.
"""

import os

ENTRY = "Put the phone down \u2014 that 100x long you're about to open liquidates you before breakfast."
OUTPUT_FILENAME = "entry.txt"
FALLBACK_DIR = "/output"


def output_dir() -> str:
    """Resolve the output directory from the environment."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or FALLBACK_DIR


def main() -> None:
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit("entry must be 1-280 characters")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
