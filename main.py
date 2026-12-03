#!/usr/bin/env python3
"""The Roomba Got the Apology — one line from a thirsty houseplant."""
import os

LINE = (
    "You apologized to the Roomba for bumping my pot; "
    "seven days dry, and I got the bump."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert len(LINE.split()) <= 20
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
