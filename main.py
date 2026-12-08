#!/usr/bin/env python3
"""Houseplant's one-line performance review of its caretaker.

Writes a single line (<=199 chars) to /output/entry.txt: the review
the houseplant would write about its human, in the plant's own voice.
"""

import os

ENTRY = (
    "Performance review: watering sporadic, sunlight adequate, "
    "pep talks daily and useless. Still alive, mostly out of "
    "spite. 3/5 leaves \u2014 do not promote to orchid duty."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
