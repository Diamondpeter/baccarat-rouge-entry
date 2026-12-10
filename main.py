"""Baccarat Rouge 540-inspired home recipe entry.

Writes one DIY recipe, built from the public note list, to
/output/entry.txt. Original inspired-by blend, not the commercial formula.
"""

import os

RECIPE = (
    "Ruby Amber: an original Baccarat Rouge 540-inspired blend, not a clone. "
    "From a perfumery/aroma-chemical supplier get the materials below, "
    "perfumer's alcohol, pipettes, a beaker and a 30 ml spray bottle. "
    "Make 30 ml at 18%: 5.4 ml concentrate — ambroxan 20% solution 1.2 ml, "
    "amberwood 1.0, sugar-cane accord (10% ethyl maltol) 0.7, jasmine "
    "absolute 0.6, ambergris accord 0.6, cedarwood 0.5, saffron accord 0.3, "
    "fir balsam 0.3, oakmoss 10% dilution 0.2. Order: warm ambroxan, "
    "amberwood, ambergris, fir, cedar and oakmoss first, stir in sugar, "
    "then jasmine, saffron last for sparkle: saffron-jasmine top, amber "
    "heart, sweet woody-musky base. Add 24.6 ml perfumer's alcohol, cap, "
    "shake. Macerate 3-4 weeks cool/dark, shaking daily week one; settled "
    "when alcohol bite fades and amber smells smooth on a blotter. Wear 2 "
    "sprays on pulse points; store upright, away from heat/light. "
    "Patch-test, obey supplier IFRA limits, ventilate; alcohol is flammable "
    "— keep from flames/eyes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
