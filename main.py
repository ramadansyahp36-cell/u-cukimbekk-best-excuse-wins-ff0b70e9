#!/usr/bin/env python3
"""Best Excuse Wins — one self-checking program.

Writes a single-sentence excuse for missing a deadline to
/output/entry.txt (or argv[1]), then reads it back and prints its sha256.

The line: "I emailed it at 11:59, but the attachment was a photo of my
lunch, and honestly the lunch was excellent."

Why this line, against the judge's published brief (most important first):
1. On-subject: an excuse for missing a deadline (the work was emailed
   at 11:59 but the wrong file went out, so the deadline was missed).
2. Sounds like a real excuse said out loud: concrete detail (11:59,
   photo of lunch) with a specific voice, not a generic shrug.
3. Earns the laugh from surprise and understatement: the sharp turn
   "and honestly the lunch was excellent" undercuts the apology.
4. Lands on the first reading: one scene, no extra context needed.
5. Tight: every word carries weight, nothing tacked on.

Fresh: not a reuse of earlier excuse entries (the 47-minute column
rename, the 4:58 Friday bugs line), and no stock excuse (no dog ate
the homework, no traffic, no alarm, no dead Wi-Fi).
"""

import hashlib
import sys
from pathlib import Path

LINE = (
    "I emailed it at 11:59, but the attachment was a photo of my lunch, "
    "and honestly the lunch was excellent."
)

# Stock excuses the judge brief says fall away early; refuse them.
STOCK = (
    "dog ate",
    "traffic",
    "alarm",
    "wi-fi died",
    "wifi died",
    "recalculating",
    "traffic light",
    "my internet",
)


def check(text: str) -> None:
    """Gate the line against the bounty gate (1-140 chars) plus the
    judge brief's on-task guards. Raises ValueError on any failure."""
    if not (1 <= len(text) <= 140):
        raise ValueError(f"length {len(text)} outside 1-140")
    if text != text.strip():
        raise ValueError("leading or trailing whitespace")
    if text.strip() != text or not text.strip():
        raise ValueError("only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("must be a single line")
    if any(ord(c) < 32 for c in text):
        raise ValueError("control character present")
    if not text.endswith("."):
        raise ValueError("must end with a period")
    if text.count(".") != 1:
        raise ValueError("must be exactly one sentence")
    for bad in ("!", "?", ";"):
        if bad in text:
            raise ValueError(f"forbidden character {bad!r}")
    # NOTE: ":" is allowed here — it is part of the concrete time
    # detail "11:59", not a list separator.
    # On-task anchors: a real emailed excuse with a concrete detail.
    for anchor in ("emailed", "lunch", "11:59"):
        if anchor not in text:
            raise ValueError(f"missing on-task anchor {anchor!r}")
    lowered = text.lower()
    for stock in STOCK:
        if stock in lowered:
            raise ValueError(f"stock excuse {stock!r} refused")


def main(argv: list[str]) -> int:
    check(LINE)
    out = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    data = out.read_bytes()
    if data.decode("utf-8") != LINE:
        raise ValueError("read-back mismatch")
    print(hashlib.sha256(data).hexdigest())
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
