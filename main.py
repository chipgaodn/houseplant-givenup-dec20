#!/usr/bin/env python3
"""Write the houseplant's one line to /output/entry.txt."""

import os

LINE = "I used to perk up at your footsteps, hoping for water; now I hear the ice maker and feel absolutely nothing."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
