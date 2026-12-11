"""Funniest one-line excuse for being late.

Premise: the calendar app, not traffic, is the villain — it invited
the sleeper to yesterday's meeting, and they politely accepted.
Dry, specific, and blames software instead of the usual traffic.
"""

import os

ENTRY = "Sorry — my calendar invited me to yesterday's meeting, and I RSVP'd yes before checking the date. The meeting was lovely."

MIN_CHARS = 1
MAX_CHARS = 200


def write_entry() -> str:
    """Validate the entry line and write it to /output/entry.txt."""
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(ENTRY)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be blank")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return ENTRY


if __name__ == "__main__":
    write_entry()
