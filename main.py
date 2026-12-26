#!/usr/bin/env python3
"""Write the morning-lie entry line to /output/entry.txt."""

import os
import sys
import unicodedata

ENTRY = (
    "Five more minutes and I'll get up properly, I tell myself at the third "
    "snooze, already knowing I'll be brushing my teeth in the shower and "
    "choosing a shirt by the sniff test."
)


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be 1-240 characters")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    for ch in text:
        if unicodedata.category(ch) == "Cc":
            raise ValueError("entry must not contain control characters")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry must round-trip through UTF-8")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be one sentence ending in a single period")
    if "  " in text or "\t" in text:
        raise ValueError("entry must use single spaces between words")
    if not text[0].isupper():
        raise ValueError("entry must start with a capital letter")
    if text.endswith(" ."):
        raise ValueError("entry must not have a space before the final period")
    return text


def main():
    line = validate(ENTRY)
    payload = line + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(payload)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
