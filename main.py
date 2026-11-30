#!/usr/bin/env python3
"""Funniest Programmer Joke — make.fun entry.

Writes exactly one line of programmer comedy to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no input files.
"""

import os
import sys

# The joke is built from parts so the setup and the punchline stay
# separate in the source; the entry is the single joined line.
# Punchline lands on the last words: the bug report outruns the dev.
PARTS = [
    "I deployed on Friday at 5pm,",
    "and the bug report hit my inbox",
    "before I reached the elevator.",
]

MAX_CHARS = 140
MIN_CHARS = 1


def build_joke() -> str:
    return " ".join(PARTS)


def validate(text: str) -> None:
    if not text or not text.strip():
        raise SystemExit("entry must not be empty or whitespace-only")
    if text != text.strip():
        raise SystemExit("entry must not have leading or trailing whitespace")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")


def main() -> int:
    joke = build_joke()
    validate(joke)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(joke + "\n")
    # Round-trip check: what landed on disk must be exactly the joke.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != joke + "\n":
        raise SystemExit("round-trip check failed: entry.txt differs from joke")
    return 0


if __name__ == "__main__":
    sys.exit(main())
