#!/usr/bin/env python3
"""Funniest One-Line Alarm Clock Review — v2 angle-switch.

V1 (radio traffic report) ranked Round 1 #1,740/4,100 provisional,
so this version switches vehicle entirely: a rolling alarm clock
that escapes and hides, a vehicle nearly untouched in field titles
(wheels/rolling/chase ~0) against saturated snooze/stars/landlord.
One concrete time, twist in the final clause, near-full budget.
Deterministic: no network, random, clock, or model calls.
"""

TITLE = "Push-Ups for My Snooze"

ENTRY = (
    "Bought the rolling model: at 6:30 it dives off the nightstand, "
    "hides under the dresser, and charges me push-ups in the dark "
    "for my snooze."
)


def validate(entry: str) -> str:
    if not 1 <= len(entry) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if "\n" in entry or not entry.strip():
        raise ValueError("entry must be one non-blank line")
    return entry


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(validate(ENTRY))


if __name__ == "__main__":
    main()
