#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one short DIY inspired-by recipe to /output/entry.txt.
The recipe recreates the Baccarat Rouge 540 scent at home from its
public notes: saffron and jasmine on top; amberwood and ambergris in
the heart; fir balsam, cedar, sugar cane, ambroxan and oakmoss in the
base. Original blend, not the commercial formula.
"""

import os

RECIPE = """Baccarat Rouge 540 at home \u2014 an inspired-by blend, not the commercial formula.

You need (perfumery suppliers, Etsy or Amazon): saffron threads, jasmine absolute, amberwood oil, ambergris accord, fir balsam, cedarwood oil, sugar-cane fragrance oil, ambroxan 10%, oakmoss absolute 10%, perfumer's alcohol, a 10 ml amber spray bottle and pipettes.

Build base first, in drops: fir balsam 4, cedarwood 4, ambroxan 6, oakmoss 3, sugar cane 3. Then the heart: amberwood 6, ambergris 4. Then the top: saffron infusion (3% in alcohol) 4, jasmine 6. Total 40 drops = 2 ml concentrate.

Dilute: add 8 ml perfumer's alcohol for 10 ml at 20% \u2014 EDP strength. Shake, then macerate 4 weeks in a cool, dark place, shaking daily in week 1.

Wear: 1-2 sprays on pulse points; patch-test first. Store cool and dark; use within 12 months. It is ready when the saffron sparkles first, the amberwood-ambergris heart follows, and fir balsam with cedar grounds the dry-down."""


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of /output, never the directory itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
