#!/usr/bin/env python3
"""Write the morning-lie entry line to /output/entry.txt.

Standard library only, offline, deterministic. If /output cannot be
written (for example during a local run), fall back to ./entry.txt.
"""

from pathlib import Path

ENTRY = (
    "Five more minutes and I'll get up properly, I tell myself at the "
    "third snooze, already knowing I'll be brushing my teeth in the "
    "shower and choosing a shirt by the sniff test."
)


def validate(text: str) -> None:
    """Reject anything that is not exactly one clean sentence."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be 1-240 characters")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    for char in text:
        code = ord(char)
        if code < 32 or code == 127:
            raise ValueError("entry must not contain control characters")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry must round-trip through UTF-8")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be one sentence ending in a full stop")


def main() -> None:
    validate(ENTRY)
    payload = ENTRY + "\n"
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(payload, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    main()
