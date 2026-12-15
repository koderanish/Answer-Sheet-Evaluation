
import json
import re
from pathlib import Path

ANSWER_KEY = Path("config/answer_key.json")
SEGMENTED_FILE = Path("data/output/segmented_answers.json")
OUTPUT_FILE = Path("data/output/evaluation_results.json")


def normalize(text):
    return re.findall(r"\b[a-z0-9]+\b", text.lower())


def evaluate_answer(student_answer, expected_answer):
    student_words = set(normalize(student_answer))
    expected_words = set(normalize(expected_answer["keywords"]))

    if not expected_words:
        return 0, 0.0

    matched = student_words.intersection(expected_words)

    score = len(matched) / len(expected_words)
    marks = round(score * expected_answer["max_marks"], 2)

    return marks, round(score, 2)


def main():
    if not ANSWER_KEY.exists():
        raise FileNotFoundError(ANSWER_KEY)

    if not SEGMENTED_FILE.exists():
        raise FileNotFoundError(SEGMENTED_FILE)

    answer_key = json.loads(ANSWER_KEY.read_text(encoding="utf-8"))
    segmented = json.loads(SEGMENTED_FILE.read_text(encoding="utf-8"))

    results = []

    for answer in segmented:
        qno = str(answer["question_number"])
        expected = answer_key.get(qno)

        if not expected:
            continue

        marks, similarity = evaluate_answer(
            answer["answer_text"],
            expected
        )

        results.append({
            "question_number": int(qno),
            "student_answer": answer["answer_text"],
            "marks_awarded": marks,
            "maximum_marks": expected["max_marks"],
            "keyword_match_score": similarity,
            "explanation": "Marks based on matched rubric keywords.",
            "confidence": "low",
            "review_required": True
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(
        json.dumps(results, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    print("Evaluation completed!")
    print("Answers evaluated:", len(results))
    print("Results saved:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
