from pathlib import Path
from PIL import Image

folder = Path("data/input")

for file in folder.iterdir():
    if file.suffix.lower() in [".png", ".jpg", ".jpeg"]:
        img = Image.open(file)

        print(
            file.name,
            "Size:", img.size,
            "Format:", img.format
        )