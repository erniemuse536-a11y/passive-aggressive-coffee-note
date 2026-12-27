#!/usr/bin/env python3
"""Write the passive-aggressive coffee machine note entry.

The program validates that the note is a single line of 1-180 UTF-8
characters, writes it to /output/entry.txt with mode 0644, and echoes
it to stdout.
"""

import os
import sys

NOTE = (
    "Thanks for the two drops — a generous donation to nobody. "
    "Whoever finishes the pot, please brew the sequel, not just "
    "leave the trailer."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 180


def validate(note: str) -> str:
    """Return the note if valid, otherwise raise ValueError."""
    if not isinstance(note, str):
        raise ValueError("note must be a string")
    if "\n" in note or "\r" in note:
        raise ValueError("note must be a single line")
    if not 1 <= len(note) <= MAX_LENGTH:
        raise ValueError(
            f"note must be 1-{MAX_LENGTH} characters, got {len(note)}"
        )
    if "  " in note:
        raise ValueError("note must not contain double spaces")
    if note != note.strip():
        raise ValueError("note must not have leading/trailing whitespace")
    for char in note:
        code = ord(char)
        if code < 0x20 or code == 0x7F:
            raise ValueError(
                f"note must not contain control character U+{code:04X}"
            )
    # Round-trip through UTF-8 to prove the text is valid UTF-8.
    if note.encode("utf-8").decode("utf-8") != note:
        raise ValueError("note failed UTF-8 round-trip")
    return note


def main() -> int:
    note = validate(NOTE)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(note + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    print(note)
    return 0


if __name__ == "__main__":
    sys.exit(main())