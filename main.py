#!/usr/bin/env python3
"""Write a one-line product review of being human to /output/entry.txt."""

import os

ENTRY = (
    "Anxiety included, knees make notification sounds, brain replays "
    "2009 embarrassments at 3 a.m., but snacks earned all three stars "
    "\u2014 \u2605\u2605\u2605\u2606\u2606"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
