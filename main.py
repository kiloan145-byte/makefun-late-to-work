#!/usr/bin/env python3
"""Like Before the Promotion — make.fun one-line excuse for being late.

Writes exactly one excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Mia, 6, is the second character: she
hid the narrator's keys in her lunchbox so he would walk her to
school again, the way he did before his promotion took the
mornings. The change is permanent — Fridays are hers now — the
narrator loses his punctuality, and her dialogue lands as the
final words. The punishment is emotional, not administrative:
a daughter reclaiming her father, one school walk at a time.
129 of 140 characters, one line, no dependencies.
"""

import os
import sys

LINE = (
    "Sorry I'm late: Mia, 6, hid my keys in her lunchbox so I'd "
    "walk her to school; Fridays are hers now: "
    "'Like before the promotion.'"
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
