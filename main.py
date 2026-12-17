#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain.

Writes ONE funny line, in the umbrella's own voice, to /output/entry.txt.

Deterministic: the same line on every run. Python standard library only,
no network, no randomness, no file-mode changes.

The entry text is validated against a mirror of the sealed gate scorer
before it is written and again after it is read back: UTF-8 text, 1 to 280
characters, not only white space, exactly one line.
"""

import os

LINE = "I have been sitting in the back seat of a taxi since Tuesday, and the driver charges me rent now."

MAX_CHARS = 280


def validate(text):
    """Mirror of the sealed gate scorer for /output/entry.txt."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    text.encode("utf-8")  # raises if not valid UTF-8
    return True


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        validate(f.read())


if __name__ == "__main__":
    main()
