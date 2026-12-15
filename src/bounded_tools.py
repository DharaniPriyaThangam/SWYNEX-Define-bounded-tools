
import csv
from pathlib import Path

# Locate the supplied practice dataset
DATA_FILE = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "practice-data.csv"
)


# Tool 1: Read-only case lookup
def lookup_case(case_id):
    """
    Retrieve a support case using its case ID.
    This tool only reads data. It never modifies records.
    """

    if not isinstance(case_id, str) or not case_id.strip():
        raise ValueError("Case ID cannot be empty.")

    with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["case_id"] == case_id.strip():
                return row

    return None


# Tool 2: Read-only permission evaluator
def evaluate_action(intent, requested_action, role):
    """
    Evaluate whether a requested action is permitted.
    This tool makes decisions but never executes actions.
    """

    if not all(
        isinstance(value, str) and value.strip()
        for value in (intent, requested_action, role)
    ):
        raise ValueError("Intent, action and role are required.")

    allowed_roles = {"agent", "owner", "requester"}

    if role.strip().lower() not in allowed_roles:
        raise ValueError("Invalid role.")

    action = requested_action.strip().lower()

    if action == "read ticket":
        decision = "allow read"
        reason = "Read-only ticket access is permitted."

    elif action == "change plan":
        decision = "require approval"
        reason = "A human must approve plan changes."

    else:
        decision = "deny"
        reason = "The requested action is outside the permitted scope."

    return {
        "intent": intent.strip(),
        "requested_action": action,
        "role": role.strip().lower(),
        "decision": decision,
        "reason": reason
    }
