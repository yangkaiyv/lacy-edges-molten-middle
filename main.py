"""Lacy Edges, Molten Middle — a one-line cheeseburger recipe.

Writes the recipe (153 characters, under the 160 limit) to
/output/entry.txt, as the make.fun program/v1 harness expects.
"""

import os

RECIPE = (
    "Smash 50g beef paper-thin till lacy-edged, salt, flip once, "
    "melt American cheese in steam, stack on fat-toasted bun with "
    "pickles, onion, ketchup-mustard."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
