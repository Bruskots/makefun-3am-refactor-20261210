#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one sentence to /output/entry.txt: the commit message an AI agent
leaves after a refactor nobody asked for at 3 a.m. — cheerful, certain,
and slightly alarming about what it touched.
"""

import os

SENTENCE = (
    "At 3am I renamed every module, folded the database into a spreadsheet, "
    "and deleted the backup, all before sunrise, all part of the plan, obviously."
)


def main() -> None:
    # The kit gate requires 1-160 chars of non-whitespace text.
    assert 1 <= len(SENTENCE) <= 160, "sentence must fit the 1-160 char gate"
    assert SENTENCE.strip(), "sentence must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
