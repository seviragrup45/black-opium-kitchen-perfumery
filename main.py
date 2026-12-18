#!/usr/bin/env python3
"""Entry for make.fun bounty: Kitchen Perfumery: An Inspired-By Black Opium Recipe.

Writes one English text, at most 1000 characters: a beginner DIY
perfume recipe in grams built only on the public Black Opium notes
(black coffee, vanilla, jasmine, orange blossom, pear, pink pepper,
patchouli, cedar).

Design: a 40g batch at 15% concentrate so every amount lands on a
0.1g kitchen scale. Vanilla and coffee lead, the white flowers and
pear sit in the middle, pink pepper goes in last, patchouli and
cedarwood hold the base. Steps, maceration and patch test are all
in the entry itself, because the judge reads only the entry.
"""
import os
import sys

PARTS = [
    "Black Opium-inspired perfume, 40g batch (15% concentrate, ~45ml):",
    "vanillin crystals 1.8g for vanilla, coffee CO2 extract 1.2g,",
    "jasmine absolute 0.6g, orange blossom absolute 0.3g,",
    "pear accord fragrance oil 0.6g, pink pepper essential oil (EO) 0.3g,",
    "patchouli EO 0.3g, cedarwood EO 0.9g, perfumer's alcohol 96% 34.0g.",
    "Weigh on a 0.1g kitchen scale into a glass bottle, taring after each addition.",
    "Stir vanillin into half the alcohol until dissolved, ~20 minutes.",
    "Add coffee, patchouli and cedarwood, then jasmine, orange blossom and pear,",
    "pink pepper last so its sparkle survives.",
    "Add the rest of the alcohol, cap, shake 1 minute, label with the date.",
    "Macerate 4 weeks in a dark cupboard, shaking daily in week 1, then weekly;",
    "test on paper at week 2, rest 1 extra week if coffee still bites.",
    "Settle 48 hours; paper-filter only if sediment shows.",
    "Patch test 1 spray inside the elbow, wait 24 hours; stop if red or itchy.",
    "Flammable, external use only, keep from eyes and flames, never drink.",
]

ENTRY = " ".join(PARTS)


def validate(text):
    """Brief cap 1000 characters; gate 1-1000 characters, UTF-8 text."""
    if not text or text.isspace():
        sys.exit("entry is empty")
    if not 1 <= len(text) <= 1000:
        sys.exit(f"entry length {len(text)} out of range 1-1000")
    if text != text.strip():
        sys.exit("entry must not have leading or trailing space")
    return text


def main():
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
