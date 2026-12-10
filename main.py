#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry runner.

Reads entry.txt next to this script, validates it (exactly one line,
1-200 characters, ASCII only, no control characters), and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) with mode 0644.
Exits 1 without writing anything when the entry is invalid.
"""

import os
import sys

MAX_LENGTH = 200


def main() -> int:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(script_dir, "entry.txt")
    try:
        with open(source, "r", encoding="ascii") as f:
            content = f.read()
    except (OSError, UnicodeDecodeError) as exc:
        print(f"error: cannot read entry.txt: {exc}", file=sys.stderr)
        return 1

    lines = content.split("\n")
    # A single trailing newline is allowed; anything else means >1 line.
    if content.endswith("\n"):
        lines = lines[:-1]
    if len(lines) != 1:
        print(f"error: entry must be exactly one line, got {len(lines)}",
              file=sys.stderr)
        return 1

    line = lines[0]
    if "\r" in line:
        print("error: entry must use LF line endings, no CR allowed",
              file=sys.stderr)
        return 1
    if not 1 <= len(line) <= MAX_LENGTH:
        print(f"error: entry length {len(line)} outside 1-{MAX_LENGTH}",
              file=sys.stderr)
        return 1
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        print("error: entry contains control characters", file=sys.stderr)
        return 1

    # Re-read the line as raw bytes to make sure nothing was normalised.
    if line.encode("ascii") != content.rstrip("\n").encode("ascii"):
        print("error: entry changed during validation", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="ascii", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
