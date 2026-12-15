
import re
from pathlib import Path
import json

INPUT_FILE = Path("data/output/ocr_results.txt")
OUTPUT_DIR = Path("data/output")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def segment_answers(text):
    pattern = r"(?:^|\n)\s*(?:Q(?:uestion)?\s*)?(\d{1,2})[\.\):\-]\s*"

    matches = list(re.finditer(pattern, text, re.IGNORECASE))

    answers = []

    for index, match in enumerate(matches):
        start = match.end()
        end = (
            matches[index + 1].start()
            if index + 1 < len(matches)
            else len(text)
        )

        answers.append({
            "question_number": int(match.group(1)),
            "answer_text": text[start:end].strip(),
            "segmentation_confidence": "medium",
            "review_required": True
        })

    return answers


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"OCR results not found: {INPUT_FILE}"
        )

    text = INPUT_FILE.read_text(encoding="utf-8")
    answers = segment_answers(text)

    output_file = OUTPUT_DIR / "segmented_answers.json"

    output_file.write_text(
        json.dumps(answers, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    print("Segmentation completed!")
    print("Questions detected:", len(answers))
    print("Results saved:", output_file)


if __name__ == "__main__":
    main()
