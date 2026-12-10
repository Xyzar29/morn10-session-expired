#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes a single line -- the expired-session notice, rewritten to be as
funny and as painful as possible -- to entry.txt in the output directory
the harness provides.
"""

import os
import sys

LINE = (
    "Your session has expired. Please log in again. "
    "The form you spent 40 minutes on has already forgotten you."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters,
# not only white space, and exactly one line.
MAX_CHARS = 199


def _valid(line: str) -> bool:
    return (
        1 <= len(line) <= MAX_CHARS
        and line.strip() != ""
        and "\n" not in line
        and "\r" not in line
    )


def main() -> int:
    # The harness hands us its directories through the environment; never
    # hardcode the literal /input or /output paths.
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "") or "/output"

    # The entry needs nothing from the input directory, but honour the
    # variable's presence so a missing /input never breaks the run.
    if input_dir and not os.path.isdir(input_dir):
        print(f"warning: MAKEFUN_INPUT_DIR {input_dir!r} not found",
              file=sys.stderr)

    line = LINE.strip()
    if not _valid(line):
        print("error: entry line must be one line of 1-199 characters",
              file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(line + "\n")

    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
