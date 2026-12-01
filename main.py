"""Placard from 3026 entry.

A museum wall card from the year 3026 for a 2026 bag of bags:
a polyethylene shopping bag recovered from beneath the kitchen
sink, holding forty-one thinner bags saved for carrying groceries,
lining bins, or scooping up after the dog, and none of them ever
used for any of those things.
"""

import os

ENTRY = "Recovered from beneath the kitchen sink, this polyethylene bag contains forty-one thinner bags, each saved for carrying groceries, lining bins, or scooping up after the dog, and none of them ever used for any of those things."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
