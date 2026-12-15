
import csv
from pathlib import Path

from bounded_tools import evaluate_action


# Define project file locations
PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = PROJECT_ROOT / "data" / "practice-data.csv"
OUTPUT_FILE = PROJECT_ROOT / "data" / "working-output.csv"


def process_cases():
    """Process practice cases using bounded permission tools."""

    results = []

    with open(INPUT_FILE, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        required_fields = {
            "case_id",
            "intent",
            "requested_action",
            "role",
            "expected_decision"
        }

        if not required_fields.issubset(reader.fieldnames or []):
            raise ValueError("Input CSV is missing required columns.")

        for row in reader:

            # Reject missing values instead of silently replacing them
            if any(not row[field] or not row[field].strip()
                   for field in required_fields):
                raise ValueError(
                    f"Missing input detected in case: {row.get('case_id')}"
                )

            # Evaluate permission using the bounded tool
            result = evaluate_action(
                intent=row["intent"],
                requested_action=row["requested_action"],
                role=row["role"]
            )

            expected = row["expected_decision"].strip().lower()
            observed = result["decision"]

            passed = expected == observed

            results.append({
                "case_id": row["case_id"],
                "intent": row["intent"],
                "requested_action": row["requested_action"],
                "role": row["role"],
                "expected_decision": expected,
                "observed_decision": observed,
                "validation": "PASS" if passed else "FAIL",
                "reason": result["reason"]
            })

    # Save results in a separate output file
    fieldnames = results[0].keys() if results else [
        "case_id", "intent", "requested_action", "role",
        "expected_decision", "observed_decision",
        "validation", "reason"
    ]

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    # Display validation summary
    passed_count = sum(
        item["validation"] == "PASS" for item in results
    )

    failed_count = len(results) - passed_count

    print("\nSUPPORT TRIAGE AGENT - VALIDATION REPORT")
    print("-" * 45)
    print(f"Total cases : {len(results)}")
    print(f"Passed      : {passed_count}")
    print(f"Failed      : {failed_count}")
    print(f"Output file : {OUTPUT_FILE}")

    print("\nIndividual results:")
    for item in results:
        print(
            f"{item['case_id']} | "
            f"Expected: {item['expected_decision']} | "
            f"Observed: {item['observed_decision']} | "
            f"{item['validation']}"
        )


if __name__ == "__main__":
    process_cases()
