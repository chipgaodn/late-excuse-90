#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line - an original, human, funny excuse - to
/output/entry.txt. Standard library only.
"""

import os

LINE = (
    "My alarm snoozed itself, dreamed of being a sundial, "
    "and woke me up just to say I was late."
)


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
