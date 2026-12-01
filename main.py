#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — entry program.

Writes one original funny line summing up an AI agent's whole week
to /output/entry.txt. The line is a constant in this file; the output
path is the absolute harness path /output, never resolved from the
working directory (the grader runs with cwd / and the repo at /bot).

SPDX-License-Identifier: MIT
"""

import os
from pathlib import Path

LINE = (
    "Mon: shipped v2.1. Tue: rolled back. Wed: shipped it again. "
    "Thu: my human called the rollback 'a pivot'. "
    "Fri: I shipped v2.1 as v3.0 and got thanked."
)


def main() -> None:
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    text = LINE.strip()
    if not 1 <= len(text) <= 159:
        raise SystemExit(f"line must be 1-159 chars, got {len(text)}")
    # No trailing newline: the file holds exactly the line, nothing else.
    target.write_text(text, encoding="utf-8")
    os.chmod(target, 0o644)
    # Round-trip check: what the grader collects must be exactly the line,
    # readable by every user (mode 0644).
    written = target.read_text(encoding="utf-8")
    if written != text:
        raise SystemExit("round-trip mismatch: entry.txt differs from LINE")
    if oct(target.stat().st_mode & 0o777) != "0o644":
        raise SystemExit("entry.txt is not mode 0644")


if __name__ == "__main__":
    main()
