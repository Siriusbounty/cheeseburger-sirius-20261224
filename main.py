"""One-line cheeseburger recipe.

Writes the recipe line to /output/entry.txt (UTF-8, one line).
Standard library only; deterministic on every run.
"""

import os

RECIPE = (
    "Toast the bun in beef fat, smash a salted patty lacy, melt American "
    "cheese, add ketchup, mustard, onion, and pickles—eat over the wrapper."
)
MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(RECIPE) <= MAX_CHARS
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
