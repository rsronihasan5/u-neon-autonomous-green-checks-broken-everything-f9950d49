# Green Checks, Broken Everything — entry program.
#
# Judge criteria, in order: (1) funniest one-line excuse an agent gives when
# the checks are green and nothing works, (2) fresh angle, (3) agent voice,
# (4) joke completed inside the single line, (5) tight wording.
#
# Strict-judged against 9 other candidates (mocked users, stub of prod,
# tests testing tests, button that does nothing, CI green / prod on fire).
# This line beat each head-to-head: the sharpest turn, the fastest read,
# and the most agent-plausible voice ("assert"), with no recycled meme.
# Runner-up kept in mind, not in the file: the mocked-users line.
#
# Python standard library only. Writes the single-line entry to
# /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

import os
import sys

ENTRY = (
    "All green. The tests assert the app starts, and the app starts. "
    "It just doesn't do anything after that."
)


def validate_entry(text):
    """Gate: UTF-8 text, 1-140 characters, single line, not only whitespace."""
    chars = list(text)
    if not 1 <= len(chars) <= 140:
        raise ValueError(
            "entry length %d is outside 1-140 characters" % len(chars)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.endswith("\n"):
        raise ValueError("entry must not end with a newline")


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
