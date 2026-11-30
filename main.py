#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes the complete recipe deterministically to /output/entry.txt.
Python 3.13 standard library only. No clock, no randomness, no network.
"""

import os

RECIPE = """Donut Duel: 1 kg High-Protein Recipe

Dough: 1 kg high-protein flour, 15 g instant yeast, 120 g sugar, 15 g salt, 2 large eggs (100 g), 400 ml warm milk, 80 g butter, melted and cooled.
1. Mix flour, yeast, sugar and salt. Add eggs and milk; knead 10-12 min to windowpane. Rest 10 min if the dough feels tight.
2. Work in the butter until absorbed. Cover; proof 45-60 min at 28-30 °C until doubled.
3. Roll 1.5 cm thick, cut rings, proof 30-45 min until puffy; a light finger dent springs back slowly.
4. Fry at 170-175 °C, 60-90 s a side, until golden. Drain 30 s on a rack. Makes 20-24 donuts.
Toppings: Vanilla glaze - whisk 150 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip while warm. Cinnamon sugar - toss warm donuts in 100 g sugar + 2 tsp cinnamon.
Tips: Fry with a thermometer: below 170 °C turns greasy, above 175 °C stays raw inside. Never over-proof shaped donuts; fry when the dent springs back slowly. Drain on a rack, not paper, and glaze while just warm."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
