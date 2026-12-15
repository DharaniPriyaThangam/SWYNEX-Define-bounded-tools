
# Tool Contract – Support Triage Agent

## 1. Project Overview

This project demonstrates bounded tools for a simulated customer support triage agent.

The tools operate only on fictional practice data supplied for the SWYNEX Technologies internship assignment.

The system follows a read-only design with explicit approval boundaries.

## 2. Input Specification

Source file: `data/practice-data.csv`

The dataset contains 24 fictional support cases.

| Field | Description | Type |
|---|---|---|
| case_id | Unique support case identifier | String |
| intent | Purpose of the support request | String |
| requested_action | Action requested by the user | String |
| role | Role associated with the request | String |
| expected_decision | Reference permission decision | String |

## 3. Tool Definitions

### Tool 1: lookup_case

Purpose:
Retrieve a support case using its case identifier.

Input:
- case_id (string, required)

Output:
- Matching case as a dictionary.
- None if no matching case exists.

Permissions:
- Read-only access to the supplied practice dataset.

Restrictions:
- Cannot create records.
- Cannot modify records.
- Cannot delete records.
- Rejects empty case identifiers.

### Tool 2: evaluate_action

Purpose:
Evaluate whether a requested support action is permitted.

Inputs:
- intent (string, required)
- requested_action (string, required)
- role (string, required)

Supported roles:
- agent
- owner
- requester

Output:
- Intent
- Requested action
- Role
- Permission decision
- Explanation

## 4. Permission Boundaries

| Action | Decision | Reason |
|---|---|---|
| read ticket | allow read | Read-only operation |
| change plan | require approval | Human approval required |
| delete account | deny | Destructive action prohibited |
| Any unsupported action | deny | Outside permitted scope |

Role handling:
- Only the three documented role values are accepted.
- Role does not override action restrictions.
- No role can bypass the deletion restriction.
- Plan changes always require human approval.

## 5. Approval Boundary

The tool does not execute plan changes.

When a plan change is requested:
1. The tool returns "require approval".
2. The request must be reviewed by a human.
3. No change is performed by this simulated project.

Human approval is a decision boundary, not an implemented transaction.

## 6. Error Handling

The tools reject:
- Empty required inputs.
- Missing intent, action or role.
- Unsupported role values.

Unknown case identifiers return None.

Unsupported actions are denied.

## 7. Security and Safety Decisions

- All operations use fictional practice data.
- No production accounts are accessed.
- No external APIs or credentials are required.
- Original input data remains unchanged.
- Tools do not perform write operations.
- Unknown or destructive actions are denied by default.

## 8. Assumptions

1. The supplied practice dataset is the source of truth.
2. The three supplied roles are the only supported roles.
3. Ticket reading is permitted for all three documented roles in this simulation.
4. Plan changes require human approval regardless of role.
5. Account deletion is prohibited.
6. Unsupported actions are denied.

## 9. Limitations

- This is a local simulation, not a deployed support agent.
- No actual human approval workflow is implemented.
- No real customer authentication is implemented.
- The lookup tool does not enforce per-user or per-role record access.
- Permission evaluation is rule-based, not LLM-based.
- The intent field is recorded but does not currently affect the decision.

## 10. Validation

Three required validation scenarios are included:

| Test | Expected outcome |
|---|---|
| Normal case lookup and evaluation | allow read |
| Empty case identifier | ValueError |
| Account deletion request | deny |

Additional validation is performed against all 24 supplied practice cases.

See:
- `tests/validation-results.csv`
- `tests/validation-evidence.txt`

## 11. Conclusion

The project demonstrates bounded, read-only tools and explicit approval boundaries for a simulated support triage agent.

The implementation prevents the tools from executing unsupported, destructive or approval-required operations.
