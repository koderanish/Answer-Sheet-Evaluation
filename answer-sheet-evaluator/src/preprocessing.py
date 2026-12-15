
import cv2
from pathlib import Path

# Dataset directory
INPUT_DIR = Path("data/input/AnswerScripts/Handwriting224")

# Processed images directory
OUTPUT_DIR = Path("data/processed")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Find handwritten images
image_paths = sorted(INPUT_DIR.rglob("*.jpg"))

if not image_paths:
    raise FileNotFoundError(f"No JPG images found in {INPUT_DIR}")

print(f"Found {len(image_paths)} images")

# Process first 20 images for testing
for image_path in image_paths[:20]:

    image = cv2.imread(str(image_path))

    if image is None:
        print(f"Skipping unreadable image: {image_path}")
        continue

    # Upscale image
    image = cv2.resize(
        image,
        None,
        fx=3,
        fy=3,
        interpolation=cv2.INTER_CUBIC
    )

    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Enhance contrast
    clahe = cv2.createCLAHE(
        clipLimit=2.0,
        tileGridSize=(8, 8)
    )
    enhanced = clahe.apply(gray)

    # Reduce noise
    denoised = cv2.fastNlMeansDenoising(
        enhanced, None, 10, 7, 21
    )

    # Adaptive thresholding
    threshold = cv2.adaptiveThreshold(
        denoised,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        31,
        10
    )

    # Save processed image
    output_path = OUTPUT_DIR / f"{image_path.stem}_processed.png"

# Save enhanced grayscale image for TrOCR
    cv2.imwrite(str(output_path), denoised)

# Save threshold separately for comparison
    cv2.imwrite(
        str(OUTPUT_DIR / f"{image_path.stem}_threshold.png"),
        threshold
    )

    print(f"Processed: {image_path.name}")

print("Preprocessing completed!")
