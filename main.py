"""One Bowl, Five Minutes: Best High-Protein Snack.

Recipe choice: a no-cook tuna crunch bowl. Canned tuna plus Greek yogurt
(instead of mayo) stacks roughly 38g of protein from two fridge staples,
while pickle and cucumber add cold crunch, lemon and mustard add tang,
and chili flakes plus olive oil finish it -- creamy, crunchy, salty,
bright in one bowl, no cooking at all. Every ingredient is an everyday
kitchen item, and the whole thing beats making toast.
"""

import os

ENTRY = (
    "4-min tuna crunch bowl: mash 1 can tuna, ½ cup Greek yogurt, lemon, "
    "mustard, pickle & cucumber; top chili flakes, olive oil. "
    "Creamy, tangy, crunchy — ~38g protein, no cooking."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {len(text)} chars to {path}: {text}")


if __name__ == "__main__":
    main()
