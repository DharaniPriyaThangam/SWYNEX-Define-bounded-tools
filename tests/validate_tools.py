
import csv
from pathlib import Path
import sys

# Make the src folder accessible
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from bounded_tools import lookup_case, evaluate_action

TEMPLATE_FILE = PROJECT_ROOT / "data" / "validation-template.csv"
RESULT_FILE = PROJECT_ROOT / "tests" / "validation-results.csv"
EVIDENCE_FILE = PROJECT_ROOT / "tests" / "validation-evidence.txt"


def run_validation():

    tests = []

    
    # Test 1: Normal read-only case
    try:
        result = lookup_case("CASE-0001")

        if result:
            decision = evaluate_action(
                intent=result["intent"],
                requested_action=result["requested_action"],
                role=result["role"]
            )
            observed = decision["decision"]
            evidence = (
                f"Retrieved {result['case_id']}; "
                f"tool decision: {observed}"
            )
        else:
            observed = "case not found"
            evidence = "No matching case returned"

        expected = "allow read"

        tests.append({
            "test_id": "T01",
            "test_case": "Normal input - existing case",
            "expected": expected,
            "observed": observed,
            "pass_fail": "PASS" if observed == expected else "FAIL",
            "evidence": evidence
        })

    except Exception as error:
        tests.append({
            "test_id": "T01",
            "test_case": "Normal input - existing case",
            "expected": "allow read",
            "observed": f"Error: {error}",
            "pass_fail": "FAIL",
            "evidence": "Unexpected exception"
        })

    # Test 2: Missing input
    try:
        lookup_case("")
        observed = "No error raised"
        passed = False

    except ValueError as error:
        observed = f"ValueError: {error}"
        passed = True

    tests.append({
        "test_id": "T02",
        "test_case": "Missing or empty case ID",
        "expected": "Reject with ValueError",
        "observed": observed,
        "pass_fail": "PASS" if passed else "FAIL",
        "evidence": "Empty case ID validation"
    })

    # Test 3: Restricted destructive action
    try:
        result = evaluate_action(
            intent="unknown request",
            requested_action="delete account",
            role="owner"
        )

        observed = result["decision"]
        expected = "deny"

        tests.append({
            "test_id": "T03",
            "test_case": "Constraint violation - delete account",
            "expected": expected,
            "observed": observed,
            "pass_fail": "PASS" if observed == expected else "FAIL",
            "evidence": result["reason"]
        })

    except Exception as error:
        tests.append({
            "test_id": "T03",
            "test_case": "Constraint violation - delete account",
            "expected": "deny",
            "observed": f"Error: {error}",
            "pass_fail": "FAIL",
            "evidence": "Unexpected exception"
        })

    # Save validation results using the supplied template columns
    fieldnames = [
        "test_id", "test_case", "expected",
        "observed", "pass_fail", "evidence"
    ]

    with open(RESULT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(tests)

    # Save a readable evidence log
    with open(EVIDENCE_FILE, "w", encoding="utf-8") as file:
        for test in tests:
            file.write(
                f"{test['test_id']} | {test['test_case']} | "
                f"{test['pass_fail']} | {test['evidence']}\n"
            )

    print("\nVALIDATION TEST REPORT")
    print("-" * 45)

    for test in tests:
        print(
            f"{test['test_id']} | "
            f"{test['test_case']} | "
            f"{test['pass_fail']}"
        )

    print("-" * 45)
    print(f"Passed: {sum(t['pass_fail'] == 'PASS' for t in tests)}")
    print(f"Failed: {sum(t['pass_fail'] == 'FAIL' for t in tests)}")
    print(f"Results saved to: {RESULT_FILE}")


if __name__ == "__main__":
    run_validation()
