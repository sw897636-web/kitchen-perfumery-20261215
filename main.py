"""Kitchen Perfumery entry: an original inspired-by blend.

Built only from La Vie Est Belle's public notes, in grams a
beginner can weigh, at 15% concentrate: 12.0 g in 80.0 g total.
"""

import os

LINES = [
    "Kitchen blend inspired by La Vie Est Belle, public notes only: sweet praline-vanilla, powdery iris, blackcurrant-pear. 0.1 g scale, 120 ml jar.",
    "Concentrate 12.0 g. Base: praline accord 1.8 g, vanilla accord 1.8 g, patchouli oil 1.2 g, tonka bean absolute 0.6 g = 5.4 g. Heart: iris accord 1.8 g, jasmine absolute 1.2 g, orange blossom absolute 0.6 g = 3.6 g. Top: blackcurrant accord 1.8 g, pear accord 1.2 g = 3.0 g.",
    "1. Tare jar; weigh base, heart, top straight in. Cap, swirl 2 min, rest sealed 2 days.",
    "2. Add 68.0 g perfumer's alcohol (96%): 80.0 g total, 12.0/80.0 = 15%. Swirl 1 min, label, date it.",
    "3. Macerate sealed, dark, 4 weeks; swirl twice weekly.",
    "4. Chill 24 hours, coffee-filter into dark sprayer, rest 1 week.",
    "Patch-test on forearm; wait 24 hours before wearing.",
]

ENTRY = "\n".join(LINES)


def main():
    # The recipe's own arithmetic, checked before anything is written:
    # base 5.4 + heart 3.6 + top 3.0 = 12.0 g concentrate, and
    # 12.0 g concentrate + 68.0 g alcohol = 80.0 g at exactly 15%.
    assert abs((5.4 + 3.6 + 3.0) - 12.0) < 1e-9
    assert abs((12.0 + 68.0) - 80.0) < 1e-9
    assert abs(12.0 / 80.0 - 0.15) < 1e-9
    assert 1 <= len(ENTRY) <= 800
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
