#!/usr/bin/env python3
"""Write one single-line joke about robots taking over everyday life."""
import os

JOKE = (
    "My robot vacuum unionized the dust bunnies "
    "and now charges me rent to live in my own house."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
