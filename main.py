"""Madam Moiselle perfume, recreated at home.

Writes a short DIY recipe for an 'inspired by' Madam Moiselle perfume
to /output/entry.txt: the public scent notes, proportions, maceration
steps and safety notes, in 274 characters.

The output is fully deterministic: the recipe is a fixed string, so
every run writes byte-identical text with no randomness, clock or
network dependence.
"""

import os

RECIPE = (
    "Recreate Madam Moiselle: stir 3ml oils in 15ml perfumer's alcohol "
    "\u2014 top orange, mandarin, bergamot, orange blossom; heart Turkish "
    "rose, jasmine, ylang ylang, mimosa; base patchouli, white musk, "
    "vanilla, vetiver, tonka, opoponax. Rest 3 weeks, filter. "
    "Patch-test; never neat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()
