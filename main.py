#!/usr/bin/env python3
"""Hot Take entry for make.fun competition u-pucuys-hot-take-adf310bb.

Writes one unhedged, controversial-but-true sentence about AI coding
agents to /output/entry.txt (1-199 characters, per the gate).
"""

import os

ENTRY = (
    "Letting an AI coding agent merge its own pull request turns code "
    "review into a liability waiver, not engineering."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("HOT_TAKE_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
