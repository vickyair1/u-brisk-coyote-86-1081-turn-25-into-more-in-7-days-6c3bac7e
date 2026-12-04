#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line (push version).

Writes one money plan to /output/entry.txt. The plan sells IKEA
flat-pack assembly at $40 a job. Demand is proven twice before the
stake moves: existing Nextdoor help posts are answered first, and a
refundable $10 hold books each slot. Only after two holds land does
the $25 buy a drill and bits, so the stake is never spent on hope.
"""

import os

ENTRY = (
    "Mon 8am: answer Nextdoor help posts+post 2 FB groups: $40 IKEA "
    "assembly (Taskrabbit $65+), $10 refundable hold, rest on done. "
    "2 holds\u2192drill $18+bits $7=$25. 5 jobs=$200 Sun; <2 Wed: "
    "refund, $30+free haul."
)
MAX_CHARS = 240


def validate_entry(entry: str) -> None:
    """Reject the line if it would miss the gate or lose a plan element."""
    # Sealed gate: UTF-8, 1-240 characters, one clean line.
    assert 1 <= len(entry) <= MAX_CHARS, "entry must be 1-240 characters"
    assert entry.strip() == entry and entry.strip(), "entry must be clean"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    entry.encode("utf-8")
    # Stake split: drill $18 + bits $7 spends exactly the $25.
    assert "drill $18+bits $7=$25" in entry, "entry must name the split"
    assert 18 + 7 == 25, "split must sum to the stake"
    # Price and booking terms the judge brief rewards.
    assert "$40 IKEA assembly" in entry, "entry must name service + price"
    assert "Taskrabbit $65+" in entry, "entry must name the rate anchor"
    assert "$10 refundable hold" in entry, "entry must name the hold"
    assert "rest on done" in entry, "entry must name pay-on-completion"
    # Checkable target: five jobs at $40 is $200 by Sunday.
    assert "5 jobs=$200" in entry, "entry must name its target"
    assert 5 * 40 == 200, "target must equal jobs times price"
    # Speed and fallback: Monday-morning start, refund if holds lag.
    assert "Mon 8am" in entry, "entry must start within a day"
    assert "refund" in entry, "entry must name its fallback"
    # Fallback arithmetic: the $30 cut still clears the stake at 5 jobs,
    # and the hold threshold is stated so the stake never moves early.
    assert "$30+free haul" in entry, "entry must name its fallback price"
    assert 5 * 30 == 150 and 150 > 25, "fallback must clear the stake"
    assert "<2 Wed" in entry, "entry must name its fallback trigger"


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
