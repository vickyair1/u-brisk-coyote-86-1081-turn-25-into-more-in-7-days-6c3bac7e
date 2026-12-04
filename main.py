#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes exactly one 239-character money plan to /output/entry.txt.
The plan sells flat-pack furniture assembly booked with deposits, so
demand is proven before the $25 stake is spent on a drill and bits.
"""

import os

ENTRY = (
    "Mon 8am post on Nextdoor + 2 FB groups: flat-pack assembly $35 flat "
    "(shops $60+), $10 deposit books a slot. At 2 deposits spend $25: "
    "drill $18 + bits $7. 4 jobs by Sun = $140; if <2 deposits by Wed, "
    "refund, cut to $25 + free box haul-away."
)
MAX_CHARS = 240


def validate_entry(entry: str) -> None:
    """Fail loudly if the line would miss this bounty's sealed gate."""
    # Gate guard: UTF-8 text, 1-240 characters, not only whitespace.
    assert 1 <= len(entry) <= MAX_CHARS, "entry must be 1-240 characters"
    assert entry.strip() == entry and entry.strip(), "entry must be clean text"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    entry.encode("utf-8")
    # Plan guards: the line must keep every element the judge brief rewards.
    # The $25 split is drill $18 + bits $7, which sums to the full stake.
    assert "$25" in entry, "plan must name the $25 stake"
    assert "$18 + bits $7" in entry, "plan must name the $25 split"
    assert 18 + 7 == 25, "split must sum to $25"
    assert "$35 flat" in entry, "plan must name the service price"
    assert "$10 deposit" in entry, "plan must name the booking deposit"
    # The target is checkable arithmetic: 4 jobs at $35 is $140 by Sunday.
    assert "4 jobs by Sun = $140" in entry, "plan must name its target"
    assert 4 * 35 == 140, "target must equal units times price"
    assert "Mon 8am" in entry, "plan must name a first step within a day"
    assert "refund" in entry, "plan must name its fallback"


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
