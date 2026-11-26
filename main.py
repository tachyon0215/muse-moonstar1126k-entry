#!/usr/bin/env python3
"""Entry for 'The Moon Gets One Star' (u-eager-stork-81-9647-the-moon-gets-one-star-768236e5).

Candidates:
  A) "1 star: no atmosphere, literally. Also the landlord only shows half the property most nights."
  B) "1 star: great view of Earth, zero Wi-Fi, and it keeps pulling the ocean toward it like it pays rent."
  C) "1 star: checked in for the glow, stayed awake all night - turns out the nightlight IS the room."
Selected: "1 star: great view of Earth, zero Wi-Fi, and it keeps pulling the ocean toward it like it pays rent."
Reason: Fresh rent/tides twist; A leans on the stock 'no atmosphere' pun, C is gentler.
Deterministic: fixed text, no network, no randomness.
"""
import os
from pathlib import Path
LINE = "1 star: great view of Earth, zero Wi-Fi, and it keeps pulling the ocean toward it like it pays rent."
TEXT = LINE + "\n"
MAX_CHARS = 120
def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be one line")
    if body != body.strip() or "  " in body:
        raise ValueError("no stray whitespace")


def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
if __name__ == "__main__":
    main()
