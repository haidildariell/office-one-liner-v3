#!/usr/bin/env python3
"""Office One-Liner v3 — The Office One-Liner Open.

Writes one office joke to /output/entry.txt.
Deterministic: the same line on every run, no input, no network.
"""

import os

BEAT_SETUP = (
    'I sent "sounds good" with a period in Slack and spent the next hour '
    "wondering if I have ever been that cold to anyone in person"
)
BEAT_OVERCORRECTION = (
    ", then apologized in the same thread with three exclamation marks"
)
BEAT_PAYOFF = ', and Dana replied, "the !!! made it worse."'

LINE = BEAT_SETUP + BEAT_OVERCORRECTION + BEAT_PAYOFF


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
