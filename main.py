#!/usr/bin/env python3
"""My Shift Ends at 6:42.

Writes the dog's one-line Yelp review to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR, falling back to OUT_DIR,
and finally to /output when neither variable is set.
"""

import os
from pathlib import Path

ENTRY = (
    "2 stars: Marcus rings his own doorbell at 6:41pm so I'll bark "
    "like guests arrived, then apologizes to the empty porch "
    "— my shift ends at 6:42."
)

MAX_CHARS = 199


def validate_length(entry):
    """Raise unless the review fits the 199-character cap."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}"
        )
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def validate_shape(entry):
    """Raise unless the rating opens it and the last beat closes it."""
    if not entry.startswith("2 stars: "):
        raise ValueError("entry must open with its 2-star rating")
    if "Marcus rings his own doorbell at 6:41pm" not in entry:
        raise ValueError("entry must name Marcus and the 6:41pm doorbell")
    if not entry.endswith("my shift ends at 6:42."):
        raise ValueError("entry must end on the 6:42 shift beat")


def output_dir():
    """Return the directory the harness expects entry.txt in."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def main():
    validate_length(ENTRY)
    validate_shape(ENTRY)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
