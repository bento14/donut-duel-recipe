#!/usr/bin/env python3
"""Donut Duel: Recipes Go Head to Head (make.fun entry).

Writes one complete, beginner-cookable donut recipe to /output/entry.txt:
exact ingredient amounts, a step-by-step method with times and
temperatures, and a precise glaze. Before writing, the program proves the
text would pass the competition's own gate (1 to 1000 characters, valid
UTF-8, not only whitespace) and dies loudly instead of shipping a text
that would fail.

The recipe is a classic yeast-raised ring donut, written for a first
timer: every amount in grams and cups, every temperature in Celsius and
Fahrenheit, and every judgement call ("until doubled", "until puffy",
"use a thermometer") spelled out so nothing is left to guess. Ratios
checked against standard enriched dough: 500 g flour, 240 ml milk plus
2 eggs (~68% hydration), 60 g butter (12%), 60 g sugar (12%), 7 g yeast
(1.4%), 8 g salt (1.6%); fry at 175 C / 350 F, 60-90 seconds a side.
"""

import os
import sys

ENTRY = """Classic Glazed Ring Donuts \u2014 makes 12

DOUGH
500 g bread flour (3 3/4 cups)
7 g instant yeast (2 1/4 tsp)
60 g sugar (1/4 cup + 1 tbsp)
8 g fine salt (1 1/2 tsp)
240 ml whole milk, warmed to 43\u00b0C (110\u00b0F)
2 large eggs, room temperature
60 g unsalted butter, melted and cooled
1 tsp vanilla extract

METHOD
1. Whisk flour, yeast, sugar and salt together. Add milk, eggs, butter and vanilla; stir, then knead 8 minutes until smooth and elastic.
2. Cover and rise 1 hour in a warm place until doubled.
3. Roll dough 1.5 cm thick on a floured surface. Cut 12 rings with an 8 cm cutter and a 3 cm hole cutter; re-roll scraps once.
4. Cover and rise 30 minutes until puffy.
5. Heat 5 cm of oil in a deep pot to 175\u00b0C (350\u00b0F); use a thermometer. Fry 3 at a time, 60\u201390 seconds per side, until deep golden. Drain on a rack 2 minutes.

GLAZE
Whisk 150 g powdered sugar, 3 tbsp milk and 1/2 tsp vanilla until smooth. Dip the top of each warm donut, then let set 10 minutes. Best eaten the same day."""


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 1000):
        print(f"gate fail: entry is {len(text)} chars, must be 1-1000",
              file=sys.stderr)
        sys.exit(1)
    if not text.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        sys.exit(1)
    text.encode("utf-8")  # raises if not valid UTF-8
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars, "
          f"{len(text.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
