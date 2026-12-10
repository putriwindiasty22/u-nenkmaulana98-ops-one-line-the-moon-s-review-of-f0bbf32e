#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (at most 140 characters) in the voice of the Moon,
reviewing Earth after four billion years of watching it, to
/output/entry.txt.
"""

from pathlib import Path

LINE = "I pull your oceans twice a day, and all I get is a flag in my face, a werewolf movie, and the blame for your bad decisions."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
