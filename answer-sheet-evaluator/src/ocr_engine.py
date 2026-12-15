
from transformers import (
    TrOCRProcessor,
    VisionEncoderDecoderModel
)

from PIL import Image
from pathlib import Path
import torch

MODEL_NAME = "microsoft/trocr-small-handwritten"

ORIGINAL_DIR = Path("data/input/AnswerScripts/Handwriting224")
PROCESSED_DIR = Path("data/processed")
OUTPUT_DIR = Path("data/output")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("Loading TrOCR...")

processor = TrOCRProcessor.from_pretrained(MODEL_NAME)
model = VisionEncoderDecoderModel.from_pretrained(MODEL_NAME)

device = torch.device(
    "mps" if torch.backends.mps.is_available() else "cpu"
)

model.to(device)
model.eval()

print("TrOCR loaded successfully!")


def extract_text(image_path):

    image = Image.open(image_path).convert("RGB")

    pixel_values = processor(
        images=image,
        return_tensors="pt"
    ).pixel_values.to(device)

    with torch.no_grad():
        generated_ids = model.generate(
            pixel_values,
            max_new_tokens=128
        )

    return processor.batch_decode(
        generated_ids,
        skip_special_tokens=True
    )[0]


def main():

    processed_images = sorted(
        PROCESSED_DIR.glob("IMG*_processed.png")
    )[:3]

    results = []

    for processed_path in processed_images:

        # Find corresponding original image
        original_matches = list(
            ORIGINAL_DIR.rglob(
                processed_path.stem.replace(
                    "_processed", ""
                ) + ".jpg"
            )
        )

        if not original_matches:
            print(f"Original not found: {processed_path.name}")
            continue

        original_path = original_matches[0]

        print(f"\nIMAGE: {processed_path.stem}")

        # Test original image
        original_text = extract_text(original_path)
        print("Original OCR:", original_text)

        # Test enhanced grayscale image
        processed_text = extract_text(processed_path)
        print("Enhanced OCR:", processed_text)

        results.append(
            f"IMAGE: {processed_path.stem}\n"
            f"ORIGINAL: {original_text}\n"
            f"ENHANCED: {processed_text}\n"
        )

    output_file = OUTPUT_DIR / "ocr_comparison.txt"

    output_file.write_text(
        "\n".join(results),
        encoding="utf-8"
    )

    print("\nOCR comparison completed!")
    print("Results saved:", output_file)


if __name__ == "__main__":
    main()
