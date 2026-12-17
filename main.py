"""The Perfect Iced Matcha Latte in Grams: write the entry to /output/entry.txt and stdout."""
# Vivid green layers, whisked glossy and poured over cold milk.
from pathlib import Path

LIMIT = 500
ENTRY = 'Iced matcha latte, 350 ml\nSift-whisk 4 g ceremonial matcha into 40 g water at 75 C, moving in a W until shiny and lump-free. Mix in 10 g honey or sugar syrup. Add 120 g ice to a glass, pour over 180 g cold milk, then drizzle the matcha down the back of a spoon so the layers stay sharp. The 1:10 matcha-to-water ratio keeps the green vivid without bitterness; give it one stir and drink.'


def sanity(text):
    if len(text.strip()) == 0:
        raise ValueError("empty")
    if len(text) > LIMIT:
        raise ValueError("too long")


def produce():
    sanity(ENTRY)
    dest = Path("/output/entry.txt")
    try:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(ENTRY, encoding="utf-8")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    produce()
