#!/usr/bin/env python3
"""Print a short inspired-by DIY perfume recipe and save it for grading."""

import os

# Fragrance oils in grams, grouped by the public note families.
# The amounts use 0.1 g steps so a kitchen scale can weigh them.
TOP = [("blackcurrant fragrance oil", 0.3), ("pear fragrance oil", 0.4)]
HEART = [
    ("iris fragrance oil", 0.4),
    ("jasmine fragrance oil", 0.4),
    ("orange blossom fragrance oil", 0.3),
]
BASE = [
    ("praline fragrance oil", 0.5),
    ("vanilla fragrance oil", 0.4),
    ("patchouli fragrance oil", 0.1),
    ("tonka bean fragrance oil", 0.2),
]
ALCOHOL_GRAMS = 27.0


def recipe_text() -> str:
    fragrance_grams = sum(amount for _, amount in TOP + HEART + BASE)
    total_grams = fragrance_grams + ALCOHOL_GRAMS
    assert abs(fragrance_grams - 3.0) < 1e-9
    assert abs(total_grams - 30.0) < 1e-9
    return (
        "Sweet Iris Kitchen Perfume (inspired by La Vie Est Belle's public "
        "notes, not its formula) — 30.0 g\n"
        "Use cosmetic-grade, skin-safe fragrance oils. Weigh into a clean "
        "glass bottle on a 0.1 g scale: praline 0.5 g, vanilla 0.4 g, "
        "tonka bean 0.2 g, patchouli 0.1 g; then iris 0.4 g, jasmine "
        "0.4 g, orange blossom 0.3 g; then pear 0.4 g and blackcurrant "
        "0.3 g. Add 27.0 g perfumer's alcohol, cap, label with the date, "
        "and shake 30 seconds. Macerate 14 days in a dark cupboard away "
        "from heat and flame, shaking gently once a day for the first "
        "week, then rest 2 days before pouring into a spray bottle. "
        "Bright pear and blackcurrant soften into powdery iris, white "
        "flowers and warm praline-vanilla.\n"
        "Patch test first: dab a little on your inner elbow, wait 24 hours, "
        "and do not use it if irritation appears."
    )


def main() -> None:
    text = recipe_text()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        pass
    print(text)


if __name__ == "__main__":
    main()
