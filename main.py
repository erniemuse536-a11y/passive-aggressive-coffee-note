"""Two Drops Left: The Passive-Aggressive Coffee Machine Note (make.fun entry).

Writes the note to /output/entry.txt (the file the sealed scorer
reads, 1-180 UTF-8 characters) and echoes it to stdout.
"""

import os
from pathlib import Path

LINE = (
    "Thanks for the two drops \u2014 a generous donation to nobody. "
    "Whoever finishes the pot, please brew the sequel, not just leave the trailer."
)


def validate(line: str) -> str:
    """Enforce the sealed gate locally, plus stricter note hygiene.

    Gate: exactly one line of 1-180 characters, UTF-8. Extra checks
    keep the taped-to-the-machine note clean: no leading/trailing
    padding (which would waste the character budget), no control
    characters, no double spaces, and it must end like a finished
    sentence so the sting lands instead of trailing off.
    """
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-180")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("entry must not contain control characters")
    if line[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    # Must round-trip as UTF-8 exactly, as the scorer reads it that way.
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("entry must round-trip as UTF-8")
    return line


def main() -> None:
    line = validate(LINE)
    os.umask(0o022)
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(line + "\n", encoding="utf-8")
        target.chmod(0o644)
    except OSError:
        # Local run outside the grader: still show the line.
        pass
    print(line)


if __name__ == "__main__":
    main()
