
import cv2
from pathlib import Path

folder = Path("data/input/AnswerScripts/Handwriting224")

images = sorted(folder.rglob("*.jpg"))[:12]

thumbnails = []

for path in images:
    img = cv2.imread(str(path))

    if img is None:
        continue

    img = cv2.resize(img, (224, 224))
    thumbnails.append(img)

# Create 3-column contact sheet
rows = []

for i in range(0, len(thumbnails), 3):
    row = cv2.hconcat(thumbnails[i:i+3])
    rows.append(row)

if rows:
    montage = cv2.vconcat(rows)

    output = "data/processed/sample_montage.jpg"
    cv2.imwrite(output, montage)

    print("Saved:", output)
