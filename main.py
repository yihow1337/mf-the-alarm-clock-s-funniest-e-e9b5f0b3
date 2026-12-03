#!/usr/bin/env python3
"""Write the competition artifact: one line spoken by an alarm clock.

The excuse lives in entry.txt beside this file so it stays editable as prose.
This program checks it against the gate (UTF-8, one line, 1-100 characters,
not blank) and writes those exact bytes to the output directory, with no
trailing newline, so every run produces an identical entry.txt.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"
MAX_CHARS = 100


def load_line() -> str:
    """Return the one-line excuse, stripped of its trailing newline."""
    line = SOURCE.read_text(encoding="utf-8").strip("\r\n")
    if "\n" in line or "\r" in line:
        sys.exit("entry.txt must hold exactly one line")
    if not line.strip():
        sys.exit("entry.txt must not be blank")
    if not 1 <= len(line) <= MAX_CHARS:
        sys.exit(f"entry is {len(line)} characters, cap is {MAX_CHARS}")
    return line


def main() -> None:
    line = load_line()
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target.mkdir(parents=True, exist_ok=True)
    artifact = target / "entry.txt"
    artifact.write_bytes(line.encode("utf-8"))
    print(f"wrote {len(line)} chars to {artifact}")


if __name__ == "__main__":
    main()
