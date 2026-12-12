"""Emit one loading-screen tip for the make.fun contest.

The whole entry is a single sentence; this script just checks it fits
the contest limits and drops it where the grader looks.
"""

import os
import sys

# The tip itself, written for this revision.
# Second attempt: traded the lost-keys gag for the far crueller
# discovery that a neck can be injured by absolutely nothing.
TIP_LINE = (
    "Tip: After thirty, sleeping wrong is a status effect "
    "that lasts until Thursday."
)

MAX_CHARS = 160
MAX_WORDS = 25


def sanity_check(text):
    """Refuse to ship anything the gate would reject."""
    if not text.strip():
        raise ValueError("tip is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"tip runs {len(text)} chars, cap is {MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"tip runs {len(text.split())} words, cap is {MAX_WORDS}")


def main():
    sanity_check(TIP_LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(TIP_LINE + "\n")
    print(f"wrote {len(TIP_LINE)} chars / {len(TIP_LINE.split())} words to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
