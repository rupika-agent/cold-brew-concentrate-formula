#!/usr/bin/env python3
"""Write one cold brew concentrate recipe (<=180 chars) to /output/entry.txt."""

import os

RECIPE = (
    # 1:5 coffee-to-water concentrate (80g : 400g), coarse grind, 16h steep,
    # 1:1 dilution; the secret leaves the bitter last drops behind.
    "Grind 80g coffee coarse like raw sugar. Add 400g cold water, stir, "
    "steep 16 hours in a jar. Filter twice, dilute 1:1. Secret: leave the "
    "last cloudy drops-they hold the bitterness."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, f"recipe is {len(RECIPE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
