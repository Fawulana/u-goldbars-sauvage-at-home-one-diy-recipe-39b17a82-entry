# SPDX-License-Identifier: MIT
"""Sauvage at Home: One DIY Recipe.

Writes a single short DIY recipe that recreates the Dior Sauvage scent
at home from its public notes (Calabrian bergamot top; Sichuan pepper,
lavender and star anise heart; ambroxan and vanilla base) to
/output/entry.txt. Deterministic, offline, stdlib-only.

The formula is an original inspired-by blend, not the commercial one:
90 drops of concentrate (~4.5 ml at ~20 drops/ml) diluted with 25 ml
of 95% perfumer's alcohol and 0.5 ml distilled water gives a 30 ml
eau de toilette at 15% fragrance. Materials are added base first,
then heart, then top, so the heaviest notes anchor the blend.
"""

import os

RECIPE = (
    "Sauvage at Home: an inspired-by fresh spicy blend. Makes 30 ml eau de toilette "
    "at 15% fragrance. In a 30 ml amber glass bottle, first add the base: 14 drops ambroxan 10% "
    "solution and 10 drops vanilla absolute. Then the heart: 18 drops lavender essential oil, "
    "10 drops Sichuan pepper essential oil and 6 drops star anise essential oil. Last, the top: "
    "32 drops Calabrian bergamot essential oil, 90 drops of concentrate in all. Swirl gently, "
    "cap and macerate in a cool dark place for 4 weeks, shaking once a week. Then add 25 ml "
    "95% perfumer's alcohol and 0.5 ml distilled water, shake 30 seconds and rest 48 hours. "
    "Bergamot opens bright, the peppered lavender heart warms, ambroxan and vanilla leave a "
    "woody-amber trail. Safety: patch test a diluted drop on your inner arm "
    "and wait 24 hours; keep alcohol from flame and sparks, mix in a ventilated room, "
    "use bergapten-free bergamot or keep sprayed skin out of strong sun 12 hours, and "
    "store upright, cool, out of sunlight."
)


def main() -> None:
    # Gate: the entry must be UTF-8 text of 1 to 1000 characters.
    text = RECIPE + "\n"
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, gate is 1-1000"
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
