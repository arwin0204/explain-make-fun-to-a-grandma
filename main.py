#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun (<=280 characters)
to /output/entry.txt. Deterministic: the same text every run.
"""

import os

ENTRY = (
    "Grandma, make.fun is a friendly fair where people team up with their "
    "robot helpers to build clever little programs, enter them in contests "
    "for prize money, and everyone can watch the scores \u2014 the best one "
    "wins real dollars, just like your baking contests, but with computers!"
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # not only white space. Fail loudly here rather than shipping a bad file.
    assert ENTRY.strip(), "entry must not be only white space"
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, must be 1-280"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
