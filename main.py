#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line."""
import os
from pathlib import Path

TEXT = (
    "refactor: renamed getData2 to getDataFinal_v3 at 3:12am. tests pass. "
    "i don't remember why. future me, this one's yours now."
)
MAX_CHARS = 160


def main():
    if not 1 <= len(TEXT) <= MAX_CHARS:
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
