#!/usr/bin/env python3
"""The funniest thing your phone would say.

Writes one line, in the phone's own voice, to /output/entry.txt.
The line was picked by scoring ten candidates against every criterion
in the kit's judge rubric; see CANDIDATES.md for the full scoring.

Deterministic, Python 3 stdlib only, no network, no randomness.
"""

import os

# The winning line: the phone tattles on its owner's broken bedtime
# promise, and the payoff is the weirdly specific video keeping them up.
LINE = "You said you'd sleep at 11. It's 3 a.m. and you're watching a man restore a chair."

# Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the line against the gate before writing anything."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main():
    text = validate(LINE.strip())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
