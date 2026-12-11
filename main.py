#!/usr/bin/env python3
"""Donut Duel entry: writes one classic glazed yeast donut recipe to /output/entry.txt."""
import os

RECIPE = """Classic Glazed Yeast Donuts

Dough: 320 g bread flour, 7 g instant yeast, 50 g caster sugar, 6 g fine salt, 180 ml warm whole milk (40°C), 1 large egg, 40 g soft unsalted butter.
Glaze: 120 g icing sugar, 30 ml whole milk, 5 ml vanilla extract, pinch of salt.

1. Whisk flour, yeast, sugar and salt. Add milk and egg; knead 8 minutes until smooth, then knead in the butter until glossy.
2. Cover and rise 60 minutes until doubled.
3. Roll 1.5 cm thick; cut 8 cm rings with a 2.5 cm hole. Rise 30 minutes until puffy.
4. Fry in oil at 175°C, 60–75 seconds a side, until the rings puff and turn deep gold.
5. Drain 1 minute. Whisk the glaze until it ribbons; dip each warm ring and let the glaze drip and set to a glassy shine.

Serve still faintly warm: pillowy rings that smell of butter and vanilla, crackling softly under the glaze."""

def main():
    # Gate self-check: entry must be 1-1000 characters of UTF-8 text.
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
