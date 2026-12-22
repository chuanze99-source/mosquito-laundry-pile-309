#!/usr/bin/env python3
"""Write the one-line mosquito confession to entry.txt.

The grader runs this program and reads /output/entry.txt. For local
testing, set MAKEFUN_OUTPUT_DIR to a writable directory instead.
"""

import os
from pathlib import Path

LINE = (
    "3:09 a.m. over the bedroom laundry pile, I bit the ankle you left "
    "outside the blanket like a tip."
)


def main() -> None:
    # The gate accepts one line of 1 to 100 characters.
    assert 1 <= len(LINE) <= 100
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
