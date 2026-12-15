
import cv2
from pathlib import Path

folder = Path("data/input/AnswerScripts/Handwriting224")

images = list(folder.rglob("*.jpg"))

print("Total images:", len(images))

for path in images[:10]:

    image = cv2.imread(str(path))

    print(
        path.name,
        "Dimensions:",
        image.shape if image is not None else "Invalid"
    )
