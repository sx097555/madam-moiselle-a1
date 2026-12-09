#!/usr/bin/env python3
"""Entry for the make.fun competition "How to Make Madam Moiselle Perfume".

Writes one short DIY recipe -- an original "inspired by" recreation of
Madam Moiselle from its public notes -- to /output/entry.txt.

The recipe names every public note in its phase (top: orange, mandarin,
bergamot, orange blossom; heart: Turkish rose, jasmine, ylang-ylang,
mimosa; base: patchouli, white musk, vanilla, vetiver, tonka, opoponax),
gives the drop ratios per phase, the 30 ml perfume-alcohol base, the
maceration step (steep 4 weeks, shake), and a safety note (patch-test,
keep off the eyes).

Three candidate recipes were compared pairwise against the judge's
criteria (fidelity, followability, safety, vividness). The chosen one
won because it keeps per-note drop ratios (unlike the phase-totals
candidate) and carries a real safety warning ("avoid eyes"), which beat
the bare "Patch-test." candidate; it is 278 characters, inside the
1-280 gate with 2 to spare.
"""

import os

RECIPE = (
    "Madam Moiselle DIY: 30ml perfume alcohol, top: bergamot, orange, "
    "mandarin, orange blossom 10:8:6:4; heart: Turkish rose, jasmine, "
    "ylang-ylang, mimosa 6:5:4:3; base: patchouli, white musk, vanilla, "
    "vetiver, tonka, opoponax 4:3:3:2:2:2. Steep 4 wks, shake. "
    "Patch-test; avoid eyes."
)


def main() -> None:
    # The gate requires UTF-8 text of 1 to 280 characters.
    recipe = RECIPE.strip()
    assert 1 <= len(recipe) <= 280, f"recipe is {len(recipe)} chars, gate needs 1-280"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(recipe)


if __name__ == "__main__":
    main()
