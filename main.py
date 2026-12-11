#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny commit message to /output/entry.txt (and prints it).
"""

import os

LINE = (
    "Renamed every variable in the auth module at 3 a.m. "
    "\u2014 all 214 call sites now answer to one function I wrote half-asleep."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters.
assert 1 <= len(LINE) <= 160, f"entry must be 1-160 characters, got {len(LINE)}"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
