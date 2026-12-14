"""Product Photo Prompt Formula entry.

Candidate formulas scored in writing against the published rubric
(1 format template+example, 2 every photographic decision locked,
3 reusable in 1-2 swaps, 4 shootable filled example, 5 paste-ready;
each /5, criteria in the judge's order of importance):

C1 Empty slots: "[product] on [background], [lighting], [angle],
   [lens], [style]" + red bottle example.
   3+2+2+3+3=13. Names the decisions but locks none of them, so the
   seller still guesses every value and rewrites five slots per product.
C2 Lifestyle scene: product in a setting with props, golden-hour
   window light, 35mm. 3+3+1+4+3=14. Pretty, but not a studio catalog
   shot, and setting/props must be reinvented for every product.
C3 Camera-spec sheet: ISO, shutter, white balance, tripod, RAW.
   4+4+3+3+2=16. Precise for a photographer, but image tools largely
   ignore exposure metadata, and framing/label/negatives go missing.
C4 Brand-colour editorial: coloured backdrop, hard shadow, props.
   4+4+2+4+3=17. Striking for one brand, but the backdrop clashes
   with some product colours and marketplaces want pure white.
C5 Hero + lifestyle two-in-one. 3+3+2+2+2=12. Splits the word budget;
   neither formula ends up complete.
C6 Default-locked (chosen): only [PRODUCT] and [COLOR/MATERIAL] are
   swapped; angle, lens, lighting, background, style, framing, label
   handling and negatives are pre-filled with shootable defaults, and
   the serum-bottle example resolves every slot.
   5+5+5+5+4=24. Loses one paste-ready point only because the slot
   labels read slightly formal, which is the price of making each
   locked decision checkable at a glance.
"""

import os

ENTRY = (
    "FORMULA (swap only [ ]): Photorealistic studio e-commerce photo of "
    "[PRODUCT], [COLOR/MATERIAL], centered, filling 85% of square 1:1 "
    "frame, label (if any) facing camera, legible, undistorted. Angle: "
    "three-quarter, 30° above. Lens: 85mm, f/8, tack-sharp. Lighting: "
    "large softbox upper-left, fill card right, even exposure, soft "
    "shadow beneath. Background: seamless pure white. Style: clean "
    "premium minimal, true color; no hands, props, text or extra "
    "objects.\n"
    "EXAMPLE: Photorealistic studio photo of amber glass serum dropper "
    "bottle, cream label facing camera, centered, filling 85% of square "
    "frame, three-quarter 30° above, 85mm f/8, softbox upper-left, fill "
    "card right, seamless pure-white background, soft shadow beneath, "
    "clean premium minimal style; no hands or props."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
