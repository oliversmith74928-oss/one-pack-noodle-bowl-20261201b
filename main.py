#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — smoky tomato-gochujang butter noodles.

Writes the complete upgraded recipe for a single pack of instant noodles
to entry.txt. Python 3 stdlib only, no network, no randomness, fully
deterministic: the same text is written on every run.
"""
import os

RECIPE = """Smoky Tomato-Gochujang Noodles.

Broth boost: 1 tbsp tomato paste, 1 tbsp gochujang, 15 g butter, 1 tsp soy, 1/2 tsp honey, 1 clove garlic, 300 ml water, seasoning.
Protein: 100 g chicken thigh, sliced thin (or halloumi).
Vegetables: 60 g mushrooms, 40 g spinach, 30 g spring onion.
Egg: 1 large egg.
Toppings: 1 tsp sesame, 1 tsp crispy garlic, chilli.

1. Melt butter on medium; fry paste and gochujang 1 min. 2. Add garlic, soy, honey, water, seasoning; boil on high. 3. Add noodles and chicken; cook 3 min on medium-high. 4. Add mushrooms, 1 min; spinach 30 sec till wilted. 5. Crack in egg, cover, 1 min on low; white set, yolk runny. 6. Bowl noodles, ladle broth over, top with spring onion, sesame, garlic, chilli.

Variations: (1) Creamy: 2 tbsp cream in with the butter. (2) Veggie: halloumi, 50 g sweetcorn, paprika.

Tips: (1) Fry paste till brick-red for depth. (2) 300 ml water only — broth stays glossy. (3) Noodles 1 min short of pack time; they finish in it.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
