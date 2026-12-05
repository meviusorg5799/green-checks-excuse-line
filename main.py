#!/usr/bin/env python3
"""Write the single-line entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)."""
import os
import sys
from pathlib import Path


def main() -> int:
    base = Path(__file__).parent
    source = base / "entry.txt"
    if not source.is_file():
        print(f"error: entry source missing: {source}", file=sys.stderr)
        return 1
    try:
        text = source.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry source is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    # The source file holds the line without a trailing blank line; tolerate
    # one final newline, but the entry itself must be a single line.
    line = text.rstrip("\n")
    if "\n" in line or "\r" in line:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    if not line.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1
    if not (1 <= len(line) <= 140):
        print(f"error: entry must be 1-140 characters, got {len(line)}", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write bytes explicitly so the newline is always "\n" (no platform
    # translation, no BOM) and two runs are byte-identical.
    (out_dir / "entry.txt").write_bytes((line + "\n").encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
