"""One-pack instant-noodle upgrade recipe writer.

Writes a single complete upgraded recipe for one pack of Indomie
Kuah Soto to /output/entry.txt. Deterministic: the recipe is a fixed
literal, no randomness, no network, no model calls.
"""

import os

RECIPE = """One-pack Indomie Soto, lime-sambal upgrade

Base: 1 pack Indomie Kuah Soto, 400 ml water.
Broth: 1 tsp sambal oelek, 1 tbsp kecap manis, 1/2 lime, juiced.
Protein: 60 g shredded ayam goreng. Veg: 40 g bean sprouts, 2 spring onions.
Egg: 1 egg, jammy (6.5 min). Toppings: 1 tbsp bawang goreng, 1 lime wedge.

Cook (12 min):
1. High heat: boil water; egg 6.5 min, ice bath, peel, halve.
2. Same pot, high heat: noodles 2 min 30 sec; drain, keep 60 ml noodle water.
3. Medium heat: 350 ml water + seasoning + sambal + kecap; simmer 1 min, add noodle water.
4. Bowl: noodles, broth, chicken, sprouts, onion, egg, bawang goreng, lime. Eat now.

Variations: Tom-yum — swap kecap for lime juice + fish sauce + lime leaves. Dry — skip broth; toss noodles with seasoning, kecap, sambal, margarine.

Tips: Undercook noodles 30 sec — hot broth finishes them springy, not soggy. Starchy noodle water thickens broth: richness, no extra salt. Lime and bawang goreng last: acid stays bright, shallots stay crisp."""


def main():
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
