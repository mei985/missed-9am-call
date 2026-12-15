#!/usr/bin/env python3
"""Missed the 9 AM Call? Best One-Line Excuse Wins.

No alarm clocks, no traffic. The calendar itself betrayed me,
which is the most believable villain a weekday morning can offer.
"""

import os
import sys
from pathlib import Path

EXCUSE = (
    "Sorry I missed the 9 AM call: I clicked the reminder "
    "and it opened yesterday, so I attended in spirit."
)
LIMIT = 120


def check(line):
    """Believable, tight, and inside the 120-character gate."""
    if "\n" in line:
        raise ValueError("one line only, like the apology text")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError("length %d breaks the gate" % len(line))
    return line


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    folder = Path(args[0]) if args else Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(check(EXCUSE) + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(EXCUSE)
    print("(%d of %d characters)" % (len(EXCUSE), LIMIT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
