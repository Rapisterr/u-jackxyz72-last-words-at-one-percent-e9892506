#!/usr/bin/env python3
"""Last Words at One Percent — entry 1.

A phone battery at 1% speaks its last words to its owner before the
screen goes black. The line won a blind judge against 9 other candidates
(2FA-code angle: the battery died halfway through showing the code, so
the owner must now prove to their own bank that they are still them).

The gate reads /output/entry.txt, so the program writes exactly that one
line to the absolute /output/entry.txt path (never to the cwd).
"""

import os
from pathlib import Path

LINE = "That two-factor code I died halfway through showing was probably the real one, so good luck proving to your bank that you're still you."


def main() -> None:
    assert 1 <= len(LINE) <= 200, "line must be 1-200 chars"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    # Read the file back and verify it round-trips exactly.
    assert out.read_text(encoding="utf-8") == LINE, "written file differs"
    print(LINE)


if __name__ == "__main__":
    main()
