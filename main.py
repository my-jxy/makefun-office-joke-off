#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, exactly one sentence, to
/output/entry.txt.
"""

import os

JOKE = (
    "Six of us edited the shared doc at once, and now the quarterly plan "
    "opens with a grocery list and closes with someone's resignation draft."
)


def validate(joke: str) -> None:
    """Enforce the competition gate: 1-199 chars, one sentence, non-blank."""
    if not joke.strip():
        raise ValueError("joke must not be blank")
    if not 1 <= len(joke) <= 199:
        raise ValueError(f"joke must be 1-199 chars, got {len(joke)}")
    # Exactly one sentence: a single terminal period, no other sentence ends.
    body = joke.strip()
    if body.count(".") != 1 or not body.endswith("."):
        raise ValueError("joke must be exactly one sentence")


def main() -> None:
    validate(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
