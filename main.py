#!/usr/bin/env python3
"""Madam Moiselle perfume DIY recipe entry.

Writes one short DIY recipe for making an inspired-by Madam Moiselle
perfume at home to /output/entry.txt. The recipe stays inside the gate
(1-280 UTF-8 characters) and names every public note of the scent:

  top:   orange, mandarin, bergamot, orange blossom
  heart: Turkish rose, jasmine, ylang ylang, mimosa
  base:  patchouli, white musk, vanilla, vetiver, tonka, opoponax

with proportions (drops per note: 6 top, 4 heart, 3 base), a carrier
(10 ml perfumer's alcohol, 2 ml jojoba), maceration steps and safety
notes. The commercial formula is proprietary; this is an original
inspired-by recreation from the public notes.
"""

import os

RECIPE = (
    "Madam Moiselle: 10ml alcohol, 2ml jojoba. "
    "Top 6: orange, mandarin, bergamot, orange blossom. "
    "Heart 4: Turkish rose, jasmine, ylang ylang, mimosa. "
    "Base 3: patchouli, white musk, vanilla, vetiver, tonka, opoponax. "
    "Macerate 4 wks, shake weekly, filter. "
    "Patch-test; avoid eyes/flame."
)


def main() -> None:
    text = RECIPE
    assert 1 <= len(text) <= 280, f"recipe length {len(text)} out of gate range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        # Local run without a writable /output: fall back to ./out.
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Guard against a partial write: the gate reads exactly this file.
    with open(path, encoding="utf-8", newline="") as f:
        assert f.read() == text, "entry.txt does not match the recipe"
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
