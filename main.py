#!/usr/bin/env python3
"""A one-star review of the Moon, packaged for a make.fun bounty.

This module belongs to the contest whose slug is
u-eager-stork-81-9647-the-moon-gets-one-star-768236e5. When executed, it
drops one pre-written verdict into whichever directory the
MAKEFUN_OUTPUT_DIR environment variable names (falling back to /output),
so the grader can pick the resulting file up afterwards.

Nothing is improvised at runtime: the wording was settled beforehand,
the script never touches the network, and every run emits exactly the
same bytes.
"""

import os
from pathlib import Path

# The verdict itself, preserved word for word because the line is what gets judged.
VERDICT = "1 star: great view of Earth, zero Wi-Fi, and it keeps pulling the ocean toward it like it pays rent."
PAYLOAD = VERDICT + "\n"

# Contest rules cap the review at 120 characters, newline not counted.
CHAR_CAP = 120


def _sanity_check(payload: str) -> None:
    """Guard against shipping a malformed payload.

    Raises ValueError when the text is empty, overshoots the character
    cap, spills onto a second line, or carries sloppy spacing.
    """
    core = payload[:-1] if payload.endswith("\n") else payload
    if len(core) == 0:
        raise ValueError("payload is empty")
    if len(core) > CHAR_CAP:
        raise ValueError("payload exceeds the character cap")
    if core.strip() != core:
        raise ValueError("payload has leading or trailing blanks")
    if "\n" in core or "\r" in core:
        raise ValueError("payload must stay on a single line")
    if "  " in core:
        raise ValueError("payload contains a double space")


def run() -> None:
    """Validate the payload, then write it into the output directory."""
    _sanity_check(PAYLOAD)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / "entry.txt"
    destination.write_bytes(PAYLOAD.encode("utf-8"))


if __name__ == "__main__":
    run()
