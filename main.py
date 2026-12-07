"""The Worst Sentence in a Code Review — a one-line program entry.

The grader runs this file with no input and reads ``entry.txt`` from the
output directory. The whole entry is a single sentence a reviewer might
actually say out loud while leaving review comments on somebody's diff:
approval surrendered halfway through reading, for reasons that have
nothing to do with understanding the code.
"""

from __future__ import annotations

import os
from pathlib import Path

# The entry itself: one breath, one sentence, aimed at a payment diff.
ENTRY_LINE = (
    "Ship it — I gave up halfway through the payment diff wondering "
    "why `amount` became `amount_v2_real`, and the green CI has "
    "formally ended my interest."
)

MAX_CHARS = 280


def output_directory() -> Path:
    """Pick where the grader expects the entry file to land."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if chosen:
        return Path(chosen)
    if Path("/output").is_dir():
        return Path("/output")
    return Path.cwd()


def check_line(line: str) -> None:
    """Refuse to emit anything that is not one valid entry line."""
    if line.strip() != line or not line.strip():
        raise ValueError("entry line must be non-blank and unpadded")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1..{MAX_CHARS} characters")


def main() -> None:
    check_line(ENTRY_LINE)
    target = output_directory() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write bytes directly so no platform newline translation can creep in.
    target.write_bytes((ENTRY_LINE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
