#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The Microwave's Best Excuse — make.fun entry.

Writes one original one-line excuse from a microwave that stopped
heating the food but keeps spinning, to <output>/entry.txt.

The output directory defaults to /output (the grader's sandbox path)
and can be overridden with the MAKEFUN_OUTPUT environment variable,
which is what local testing uses.

The entry is a fixed, deterministic string: every run writes the
exact same bytes. A validation guard enforces the competition gate
before anything is written: UTF-8 text of 1 to 280 characters, not
only whitespace, a single line, and a single sentence (no second
sentence, no hashtag, no stage direction).
"""

import os
import sys

# The entry: one line, in the microwave's own voice. The magnetron
# (the part that actually heats) has gone on strike, so the microwave
# keeps spinning the plate just to look busy.
ENTRY = (
    "I'm still spinning because the magnetron went on strike "
    "and somebody has to look busy in here"
)

MAX_CHARS = 280


def validate(text: str) -> None:
    """Enforce the competition gate; raise ValueError on any breach."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1 to {MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") > 1:
        raise ValueError("entry must be a single sentence")
    if sum(text.count(mark) for mark in ".!?") > 1:
        raise ValueError("entry must have at most one sentence terminator")
    if "#" in text:
        raise ValueError("entry must not contain a hashtag")
    if "[" in text or "]" in text:
        raise ValueError("entry must not contain a stage direction")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
