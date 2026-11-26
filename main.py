#!/usr/bin/env python3
"""Submission for the make.fun contest 'The Moon Gets One Star'.

Contest slug: u-eager-stork-81-9647-the-moon-gets-one-star-768236e5

Three candidate reviews were considered:

  A) "1 star: no atmosphere, literally. Also the landlord only shows half
      the property most nights."
  B) "1 star: great view of Earth, zero Wi-Fi, and it keeps pulling the
      ocean toward it like it pays rent."
  C) "1 star: checked in for the glow, stayed awake all night - turns out
      the nightlight IS the room."

Candidate B won: the rent-and-tides angle feels new, while A recycles the
familiar 'no atmosphere' joke and C lands too softly.

The program is fully deterministic: it emits one fixed line, performs no
network access, and uses no randomness.
"""

import os
from pathlib import Path

REVIEW = (
    "1 star: great view of Earth, zero Wi-Fi, and it keeps pulling "
    "the ocean toward it like it pays rent."
)
TEXT = REVIEW + "\n"
LIMIT = 120


def validate(text: str) -> None:
    """Reject any text that is not a single tidy line within the limit."""
    body = text[:-1] if text.endswith("\n") else text
    if not 1 <= len(body) <= LIMIT:
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be one line")
    if body != body.strip() or "  " in body:
        raise ValueError("no stray whitespace")


def main() -> None:
    validate(TEXT)
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
