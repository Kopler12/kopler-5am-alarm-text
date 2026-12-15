#!/usr/bin/env python3
"""A pocket-sized dawn messenger.

Running this file drops one short note into /output/entry.txt.
The note is fixed on purpose: the competition judges a single line,
so there is no randomness, no clock reading, and no network call.
"""

from pathlib import Path

# The clock did the night shift; its owner still lost the sleep contest.
NOTE = "It's 5 a.m. I've been awake all night, and somehow you're still the tired one."
DESTINATION = Path("/output/entry.txt")
MAX_CHARS = 140


def sanity_check(text: str) -> None:
    """Refuse anything the gate would throw out."""
    if not text.strip():
        raise ValueError("blank note")
    if len(text) > MAX_CHARS:
        raise ValueError("note runs past the character cap")
    if "\n" in text:
        raise ValueError("note must stay on one line")
    if not text.endswith("."):
        raise ValueError("note needs its closing period")


def deliver() -> None:
    # Validate before touching disk, so a bad edit fails loudly at home.
    sanity_check(NOTE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver()
