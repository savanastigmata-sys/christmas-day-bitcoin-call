#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — make.fun entry (program/v1).

Writes one English Bitcoin outlook ending in a Christmas Day 2026 price
call to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic, stdlib only, no network, no randomness: every run writes
the exact same bytes, so the grader's two runs match.
"""

import os
import sys

# Grader runs `python3 -P -s main.py` from another directory: make sure the
# script's own directory is importable even though -P keeps it off sys.path.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY_TEXT = (
    "Bitcoin trades near $47,000 on 7 December, after sliding to $40,953 over "
    "the weekend \u2014 its lowest since January 2024 \u2014 and falling 38% in a "
    "month. The damage has a cause. US spot ETFs lost $1.4bn in December so far "
    "(Farside, 4 sessions) after a record $5.8bn November outflow; BlackRock's "
    "IBIT alone shed $1.1bn. The trigger is fear that AI advances threaten old "
    "wallets' encryption (Reuters, 7 Dec), and the Fed is expected to hike to "
    "4.00-4.25% on 9 December with PCE inflation at 3.8%. Against that, supply "
    "is tight: the April 2024 halving cut new issuance to 3.125 BTC per block, "
    "and 20.12m of 21m coins are mined. Call: $44,000 on Christmas Day 2026, "
    "range $38,000-$52,000, confidence 55%. Wrong if ETF flows turn to $500m+ "
    "weekly inflows or the Fed signals no further hikes."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY_TEXT.encode("utf-8")
    if not 1 <= len(ENTRY_TEXT) <= 800:
        raise SystemExit(
            "entry text must be 1-800 characters, got %d" % len(ENTRY_TEXT)
        )
    with open(path, "wb") as fh:
        fh.write(data)
    # Read back and confirm the exact bytes landed (cheap self-check).
    with open(path, "rb") as fh:
        if fh.read() != data:
            raise SystemExit("entry.txt read-back mismatch")
    print("wrote %s (%d characters)" % (path, len(ENTRY_TEXT)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
