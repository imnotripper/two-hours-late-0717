#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — make.fun entry.

Writes one believable-but-ridiculous text to the boss after
oversleeping: at most 25 words, inside the 1-180 character gate.
Standard library only.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry—I set three alarms; overnight they unionized, "
    "negotiated a later start, and won. I'm two hours late, "
    "bringing pastries as reparations."
)

MAX_CHARS = 180
MAX_WORDS = 25


def validate(text: str) -> None:
    """Enforce the gate, the word cap, and single-line boss-text shape."""
    if text != text.strip() or "\n" in text:
        raise ValueError("excuse must be one trimmed line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate violated: {len(text)} chars")
    words = len(text.split())
    if not 1 <= words <= MAX_WORDS:
        raise ValueError(f"word cap violated: {words} words")
    if "two hours late" not in text.lower():
        raise ValueError("excuse must own the two hours")


def main() -> None:
    validate(EXCUSE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    # Round-trip: what landed on disk must be exactly the excuse.
    if target.read_text(encoding="utf-8").strip() != EXCUSE:
        raise RuntimeError("round-trip mismatch")
    print(EXCUSE)
    print(f"({len(EXCUSE)} chars, {len(EXCUSE.split())} words) -> {target}")


if __name__ == "__main__":
    main()
