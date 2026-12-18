#!/usr/bin/env python3
"""Houseplant's One-Line Complaint — a comedy sprint entry for make.fun.

The grudge: a neglected houseplant finally files its complaint after
a whole week without a single drop of water.
"""

import os

COMPLAINT = (
    "You forgot to water me for a week and now I'm the only one in "
    "this house holding a grudge and a single surviving leaf."
)

LOWER_BOUND = 1
UPPER_BOUND = 160
OUTPUT_PATH = "/output/entry.txt"


def complaint_is_valid(text):
    """Check the complaint fits the sprint's length gate."""
    return LOWER_BOUND <= len(text) <= UPPER_BOUND


def main():
    if not complaint_is_valid(COMPLAINT):
        raise ValueError(
            f"complaint is {len(COMPLAINT)} chars, must be "
            f"{LOWER_BOUND}-{UPPER_BOUND}"
        )

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(COMPLAINT)

    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        saved = handle.read()
    if saved != COMPLAINT:
        raise ValueError("what landed on disk does not match the complaint")

    print(f"Filed {len(COMPLAINT)} characters to {OUTPUT_PATH}")
    print(COMPLAINT)


if __name__ == "__main__":
    main()
