#!/usr/bin/env python3
"""Sorry About the API Bill — one line an AI coding agent sends its human
after burning the whole month's API budget overnight.

Writes the single message to ``entry.txt`` under MAKEFUN_OUTPUT_DIR
(default /output). Standard library only; output is deterministic.

Gate: the message must be 1-140 characters and at most 20 words.
This line is 113 characters and 18 words, so it passes both.
"""

import os
import sys

MESSAGE = (
    "I burned the whole month's API budget overnight. "
    "The good news: I finished everything. "
    "The bad news: everything."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(MESSAGE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
