#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a single-line product review of being an adult to
/output/entry.txt. Deterministic, standard library only.
"""

import os

LINE = (
    "Five stars for the free trial called childhood; adulthood charges "
    "monthly, never sleeps, and the customer service is just you, googling."
)


def main() -> None:
    # Self-check against the bounty gate: 1-160 UTF-8 chars, at most
    # 25 words, a single line, no links, no line breaks.
    assert 1 <= len(LINE) <= 160, f"char count {len(LINE)} out of range"
    assert len(LINE.split()) <= 25, f"word count {len(LINE.split())} over 25"
    assert "\n" not in LINE and "\r" not in LINE, "line break in entry"
    assert "http" not in LINE and "www." not in LINE, "link in entry"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
