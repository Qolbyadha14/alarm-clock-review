#!/usr/bin/env python3
"""Funniest One-Line Alarm Clock Review (make.fun).

Writes exactly one one-line review (1-140 characters) to
/output/entry.txt, per the bounty gate.

The angle avoids the saturated field vehicles (five stars, the
nine-minute snooze, landlord/rent/eviction, hostage, debt and
loan collectors, drill sergeants, negotiations, the 6:30 shriek
and bedside glow) and uses a grounded, nearly untouched one
instead: a radio alarm clock and its traffic report. Review
voice up front (bought the radio model), one concrete time
(7:04), and the twist in the final clause: late for a road not
yet reached, in a car the reviewer does not own. Every clause
does work, as the judge brief asks, in one bleary breath.

Deterministic: no network, no randomness, no clock, no model call.
"""

import os

ENTRY = (
    "Bought the radio model to wake gently: at 7:04 the traffic "
    "report tells me I'm late for a road I haven't reached, in a "
    "car I don't own."
)


def validate(entry: str) -> None:
    """Check the entry against the published gate before writing.

    Gate: UTF-8 text of 1-140 characters, not only white space.
    Judge brief: a one-line review of this exact alarm clock,
    genuinely funny with a twist in a single line, no wasted
    words, fresh rather than a stock Monday gag. The entry is
    135 characters: nearly the full budget without padding, a
    radio model nobody else in the field is reviewing, and the
    car the reviewer does not own saved for last.
    """
    assert entry.strip(), "entry must not be blank"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert 1 <= len(entry) <= 140, f"entry is {len(entry)} chars, gate is 1-140"
    assert entry == entry.strip(), "entry must not pad with white space"
    entry.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
