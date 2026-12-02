"""Wok-Hei Egg Fried Rice entry for make.fun.

Writes the recipe text to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output). The entry is a single fixed recipe string.
"""

import os

ENTRY = """Wok-Hei Egg Fried Rice. Rice: 2 bowls (about 400 g) day-old jasmine rice, cold. Sauce: 1 tbsp light soy, 1 tsp dark soy, 1 tsp oyster sauce, 1/2 tsp sugar, 1 tsp sesame oil. Protein: 2 eggs, beaten; 100 g diced char siu. Veg: 80 g frozen peas and carrots. Aromatics: 3 cloves garlic, minced; 2 spring onions, sliced; 1 tbsp oil. Heat wok on high until smoking, 2 min. Oil in, egg in — scramble 30 seconds, remove. Garlic 15 seconds, char siu 1 min, rice in, press and toss 2 min until grains jump. Sauce around the edge, toss 1 min. Peas and carrots 1 min, egg back, spring onions, toss 30 seconds. Variations: swap char siu for prawns and add chilli; add a fried egg on top with crispy chilli oil. Tips: day-old cold rice only — fresh rice steams and clumps; keep the flame on high between additions — a cooled wok stews the rice and loses wok hei; sauce around the edge, not on the rice, so grains fry instead of boiling."""

LIMIT = 1000


def run() -> None:
    if not ENTRY.strip():
        raise ValueError("entry text must not be blank")
    if len(ENTRY) > LIMIT:
        raise ValueError(
            f"entry is {len(ENTRY)} chars, over the {LIMIT} char "
            f"limit — trim the recipe before submitting"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    run()
