
from PIL import Image
from transformers import (
    TrOCRProcessor,
    VisionEncoderDecoderModel
)
import torch

MODEL_NAME = "microsoft/trocr-small-handwritten"
IMAGE_PATH = "data/input/AnswerScripts/test/test.png"

print("Loading TrOCR...")

processor = TrOCRProcessor.from_pretrained(MODEL_NAME)
model = VisionEncoderDecoderModel.from_pretrained(MODEL_NAME)

device = torch.device(
    "mps" if torch.backends.mps.is_available() else "cpu"
)

model.to(device)
model.eval()

image = Image.open(IMAGE_PATH).convert("RGB")

pixel_values = processor(
    images=image,
    return_tensors="pt"
).pixel_values.to(device)

with torch.no_grad():
    generated_ids = model.generate(
        pixel_values,
        max_new_tokens=64
    )

result = processor.batch_decode(
    generated_ids,
    skip_special_tokens=True
)[0]

print("\nExpected: HI, I am Anish Kumar")
print("OCR Result:", result)
