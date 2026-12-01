"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Writes the winning recipe (Tom Yum-Style Prawn Bowl) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Python 3.13 stdlib only. Deterministic: same bytes on every run.
"""

import os

ENTRY = """TOM YUM-STYLE PRAWN BOWL — 1 pack instant noodles, sachet kept.
Broth: 1 tbsp tom yum paste + juice of 1/2 lime + 1 tsp fish sauce + 1/2 tsp sugar.
Protein: 6 peeled prawns (80g).
Vegetables: 50g bean sprouts + 4 cherry tomatoes, halved + 1 spring onion, sliced.
Egg: 1 egg, poached 3 min in barely simmering water.
Topping: 1 tbsp crushed peanuts + coriander leaves.
Cook: boil 500ml water on high; whisk in tom yum paste, bloom 30 sec, add noodles, 3 min. Prawns and tomatoes in for the last 1 min until pink. Drain, keep 150ml broth; stir in sachet, fish sauce, sugar and lime juice off the heat. Top with sprouts, egg, spring onion, peanuts, coriander.
Variations: (1) swap prawns for 100g squid rings, cooked 1 min; (2) stir in 2 tbsp coconut milk for a creamy tom yum.
Tips: (1) lime juice goes in off the heat so its brightness survives; (2) prawns only until pink — a minute too long turns them rubbery; (3) drain well, ladle broth back slowly; serve at once so sprouts stay crisp."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
