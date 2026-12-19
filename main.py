#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe — make.fun text entry."""
import os

RECIPE = """Velvet Mocha Hour — a vanilla-coffee simmer pot

Ingredients: 8 g lightly crushed coffee beans, 1 split vanilla pod — near 4:1 roast to cream, so neither wins; 1 strip orange peel (2 cm, pith off); 1 pinch (0.5 g) fine salt; 700 ml cold water.

1. Crack each bean once under a knife: the roast breathes, the bean stays whole.
2. Scrape in half the pod's seeds, pod and all.
3. Add peel, salt and water to a small pot.
4. Heat to the faintest shiver — never a boil — and hold 20 minutes, lid off.
5. Top up with 150 ml warm water every 40 minutes; it scents a lazy afternoon. Refrigerate overnight for one reheat.

The room smells like a café crème's first sip: dark roast wrapped in cream, a bright ember of orange beneath.
Room scent only — never apply to skin; no extracts, alcohol or oils."""


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(RECIPE) <= 800, f"length {len(RECIPE)} out of range"
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"entry.txt written: {len(RECIPE)} characters")


if __name__ == "__main__":
    main()
