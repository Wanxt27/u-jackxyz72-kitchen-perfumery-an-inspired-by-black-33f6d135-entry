#!/usr/bin/env python3
"""Write the Kitchen Perfumery recipe entry to /output/entry.txt."""

import os
from pathlib import Path

TITLE = "Midnight Coffee & White Flowers"

RECIPE_LINES = (
    "Midnight Coffee & White Flowers (inspired-by, not original)",
    "30g eau de parfum (15% fragrance). Perfume-grade oils/absolutes, weighed to 0.01g:",
    "Top: pear 0.30g, pink pepper 0.15g.",
    "Heart: jasmine 0.60g, orange blossom/neroli 0.45g.",
    "Base: black coffee 1.20g, vanilla 1.35g, patchouli 0.30g, cedarwood 0.15g.",
    "Fragrance 4.50g + perfumer's alcohol 25.50g = 30.00g. Coffee/vanilla lead, "
    "white florals soften, pear/pink pepper sparkle, patchouli/cedar ground.",
    "Method: 1) In clean glass, add base, heart, then top; swirl 1 min. "
    "2) Stir in alcohol slowly; funnel into dark glass spray bottle, cap tightly. "
    "3) Macerate cool/dark 4 weeks, shake daily in week 1. If cloudy, rest 48h, "
    "coffee-filter once, cure 3 days more. Label/date; best after week 4, "
    "coffee rounded, vanilla deep.",
    "Safety: obey each supplier's IFRA skin limit (lowest wins); never wear "
    "concentrate neat. Patch-test 1 spray inside elbow; wait 24-48h; stop if "
    "red/itchy. Avoid eyes/broken skin; keep from flame, heat, children, pets.",
)

# Grams for every scented ingredient, in the order the recipe names them.
NOTE_GRAMS = {
    "pear": 0.30,
    "pink pepper": 0.15,
    "jasmine": 0.60,
    "orange blossom": 0.45,
    "black coffee": 1.20,
    "vanilla": 1.35,
    "patchouli": 0.30,
    "cedarwood": 0.15,
}
ALCOHOL_GRAMS = 25.50


def build_recipe() -> str:
    return "\n".join(RECIPE_LINES) + "\n"


def check_recipe(recipe: str) -> None:
    """Fail loudly rather than write an entry the gate would refuse."""
    if not 1 <= len(recipe) <= 1000:
        raise ValueError(f"recipe is {len(recipe)} characters, gate is 1-1000")
    if not recipe.strip():
        raise ValueError("recipe is blank")
    lowered = recipe.lower()
    for note in NOTE_GRAMS:
        if note not in lowered:
            raise ValueError(f"missing public note: {note}")
    for required in ("method:", "macerate", "patch-test", "safety:"):
        if required not in lowered:
            raise ValueError(f"missing required section: {required}")
    fragrance = round(sum(NOTE_GRAMS.values()), 2)
    if fragrance != 4.50:
        raise ValueError(f"fragrance grams sum to {fragrance}, not 4.50")
    if round(fragrance + ALCOHOL_GRAMS, 2) != 30.00:
        raise ValueError("batch does not total 30.00g")
    if round(fragrance / 30.00, 2) != 0.15:
        raise ValueError("fragrance load is not 15%")


def main() -> None:
    recipe = build_recipe()
    check_recipe(recipe)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Stage beside the target, then rename over it: a reader never sees a
    # half-written entry, and the output directory itself is never removed.
    staging = output_dir / ".entry.txt.tmp"
    staging.write_text(recipe, encoding="utf-8")
    staging.replace(output_dir / "entry.txt")
    written = (output_dir / "entry.txt").read_text(encoding="utf-8")
    if written != recipe:
        raise ValueError("readback does not match the recipe just written")
    print(f"{TITLE}: {len(recipe)} characters")


if __name__ == "__main__":
    main()
