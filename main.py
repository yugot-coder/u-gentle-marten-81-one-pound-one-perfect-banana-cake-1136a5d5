#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes the recipe to /output/entry.txt (or ./output/entry.txt when
run locally). Standard library only.
"""
import os

ENTRY = """ONE-POUND BANANA CAKE
1 lb (454 g) each: plain flour, butter, sugar, eggs (8 large), very ripe bananas (3-4, black-spotted); plus 1 tsp bicarb, 1/2 tsp salt.
Heat oven 175C/350F. Grease and line a 23x13 cm loaf tin.
1. Whisk flour, bicarb, salt.
2. Beat butter and sugar 3-4 min until pale.
3. Add eggs one at a time, then mashed bananas.
4. Fold in flour in two goes, just until no streaks show.
5. Bake 60-70 min until deep gold and a skewer comes out clean; foil at 45 min if darkening. Cool 10 min in tin, then on a rack.
Soft, buttery, moist crumb; crisp caramelised edges; the kitchen smells of banana.
VARIATIONS: (1) Choc-chip: fold in 100 g dark chocolate chips. (2) Walnut streusel: 50 g chopped walnuts + 2 tbsp brown sugar scattered on top before baking.
TIPS: (1) Moist crumb: skins nearly black - ripe sugars keep it tender. (2) Even rise: cream butter and sugar until truly pale; trapped air lifts it. (3) Banana flavour: mash with a fork, leaving lumps for bursts of banana."""

def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} characters")

if __name__ == "__main__":
    main()
