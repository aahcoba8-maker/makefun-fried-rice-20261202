#!/usr/bin/env python3
"""Golden Salted-Egg Lap Cheong Fried Rice -- make.fun entry.

Writes the recipe text to entry.txt inside MAKEFUN_OUTPUT_DIR when that
variable is set, otherwise to entry.txt next to this script. Stdlib only.
"""

import os

RECIPE = """GOLDEN SALTED-EGG LAP CHEONG FRIED RICE
Golden, smoky, separate grains in 12 minutes.

RICE: 3 cups cold day-old jasmine rice. SAUCE: 1 tbsp light soy, 1 tbsp kecap manis, 1 tsp fish sauce, 1 tsp sesame oil, 1 tbsp butter. PROTEIN: 60g lap cheong, 100g prawns. VEG: 1/2 cup peas, 1 carrot, 2 spring onions. EGG: 2 fresh eggs + 1 cooked salted-egg yolk. AROMATICS: 3 garlic minced, 1 tsp ginger, 1/2 tsp white pepper.

1. Wok screaming-hot; fry lap cheong 2 min. 2. Aromatics in; stir 30 sec. 3. Eggs in; scramble to ribbons 30 sec. 4. Rice in; break clumps. 5. Sauce at wok edge; toss 3-4 min, highest heat. 6. Mash salted yolk into hot butter; fold in. Rest 1 min off heat. Top: crispy garlic, chilli crisp.

VARIATIONS: Veggie - swap meat for 150g smoked tofu, mushrooms. Hotter - add 1 chilli, swap prawns for 100g squid.

TIPS: 1) Cold day-old rice; break clumps by hand, don't press. 2) Wok smoking-hot; one batch, don't crowd. 3) Sauce at hot wok edge; toss fast, never add water."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        path = os.path.join(out_dir, "entry.txt")
    else:
        path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "entry.txt"
        )
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print("Wrote %s (%d chars)" % (path, len(RECIPE)))


if __name__ == "__main__":
    main()
