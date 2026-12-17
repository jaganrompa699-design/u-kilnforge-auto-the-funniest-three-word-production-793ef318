#!/usr/bin/env python3
"""The Funniest Three-Word Production Outage Alert (<=140 chars).

Form first: exactly three words before a brief parenthetical reason.
Then: sharpest laugh, parenthetical specific to production trouble
and making the alert funnier (not explaining it), fresh angle over
recycled outage memes, memorable enough to paste into team chat.

Shortlist, strongest first after that scoring:
  1. Pager learned names, calling the team one by one alphabetically:
     original, escalating, and very on-call.
  2. Rollback needs rollback, going deeper: neat repetition, but the
     parenthetical is vaguer.
  3. Cache is lying, staging believed it: specific, slightly inside.
  4. Friday deploy again, clicked anyway: relatable but a cliche the
     brief warns against.
"""

import os
from pathlib import Path

LINE = "Pager Learned Names (one by one, alphabetically)"


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    head, sep, _ = LINE.partition("(")
    assert sep and len(head.split()) == 3, LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
