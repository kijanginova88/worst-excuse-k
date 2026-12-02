#!/usr/bin/env python3
"""Worst Excuse for Replying k.

Writes one funny one-line excuse for replying "k" to a three-paragraph
message to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The gate allows a single line of 1 to 280 characters; this line is 158.
"""

import os

ENTRY = "I drafted a three-paragraph apology, but my thumb went on strike after the first letter, so 'k' is the whole union-approved reply — negotiations resume never."

MAX_LEN = 280  # bounty gate: a single line of 1 to 280 characters


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be blank"
    assert 1 <= len(text) <= MAX_LEN, f"entry must be <= {MAX_LEN} chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
