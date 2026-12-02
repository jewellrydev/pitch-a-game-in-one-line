#!/usr/bin/env python3
"""Entry for Pitch a Game in One Line on make.fun.

Writes one line (at most 140 characters) pitching an original game
idea to /output/entry.txt, where the sealed gate scorer reads it.
"""

from pathlib import Path

LINE = "LAST TRAIN HOME: a roguelike where each run is one commute, and the final boss is the ticket inspector who knows your face — and your fare."

MAX_CHARS = 140


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= MAX_CHARS
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
