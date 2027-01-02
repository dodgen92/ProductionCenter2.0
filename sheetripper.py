import os
from pathlib import Path

from dotenv import load_dotenv
from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parent
load_dotenv(dotenv_path=PROJECT_ROOT / ".env")


def _configured_path(env_name, default):
    """Blank env value keeps the default. A relative path is inside this project."""

    raw = (os.getenv(env_name) or "").strip()
    if not raw:
        return default
    path = Path(raw).expanduser()
    if not path.is_absolute():
        path = PROJECT_ROOT / path
    return path


# Blank POKEMON_CARDS_DIR keeps ~/Downloads/PokemonCards.
_cards_dir = _configured_path(
    "POKEMON_CARDS_DIR",
    Path.home() / "Downloads" / "PokemonCards",
)
OUTPUT_FOLDER = _cards_dir
INPUT_FOLDER = _cards_dir

# Change these to match your sheets
COLUMNS = 4
ROWS = 4

OUTPUT_FOLDER.mkdir(exist_ok=True)

counter = 1

for image_path in sorted(INPUT_FOLDER.iterdir()):
    if image_path.suffix.lower() not in [".png", ".jpg", ".jpeg", ".webp"]:
        continue

    img = Image.open(image_path)
    width, height = img.size

    card_width = width // COLUMNS
    card_height = height // ROWS

    print(f"Processing {image_path.name} ({width}x{height})")

    for row in range(ROWS):
        for col in range(COLUMNS):
            left = col * card_width
            top = row * card_height
            right = left + card_width
            bottom = top + card_height

            card = img.crop((left, top, right, bottom))

            output_path = OUTPUT_FOLDER / f"{counter:03d}.png"
            card.save(output_path)

            counter += 1

print(f"\nDone! Created {counter - 1} cards.")
