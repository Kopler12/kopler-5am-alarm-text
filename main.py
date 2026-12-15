#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off.

Writes the alarm clock's one-line 5 a.m. text to /output/entry.txt.
Deterministic, no network, reads nothing outside the repo.

The joke: the clock pulled the all-nighter, yet its owner — who got to
sleep — is somehow still the tired one. A cheerful, faintly smug
appliance that knows exactly what it is doing to your morning.
"""

import os

# Revised pass: the smugness stays, the sentence just lands a touch cleaner now.

ENTRY = "It's 5 a.m. I've been awake all night, and somehow you're still the tired one."


def main() -> None:
    # Gate: UTF-8 text, 1-140 characters, a single line, ending with a period.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be a single non-blank line"
    assert ENTRY.endswith("."), "entry must end with a period"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
