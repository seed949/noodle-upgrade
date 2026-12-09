#!/usr/bin/env python3
"""Write one line: one genius upgrade for a pack of instant noodles.

Toss the drained noodles with a knob of butter, a snowfall of parmesan
and cracked black pepper — the packet seasoning turns into a cacio e
pepe sauce. One real upgrade, pantry ingredients, appetising.
"""
import os

ENTRY = "Toss the drained noodles with a knob of butter, a snowfall of parmesan and cracked black pepper — the packet seasoning turns into a cacio e pepe sauce."

# The entry is one line, exactly 151 characters, with no trailing newline.
# One real upgrade (butter + parmesan + black pepper becomes cacio e pepe
# sauce), appetising, ingredients found in any kitchen.
# Gate (kit competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 180 characters, not only white space.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
