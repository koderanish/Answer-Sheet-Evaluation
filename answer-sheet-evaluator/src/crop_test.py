
import cv2
from pathlib import Path

INPUT = Path("data/input/AnswerScripts/test/test.png")
OUTPUT = Path("data/processed/test_crop.png")

image = cv2.imread(str(INPUT))

if image is None:
    raise FileNotFoundError(f"Image not found: {INPUT}")

height, width = image.shape[:2]

print(f"Image dimensions: {width} x {height}")

# Crop the handwritten sentence
crop = image[
    int(height * 0.40):int(height * 0.67),
    int(width * 0.08):int(width * 0.92)
]

if crop.size == 0:
    raise ValueError("Crop is empty. Check crop coordinates.")

# Enlarge handwriting
crop = cv2.resize(
    crop,
    None,
    fx=2,
    fy=2,
    interpolation=cv2.INTER_CUBIC
)

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
cv2.imwrite(str(OUTPUT), crop)

print("Crop saved:", OUTPUT)
