#!/usr/bin/env python3
"""One Word From Grandma — entry program.

Writes the single word our grandma would text about AI to
/output/entry.txt: exactly five letters, no trailing newline.
"""

import os

WORD = "robit"  # Grandma's typo for "robot": warm, a little baffled, funny.
OUTPUT_PATH = "/output/entry.txt"


def validate(word):
    """Check the entry word: one word, 1-30 characters, not only whitespace.

    A single word means no whitespace anywhere inside it — a grandma texts
    one word, not a phrase — and no control characters, so the file the
    judge reads is exactly the word and nothing else.
    """
    if not isinstance(word, str):
        raise TypeError("entry word must be text")
    if not 1 <= len(word) <= 30:
        raise ValueError("entry word must be 1-30 characters long")
    if not word.strip():
        raise ValueError("entry word must not be only whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry word must be a single word (no whitespace)")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in word):
        raise ValueError("entry word must not contain control characters")
    if not 1 <= len(word.encode("utf-8")) <= 30:
        raise ValueError("entry word must be 1-30 bytes as UTF-8")
    return word


def main():
    word = validate(WORD)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(word)
    # Read-back verification: the file must hold exactly the word, byte for byte.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != word.encode("utf-8"):
        raise RuntimeError("read-back mismatch: entry.txt does not hold the word")
    print(f"wrote {len(written)} bytes to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
