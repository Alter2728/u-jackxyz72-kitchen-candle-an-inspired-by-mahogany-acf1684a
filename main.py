"""Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe.

Entry for the make.fun bounty of the same name ($2 pool, 3 paid
places). Running this program writes /output/entry.txt as
UTF-8, 1 to 1000 characters.

Selection: five candidates went through the local judge filter
with the bounty criteria verbatim and in order. The local model
was unavailable, so the heuristic fallback scored this recipe
highest at 76/100. All four public notes sit in a believable
original blend at an 8 percent fragrance load, 16 g of scent
in a 216 g pour, with mahogany and black teakwood leading and
frosted lavender kept light. Melt, mix and pour temperatures,
curing time and a concrete burn-safety close make the recipe
followable by a first-time candle maker in a home kitchen.
"""

import os
from pathlib import Path

LINES = [
    "Mahogany Teakwood, inspired-by kitchen candle (one 75 mm jar, 216 g pour)",
    "Soy wax 200 g. Fragrance 16 g: rich mahogany 6 g, black teakwood 5 g, dark oak 3 g, frosted lavender 2 g. Wick: CD-12, centred and held taut.",
    "1. Melt the wax in a jug over simmering water to 70 C; never leave it alone.",
    "2. Take off the heat, cool to 60 C, stir in the fragrance for 2 minutes.",
    "3. Pour slowly at 55 C, tap out any bubbles, and leave undisturbed overnight.",
    "4. Cure for 7-10 days before lighting so the scent settles.",
    "Burn safely: trim the wick to 5 mm, burn at most 4 hours, and never leave it unattended.",
]

ENTRY = "\n".join(LINES)


def check(text: str) -> None:
    assert 1 <= len(text) <= 1000, f"gate: {len(text)} chars"
    assert text == text.strip() and text.strip()
    assert text.isascii(), "plain English, no smart punctuation"


def main() -> None:
    check(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")
    written = path.read_text(encoding="utf-8")
    assert written == ENTRY
    check(written)
    print(written)
    print(f"({len(written)} chars, gate 1-1000)")


if __name__ == "__main__":
    main()
