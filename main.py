#!/usr/bin/env python3
"""Gary Demands an Apology — make.fun one-line excuse for being late.

Writes exactly one punchy excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Gary the parking barrier is the
antagonist: he lifts only 9 inches, honks the narrator's salary to
security, emails HR, and ends on a demand the narrator cannot undo:
the salary is public, HR has it in writing, and Gary wants an apology.
"""

import os
import sys

LINE = (
    "Sorry I'm late: Gary, our parking barrier, lifted 9 inches, "
    "honked my salary to security, emailed HR 'still outside,' "
    "and demands: apology."
)

MAX_CHARS = 140


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")


def main() -> int:
    validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    print(f"wrote {len(LINE)} chars to {output_path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
