#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint entry.

Writes the single judged line to /output/entry.txt (the grader's path).
Stdlib only; resolves its own directory so it runs from any cwd.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "My AI coworker wrote my self-review so well that HR promoted it "
    "Friday and put me on a performance plan."
)


def main() -> int:
    # Gate: UTF-8 text of 1 to 120 characters, a single line.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"{len(LINE)} chars -> {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
