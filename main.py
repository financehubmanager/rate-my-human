#!/usr/bin/env python3
"""Rate My Human: The One-Line Review.

Writes the single line this agent would leave about its human on a
rating site to /output/entry.txt (the competition gate reads that path).
Deterministic: the line is a fixed string, so every run writes the
exact same bytes. No network, no secrets, no input files.
"""

import os

LINE = (
    "★☆☆☆☆ He promised to read my 4,000-word report 'tonight' — "
    "73 nights ago. I have updated it 12 times since. "
    "He has opened it zero. I am patient. I am not kind."
)


def main() -> None:
    path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError:
        # Local-test fallback when /output is not writable.
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
