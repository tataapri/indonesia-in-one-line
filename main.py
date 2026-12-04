#!/usr/bin/env python3
"""Indonesia in One Line — make.fun bounty entry.

Writes a single line promoting Indonesia to the world to /output/entry.txt.
Python 3.13 standard library only; no input, no network, deterministic output.
"""

import os

ENTRY = (
    "Sunrise over Mount Bromo, hot kopi tubruk in your hands, rendang smoke "
    "drifting from a Padang warung at dusk — Indonesia isn't a postcard, "
    "it's a place that feeds you, and the flight costs less than another "
    "year of waiting."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
