import os

RECIPE = """SOUR-CREAM OLD-FASHIONED DONUTS WITH MAPLE-CIDER GLAZE (makes 10)
Dough: 420g plain flour, 10g baking powder, 3g fine salt, 1g nutmeg, 150g caster sugar, 60g melted butter, 2 egg yolks, 240g full-fat sour cream, 5ml vanilla.
Glaze: 240g icing sugar, 45ml reduced apple cider (simmer 180ml to 45ml), 15ml maple syrup, pinch salt.
1. Whisk flour, baking powder, salt, nutmeg. Whisk sugar, butter, yolks, sour cream, vanilla; fold dry in until just combined. Chill 1 hour (sticky dough firms; do not add flour).
2. Roll on floured surface to 1.5cm thick. Cut 8cm rounds, 3cm holes. Rest 10 min.
3. Heat 5cm neutral oil to 175C/350F. Fry 3 at a time, 90 seconds per side, until deep golden and cracked on top; oil back to 175C between batches. Drain on a rack 2 min; fry holes 45 seconds total.
4. Whisk glaze to a thick ribbon that coats a spoon. Dip warm donuts both sides; let excess drip. Set 10 min. Eat within 4 hours: crisp ridges, tender tangy crumb, glaze in every crack."""


def main():
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
