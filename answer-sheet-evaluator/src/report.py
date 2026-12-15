
import json
import csv
from pathlib import Path

INPUT_FILE = Path("data/output/confidence_results.json")
OUTPUT_DIR = Path("data/output")

JSON_OUTPUT = OUTPUT_DIR / "final_report.json"
CSV_OUTPUT = OUTPUT_DIR / "final_report.csv"


def generate_report():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(INPUT_FILE)

    results = json.loads(
        INPUT_FILE.read_text(encoding="utf-8")
    )

    # Save final JSON report
    JSON_OUTPUT.write_text(
        json.dumps(results, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    # CSV columns
    fieldnames = [
        "question_number",
        "student_answer",
        "marks_awarded",
        "maximum_marks",
        "keyword_match_score",
        "confidence",
        "confidence_reason",
        "review_required",
        "source_image"
    ]

    # Save CSV report
    with open(CSV_OUTPUT, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
            extrasaction="ignore"
        )

        writer.writeheader()

        for result in results:
            writer.writerow({
                **result,
                "source_image": result.get("source_image", "")
            })

    print("Report generation completed!")
    print("Total evaluated answers:", len(results))
    print("JSON:", JSON_OUTPUT)
    print("CSV:", CSV_OUTPUT)


if __name__ == "__main__":
    generate_report()
