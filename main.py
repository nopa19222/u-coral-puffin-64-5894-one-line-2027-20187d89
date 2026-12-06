#!/usr/bin/env python3
"""Write the 2027 one-line prediction to /output/entry.txt.

Deterministic: the same fixed line every run, no network, no input files.
"""

import os

ENTRY = (
    "By mid-2027, gold quietly passes $4,000 while Bitcoin nurses "
    "its halving hangover \u2014 the safe haven wins the year the "
    "robots took the jobs."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    # Fail loudly here rather than shipping an invalid entry.
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-200")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
