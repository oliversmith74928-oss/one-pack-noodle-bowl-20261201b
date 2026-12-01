#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — miso-butter chilli-crisp noodles.

Writes the complete upgraded recipe for a single pack of instant noodles
to entry.txt. Python 3 stdlib only, no network, no randomness, fully
deterministic: the same text is written on every run.
"""
import os

RECIPE = """Miso-Butter Chilli-Crisp Noodles — one pack.

Broth boost: 1 tsp white miso, 1 tsp soy, 1 tsp rice vinegar, 1/2 tsp sugar, 1 tsp sesame oil, 300 ml water, plus seasoning.
Protein: 80 g pork belly (or 100 g firm tofu).
Vegetables: 60 g cabbage, 40 g spring onion, 30 g carrot.
Egg: 1 large egg.
Toppings: 1 tbsp chilli crisp, 1 tsp sesame, 1 tsp butter.

1. Boil 300 ml water on high; whisk in miso, soy, vinegar, sugar, seasoning. 2. Add noodles and pork; cook 3 min on medium-high. 3. Add cabbage and carrot; cook 1 min. 4. Crack in the egg, cover, 1 min on low till white sets, yolk runny. 5. Bowl noodles, pour over broth, top with spring onion, chilli crisp, sesame, butter; rest 1 min.

Variations: (1) Sesame-peanut: peanut butter for miso, lime juice. (2) Green garden: tofu for pork, 50 g peas, spinach.

Tips: (1) Only 300 ml water keeps broth rich. (2) Cook noodles 1 min short of pack time; they finish in the broth. (3) Toppings last, eat at once, so nothing goes soggy.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
