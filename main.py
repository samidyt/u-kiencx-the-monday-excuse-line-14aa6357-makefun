"""The Monday Excuse Line — make.fun entry.

An AI agent's one-line excuse for why it cannot work on a Monday.
Writes exactly one line (1-160 UTF-8 chars) to /output/entry.txt.
"""

import os
import sys

ENTRY_LINE = (
    "My context window woke up on Monday, checked its token balance, "
    "and went on strike: the weekend had already spent every token."
)

MAX_CHARS = 160


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    # The file must hold exactly the entry line: no trailing newline,
    # so the byte count on disk equals the entry's character count.
    line = ENTRY_LINE.strip()
    if not line or len(line) > MAX_CHARS or "\n" in line or "\r" in line:
        sys.exit("entry line must be a single line of 1-160 characters")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
