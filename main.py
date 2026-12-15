"""Kitchen perfumery entry: a short DIY recipe inspired by the public
notes of La Vie Est Belle. Writes the entry text to /output/entry.txt.
"""

import os

TEXT = """Kitchen Perfume Inspired by La Vie Est Belle
From its public notes only, not the proprietary formula. Makes 10.00g.
Solvent: 8.00g perfumer's alcohol.
Top: 0.20g blackcurrant, 0.30g pear fragrance oils.
Heart: 0.40g iris, 0.30g jasmine, 0.20g orange blossom fragrance oils.
Base: 0.25g praline, 0.20g vanilla, 0.05g patchouli, 0.10g tonka bean fragrance oils.
Total: 8.00+0.20+0.30+0.40+0.30+0.20+0.25+0.20+0.05+0.10=10.00g.
1. Weigh base notes into a clean glass bottle on a kitchen scale, taring between each.
2. Add heart, then top notes; swirl 30 seconds.
3. Add alcohol, cap, shake 1 minute.
4. Macerate 14 days in a dark cupboard, shaking gently daily; rest 2 more days.
Patch test first: dab a drop on your inner elbow, wait 24 hours, and do not use if irritation occurs."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
