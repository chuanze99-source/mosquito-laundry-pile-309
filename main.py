"""Write this entry's one line to /output/entry.txt (program/v1)."""

import os

LINE = (
    "3:09 a.m. over the bedroom laundry pile, I bit the ankle you left "
    "outside the blanket like a tip."
)


def main() -> None:
    assert 1 <= len(LINE) <= 100 and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
