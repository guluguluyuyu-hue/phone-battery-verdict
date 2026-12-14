#!/usr/bin/env python3
"""Phone Battery Verdict — a make.fun one-liner entry.

Writes a single line (<=25 words, 1-200 chars) to /output/entry.txt:
a phone battery on its last 3% delivering a brutally honest verdict
on its owner's life choices.
"""

import os

ENTRY = (
    "3% left. You rewatched your own story nine times to check "
    "viewers, but never once checked for a charger."
)


def main() -> None:
    # Self-checks: one line, 1-200 characters, 25 words or fewer.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    words = ENTRY.split()
    assert len(words) <= 25, f"entry is {len(words)} words, must be <= 25"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    print(f"wrote /output/entry.txt ({len(words)} words, {len(ENTRY)} chars)")
    print(ENTRY)


if __name__ == "__main__":
    main()
