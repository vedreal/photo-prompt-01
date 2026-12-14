# The Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/vedreal/photo-prompt-01/rank.svg)](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/vedreal/photo-prompt-01/reward.svg)](https://make.fun/c/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

One reusable fill-in prompt formula plus one filled example that turns
any small product into a studio-quality e-commerce photo, written by
`main.py` to `/output/entry.txt` (under 120 words, within the
1-780 character gate).

Design: only `[PRODUCT]` and `[COLOR/MATERIAL]` are swapped. Every
photographic decision a seller would otherwise guess at is pre-filled
with a shootable default and labelled: angle (three-quarter, 30°
above), lens (85mm, f/8), lighting (large softbox upper-left, white
fill card right, soft shadow), background (seamless pure white, as
marketplaces require), style (clean premium minimal, true colour),
plus the decisions formulas usually forget: square 1:1 framing at 85%
fill, label facing camera and legible, and negatives (no hands, props,
added text or extra objects). The filled example, an amber glass serum
dropper bottle, resolves every slot into a scene that could be shot
as written, including the hard cases of glass and a printed label.

Six candidate formulas were drafted and scored against the published
rubric (format, locked decisions, reusability, shootable example,
paste-readiness) before choosing this one; the full scoring is in the
`main.py` docstring. Empty-slot, lifestyle, camera-spec,
brand-colour and two-in-one variants all scored lower, mainly on
locking decisions and on one-or-two-swap reusability.
