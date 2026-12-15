
import subprocess
import sys

STEPS = [
    ("Image Preprocessing", "src/preprocessing.py"),
    ("OCR Extraction", "src/ocr_engine.py"),
    ("Question Segmentation", "src/segmentation.py"),
    ("Answer Evaluation", "src/evaluator.py"),
    ("Confidence Assessment", "src/confidence.py"),
    ("Report Generation", "src/report.py")
]


def main():
    print("\n===================================")
    print(" AI ANSWER SHEET EVALUATION SYSTEM")
    print("===================================\n")

    for name, script in STEPS:
        print(f"\nRunning: {name}")
        print("-" * 40)

        result = subprocess.run(
            [sys.executable, script],
            check=False
        )

        if result.returncode != 0:
            print(f"\nERROR: {name} failed!")
            sys.exit(result.returncode)

        print(f"Completed: {name}")

    print("\n===================================")
    print(" PIPELINE EXECUTION FINISHED")
    print("===================================")
    print("Check data/output/ for generated reports.")


if __name__ == "__main__":
    main()
