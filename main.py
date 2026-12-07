"""Write the one-line entry to /output/entry.txt (same bytes on every run, no network)."""

import os
import sys

LINE = "How long exactly has chargeCard() been inside that retry loop in prod?"


def main(path: str = "/output/entry.txt") -> None:
    assert LINE.strip() and "\n" not in LINE and len(LINE) <= 280
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main(*sys.argv[1:2])
