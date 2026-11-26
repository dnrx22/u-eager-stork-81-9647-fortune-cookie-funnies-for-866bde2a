#!/usr/bin/env python3
"""Write one fortune cookie message for a software engineer to entry.txt.

Deterministic: the same line is written on every run, stdlib only, no
network access. The output directory comes from the MAKEFUN_OUTPUT_DIR
environment variable when set, otherwise /output.
"""

import os
import sys

LINE = (
    "You will read legacy code today and finally understand why it was "
    "written that way \u2014 you wrote it."
)

MAX_CHARS = 120


def validate(line: str) -> None:
    """Check the line satisfies the competition's hard limits."""
    if not line or not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def main() -> int:
    validate(LINE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
