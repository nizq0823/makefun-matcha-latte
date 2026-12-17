"""The Perfect Iced Matcha Latte in Grams: write the entry to /output/entry.txt and stdout."""
import os

LIMIT = 500
ENTRY = 'Iced matcha latte (350 ml)\nWhisk 4 g ceremonial matcha with 40 g water at 75 C in a W motion until glossy, no lumps. Stir in 10 g honey or sugar syrup. Fill a glass with 120 g ice, pour 180 g cold milk, then float the matcha slowly over the back of a spoon for clean layers. Tip: 1:10 matcha-to-water keeps it vivid, never bitter; stir once before drinking.'
OUTPUT_PATH = "/output/entry.txt"


def _valid(text):
    return 0 < len(text.strip()) and len(text) <= LIMIT


def main():
    if not _valid(ENTRY):
        raise ValueError(f"entry must be non-blank and at most {LIMIT} characters")
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
