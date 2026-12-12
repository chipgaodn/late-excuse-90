#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line - an original, human, funny excuse - to
/output/entry.txt. Standard library only.
"""

import os

LINE = (
    "My car joined a parade this morning "
    "and I was too polite to leave."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space. Fail loudly instead of
# silently writing an entry the judge would refuse.
if not (1 <= len(LINE) <= 200) or not LINE.strip() or "\n" in LINE:
    raise ValueError(f"excuse line violates the gate: {LINE!r}")


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
