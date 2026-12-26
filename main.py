"""Entry for: Kitchen Perfumery: An Inspired-by Black Opium Recipe

Writes the recipe to /output/entry.txt (within the 1000-character gate).
Falls back to ./output/entry.txt only where /output cannot be created (local runs).
"""

import os

# Original bench-note recipe (919 chars): coffee outweighs vanilla so the
# blend stays dark and bitter rather than sweet; florals/pear only lift it,
# patchouli/cedar only ground it. Ingredients sum to exactly 30.0g.
ENTRY = (
    "Midnight Roast (original, inspired by Black Opium's notes — not its formula)\n"
    "30g batch, ~20% parfum. Weigh (g): perfumer's alcohol 24.0; black coffee "
    "absolute 1.8; vanilla absolute 1.5; jasmine absolute 0.6; orange blossom "
    "absolute 0.5; pear fragrance oil 0.4; pink pepper oil 0.2; patchouli oil "
    "0.5; cedarwood oil 0.5.\n"
    "Mix: in a clean amber bottle add patchouli, cedar, vanilla, coffee; swirl. "
    "Add jasmine, orange blossom, pear, pink pepper; then alcohol. Cap, shake 1 min.\n"
    "Coffee leads vanilla 1.8:1.5, so it stays dark and bitter — a deep gourmand, "
    "not a café latte or dessert; florals/pear only lift, woods only ground.\n"
    "Macerate cool and dark 14 days, shaking daily week 1; cure 7 more days "
    "untouched, then decant/filter if cloudy.\n"
    "Patch test: one dab inside elbow, wait 24h; stop if itching/redness. Avoid "
    "eyes, broken skin; flammable, never ingest. Too sweet? +0.2g coffee, not "
    "vanilla. Too bitter? +0.1g vanilla."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
