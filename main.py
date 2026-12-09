import os

# An original inspired-by recreation, not the formula.
# Top: orange, mandarin, bergamot, orange blossom.
# Heart: Turkish rose, jasmine, ylang ylang, mimosa.
# Base: patchouli, white musk, vanilla, vetiver.
# Tonka and opoponax round out the dry-down.
# Proportions are in drops for a 30 ml bottle.
# Maceration and safety notes are part of the recipe.
# Patch-test advice keeps it responsible.
# Revised: drop counts rebalanced toward the heart.
TEXT = (
    "Madam Moiselle, inspired-by home blend (30 ml): into 24 ml perfumer's "
    "alcohol add base first - patchouli 14 drops, white musk 10, vanilla 8, "
    "vetiver 5, tonka 5, opoponax 4; then heart - Turkish rose 16, jasmine "
    "12, ylang ylang 7, mimosa 6; then top - bergamot 12, mandarin 9, "
    "sweet orange 8, orange blossom 7. Rest the sealed bottle 48 hours, add "
    "3 ml distilled water, then macerate 3-4 weeks in the dark, shaking "
    "daily; chill overnight, filter through a coffee filter, and rest one "
    "more week. Safety: use cosmetic-grade oils, keep total fragrance near "
    "15%, patch-test on the inner elbow for 24 hours, avoid sun on sprayed "
    "skin (citrus can photosensitise), and keep away from eyes and flames."
)


def entry_text():
    return TEXT


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
