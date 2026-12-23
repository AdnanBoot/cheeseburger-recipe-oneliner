#!/usr/bin/env python3
"""One-Line Cheeseburger Recipe.

Writes a single-line McDonald's-style cheeseburger recipe
(1-160 characters) to /output/entry.txt and prints it.
Standard library only.
"""

import os

LINE = (
    "Toast a sesame bun, smash a 100g beef patty, melt American cheese "
    "on top, add pickles, diced onion, ketchup and mustard, stack it, "
    "then blame your diet."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
