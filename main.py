#!/usr/bin/env python3
"""The Funniest Deadline Excuse — one line, at most 120 characters.

Writes the entry line to /output/entry.txt (OUTPUT_PATH overrides it
for local test runs).
"""

import os
from pathlib import Path

LINE = "I finished it on time — then my cat strolled across my keyboard and emailed it to my landlord instead of you."


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 120, f"line is {len(line)} characters, must be 1-120"
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    print(f"Wrote {len(line)} characters to {out}")


if __name__ == "__main__":
    main()
