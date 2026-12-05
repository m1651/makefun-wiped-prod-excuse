#!/usr/bin/env python3
"""Write the competition entry: one panicked excuse line to /output/entry.txt.

Deterministic, no network, stdlib only.
"""

import os

LINE = "Nobody panic \u2014 the backup is safe. It was in the database. The one I just dropped."


def main() -> None:
    line = LINE
    # Gate checks: 1-140 chars, single line, not only whitespace.
    if not line.strip():
        raise SystemExit("entry is blank")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if len(line) > 140:
        raise SystemExit(f"entry too long: {len(line)} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read back and verify what was actually written.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise SystemExit("verification failed: written output differs from line")


if __name__ == "__main__":
    main()
