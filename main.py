"""TwoAmCheesyEggRamen: writes the entry recipe to /output/entry.txt.

A three-ingredient 2 AM snack recipe for the make.fun contest
"The 2 AM Three-Ingredient Snack Recipe Contest". Standard library only.
"""

import os
import shutil

ENTRY = """Cheesy Egg Ramen — the 2 AM classic

Ingredients (exactly three):
1. 1 pack instant ramen, seasoning packet included
2. 1 egg
3. 1 slice American cheese

Steps:
1. Boil the noodles in just enough water to cover, 2 minutes. Stir in the seasoning.
2. Crack the egg straight into the pot, cover, and cook 1 minute more — white set, yolk still runny.
3. Kill the heat, lay the cheese on top, lid back on for 30 seconds until it melts into a glossy blanket.

Eat from the pot. Salty, creamy, slurpy, with a jammy yolk to break over every bite — five minutes, one pot, zero regrets."""


def main() -> None:
    """Write the recipe text to the output directory's entry.txt."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear the contents only; the output directory itself may be a mount point.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
