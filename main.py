#!/usr/bin/env python3
"""One-Line Language Roast — make.fun entry.

Writes one line (160 characters or fewer) roasting a programming
language, to /output/entry.txt.
"""

import os

LINE = (
    "JavaScript looked at '5' + 3, said '53, obviously', and has been "
    "confidently wrong about types ever since — the only language that "
    "gaslights its developers."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 160, f"line is {len(line)} characters"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
