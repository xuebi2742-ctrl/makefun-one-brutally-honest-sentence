#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

Running this script writes the entry sentence to entry.txt.
"""

from pathlib import Path

ENTRY = """Nobody is thinking about you as much as you fear — they're all too busy worrying that everyone is thinking about them."""


def main() -> None:
    path = Path(__file__).resolve().parent / "entry.txt"
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
