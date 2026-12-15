
import json
from pathlib import Path

INPUT_FILE = Path("data/output/evaluation_results.json")
OUTPUT_FILE = Path("data/output/confidence_results.json")


def assign_confidence(result):
    score = result.get("keyword_match_score", 0)

    if result.get("review_required", True):
        confidence = "Low"
        reason = "Manual review required due to OCR or evaluation uncertainty."

    elif score >= 0.80:
        confidence = "High"
        reason = "Strong keyword match."

    elif score >= 0.50:
        confidence = "Medium"
        reason = "Partial keyword match."

    else:
        confidence = "Low"
        reason = "Weak keyword match."

    return {
        **result,
        "confidence": confidence,
        "confidence_reason": reason,
        "review_required": confidence == "Low"
    }


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(INPUT_FILE)

    results = json.loads(
        INPUT_FILE.read_text(encoding="utf-8")
    )

    updated_results = [
        assign_confidence(item) for item in results
    ]

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    OUTPUT_FILE.write_text(
        json.dumps(updated_results, indent=4),
        encoding="utf-8"
    )

    print("Confidence assessment completed!")
    print("Answers processed:", len(updated_results))
    print("Saved:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
