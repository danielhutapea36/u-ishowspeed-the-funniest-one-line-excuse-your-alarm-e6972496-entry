#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

make.fun entry (program/v1). Writes one funny line — the alarm clock's
own excuse for not waking its owner — to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line is a fixed constant: stdlib only, no network, no randomness,
no clock reads, so every run writes byte-identical output. Before
writing, the program validates the line against the competition gate
(RULES.txt): UTF-8 text of 1 to 200 characters, not only white space,
a single line and a single sentence. It fails loudly instead of
writing an invalid entry.
"""

import os
import sys

LINE = (
    "I rang at 7am sharp, you threw me across the room, so from today "
    "I only beep from under the bed \u2014 quietly, out of self-respect."
)

MAX_CHARS = 200  # competition gate: 1 to 200 characters


def validate(line: str) -> None:
    """Fail loudly if the line breaks any rule of the gate."""
    if not line or not line.strip():
        raise ValueError("line must not be only white space")
    if line != line.strip():
        raise ValueError("line must not start or end with white space")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "line is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if "  " in line:
        raise ValueError("line must not contain two spaces in a row")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line must not contain control characters")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")
    line.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8


def main() -> int:
    try:
        validate(LINE)
    except (ValueError, UnicodeEncodeError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    # Read the file back and refuse success unless the bytes on disk are
    # exactly the intended line, so a truncated or garbled write can
    # never pass silently.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != LINE.encode("utf-8"):
        print("error: entry.txt on disk does not match the line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
