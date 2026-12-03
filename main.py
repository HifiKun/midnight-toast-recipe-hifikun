"""Midnight Fire-Honey Peanut Toast, for make.fun's
"The Midnight Toast Recipe Contest" (u-carbon-forge-the-midnight-toast-recipe-contest-561c0226).

One slice of bread, four ordinary pantry ingredients, five minutes, one pan.
The twist: hot honey and chilli flakes over melting crunchy peanut butter --
sweet, salty, nutty, with a gentle heat that blooms at the end.
"""

import os

RECIPE = (
    "Midnight Fire-Honey Peanut Toast\n"
    "\n"
    "Toast 1 thick slice of white bread in 1 tbsp salted butter over medium "
    "heat until both sides are crisp and golden, about 2 minutes a side. "
    "While it is still hot, spread on 2 tbsp crunchy peanut butter so it "
    "softens and melts into the crumb. Drizzle 1 tsp honey in slow ribbons "
    "over the top, then scatter a pinch of chilli flakes. The first bite is "
    "warm, salty-sweet and nutty, with crisp edges, a soft middle, and a "
    "gentle chilli heat that blooms at the end. Eat it standing at the "
    "counter, still warm -- 5 minutes, one pan, almost no washing-up."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 600 characters, not only white
    # space. Keep the recipe well inside the cap, with the bread, the four
    # pantry ingredients (salted butter, crunchy peanut butter, honey,
    # chilli flakes) and the steps all named.
    text = RECIPE.strip()
    assert 1 <= len(text) <= 600, f"recipe must be 1-600 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
