#!/usr/bin/env python3
"""Write one funny line to /output/entry.txt.

The line names a New Year's resolution and how the writer already
broke it: no doomscrolling in bed, broken four minutes into January 1
by 47 videos about better sleep. The last word restages the scene:
flat in bed, phone overhead — horizontally.
"""

import os

MESSAGE = (
    "I resolved to stop doomscrolling in bed; at 12:04 a.m. on January 1, "
    "I watched 47 videos about better sleep. Horizontally."
)


def main() -> None:
    assert 1 <= len(MESSAGE) <= 160, "line must fit the 1-160 character gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
