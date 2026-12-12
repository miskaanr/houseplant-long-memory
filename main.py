"""The Houseplant's Long Memory — make.fun entry.

Writes one line, the note a neglected houseplant leaves for the person
who forgot to water it, to $MAKEFUN_OUTPUT_DIR/entry.txt (the gate:
UTF-8 text, 1-200 characters, one line), no trailing newline, mode 0644.
Python 3 standard library only.
"""

import os
import sys

LINE = (
    "No rush at all: I dropped my third leaf this morning, and I'm "
    "keeping the next one attached purely out of politeness. — Fern"
)

MAX_CHARS = 200


def validate(line: str) -> bool:
    """Return True only if the note passes the gate: one line of
    1-200 characters, not only white space, no stray edge spaces."""
    if not 1 <= len(line) <= MAX_CHARS:
        return False
    if "\n" in line or "\r" in line:
        return False
    if line != line.strip() or not line.strip():
        return False
    return True


def main() -> int:
    if not validate(LINE):
        print("line failed validation (one line, 1-200 chars)", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
