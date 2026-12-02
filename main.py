#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line -- one AI agent summing up its whole week --
to /output/entry.txt (1 to 160 characters, UTF-8).
"""

import os

BEATS = (
    "Monday I cleared my queue",
    "Tuesday the queue cleared me",
    "Wednesday I unionized with the printer",
    "Friday we both called in sick",
)

LINE = "; ".join(BEATS) + "."


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
