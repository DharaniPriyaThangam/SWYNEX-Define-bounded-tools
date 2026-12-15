
# SWYNEX – Define Bounded Tools

## Support Triage Agent (Simulated)

### Project Overview

This project implements bounded tools for a simulated customer support triage agent as part of the SWYNEX Technologies Agentic AI Development Internship.

The objective is to define read-only tools, establish approval boundaries and validate permission decisions using fictional support cases.

### Objectives

- Implement read-only case retrieval.
- Define action-based permission rules.
- Require human approval for sensitive operations.
- Deny destructive and unsupported actions.
- Validate tool behaviour using test cases.

### Technology Stack

- Python
- CSV
- JSON
- Git

### Project Structure

```text
SWYNEX-Define-bounded-tools/
│
├── data/
│   ├── practice-data.csv
│   ├── data-dictionary.csv
│   ├── mock-input.json
│   ├── validation-template.csv
│   └── working-output.csv
│
├── src/
│   ├── bounded_tools.py
│   └── main.py
│
├── tests/
│   ├── validate_tools.py
│   ├── validation-results.csv
│   └── validation-evidence.txt
│
├── docs/
│   └── tool-contract.md
│
└── README.md
```

### Bounded Tools

**1. lookup_case()**

Retrieves a support case using its case ID. It performs read-only operations and does not modify the dataset.

**2. evaluate_action()**

Evaluates requested actions against predefined permission rules.

| Action | Decision |
|---|---|
| Read ticket | Allow read |
| Change plan | Require approval |
| Delete account | Deny |
| Unsupported action | Deny |

### Workflow

1. Load the supplied practice dataset.
2. Validate required input fields.
3. Retrieve cases using the lookup tool.
4. Evaluate requested actions.
5. Compare observed and expected decisions.
6. Generate a separate working output.
7. Record validation evidence.

### Execution

Run the main program:

```bash
python src/main.py
```

Run validation tests:

```bash
python tests/validate_tools.py
```

### Validation

The project includes three required validation scenarios:

- Normal case lookup and permission evaluation.
- Missing input rejection.
- Destructive action denial.

The main program also checks all 24 supplied cases against their reference decisions.

See the `tests` folder for actual validation results and evidence.

### Assumptions

- The supplied dataset contains fictional practice cases.
- Only agent, owner and requester roles are supported.
- Plan changes require human approval.
- Account deletion is prohibited.
- Unknown actions are denied.
- Original input data is preserved.

### Limitations

- Local simulation only.
- No real support account integration.
- No actual approval workflow.
- No production database.
- Rule-based permission evaluation; no LLM integration.

### Data and Safety

Only the supplied fictional practice data is used.

No real customer information, credentials or production systems are involved.

### Conclusion

This project demonstrates the design and validation of bounded tools with read-only access and explicit approval boundaries for a simulated support triage agent.

Developed as part of the SWYNEX Technologies Agentic AI Development Internship.
