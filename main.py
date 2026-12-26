"""Write the one-line pancake recipe the bounty asks for."""

import os

RECIPE = (
    "Whisk 150g flour, 1 tsp baking powder, ½ tsp soda, salt; fold in "
    "180ml buttermilk, 1 egg, 20g melted butter, keep lumpy, rest "
    "10 minutes, fry medium-low till bubbles stay open, flip once, "
    "1 min more."
)


def emit() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    emit()
