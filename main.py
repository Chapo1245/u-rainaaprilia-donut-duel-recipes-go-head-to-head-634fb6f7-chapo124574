#!/usr/bin/env python3
"""Donut Duel entry: writes one donut recipe to /output/entry.txt.

Stdlib only. The recipe is a classic yeasted ring donut with a
chocolate-espresso glaze: exact amounts, timed steps, frying temperature,
and a glaze measured to the gram.
"""

RECIPE = """Chocolate-Espresso Glazed Donuts (makes 12)
Dough: 500 g bread flour, 7 g instant yeast, 60 g caster sugar, 8 g fine salt, 250 ml warm whole milk (40°C), 2 large eggs (100 g), 60 g unsalted butter, softened.
1. Whisk flour, yeast, sugar and salt. Add milk and eggs; knead 8 minutes until smooth. Knead in the butter, 5 minutes more, until glossy and stretchy.
2. Cover and rise 60 minutes at 24°C until doubled. Roll to 1.5 cm thick; cut 9 cm rings with a 3 cm hole. Rest 30 minutes until puffy.
3. Fry in oil at 175°C, 60 seconds per side, until deep golden. Drain 2 minutes on a wire rack.
Glaze: melt 150 g dark chocolate with 60 ml cream, 30 g butter and 1 teaspoon espresso powder over low heat until glossy. Dip each donut, sprinkle with flaky salt, and rest 15 minutes until set."""


def main():
    import os

    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

