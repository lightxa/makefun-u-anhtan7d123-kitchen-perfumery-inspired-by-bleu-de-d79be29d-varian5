"""Citrus Cedar kitchen perfume, inspired by Bleu de Chanel.

Writes one short DIY recipe to /output/entry.txt.
Deterministic, standard library only, no network.

Design: a 30 g batch at about 15% strength. Every oil weight is a
multiple of 0.3 g, so a plain 0.1 g kitchen scale can measure it.
The pyramid follows the public notes: lemon and mint open bright,
grapefruit and ginger warm the heart, and cedarwood, sandalwood
and a little incense anchor the drydown so it lasts.
"""

import os

# Fragrance oils in grams, grouped as top, heart and base.
TOP = [("lemon", 0.9), ("mint", 0.3)]
HEART = [("grapefruit", 0.6), ("ginger", 0.3)]
BASE = [("cedarwood", 1.2), ("sandalwood", 0.9), ("incense", 0.3)]
ALCOHOL_G = 25.5  # perfumer's alcohol, 95%


def layer_total(layer):
    return round(sum(weight for _, weight in layer), 2)


def layer_text(layer):
    return ", ".join(f"{name} oil {weight:.1f}g" for name, weight in layer)


OILS_G = round(layer_total(TOP) + layer_total(HEART) + layer_total(BASE), 2)
BATCH_G = round(OILS_G + ALCOHOL_G, 2)

assert layer_total(TOP) == 1.2
assert layer_total(HEART) == 0.9
assert layer_total(BASE) == 2.4
assert OILS_G == 4.5
assert BATCH_G == 30.0
assert round(OILS_G / BATCH_G * 100) == 15


def recipe_text():
    lines = [
        "Citrus Cedar, inspired by Bleu de Chanel (not a copy). "
        f"Makes {BATCH_G:.1f}g.",
        f"Top: {layer_text(TOP)}.",
        f"Heart: {layer_text(HEART)}.",
        f"Base: {layer_text(BASE)}.",
        f"Oils {OILS_G:.1f}g + perfumer's alcohol (95%) "
        f"{ALCOHOL_G:.1f}g = {BATCH_G:.1f}g, about 15% strength.",
        "1. Tare a clean dark spray bottle on a 0.1g kitchen scale.",
        "2. Weigh in base, then heart, then top last; swirl gently.",
        "3. Add the alcohol slowly, cap, and shake 30 seconds until clear.",
        "4. Macerate 21 days cool and dark, shaking every other day "
        "in week one, then leave undisturbed. Store away from heat.",
        "Safety: cosmetic-grade oils only; obey any lower label limit. "
        "Patch test one spray on the inner forearm, wait 24 hours, "
        "and skip use if red, itchy or burning. "
        "Avoid eyes, broken skin and flames.",
    ]
    text = "\n".join(lines) + "\n"
    assert 1 <= len(text) <= 800, len(text)
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(recipe_text())


if __name__ == "__main__":
    main()
