#!/usr/bin/env python3
"""Sign For The Evidence — make.fun one-line excuse for being late to work.

Writes exactly one punchy excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). The cat is the antagonist, 14 pizzas are
the counted offense, and signing for the evidence is the irreversible
consequence that kept the narrator home.
"""

import os
import sys

LINE = (
    "Sorry I'm late: my cat sat on my laptop, ordered 14 pizzas, "
    "and I had to stay home to sign for the evidence."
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
