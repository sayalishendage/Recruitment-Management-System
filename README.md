# Recruitment Management System - Candidate Workflow

## 1. Project Overview

The Recruitment Management System is a simulated internship project designed to define a candidate application workflow, user permissions, and CSV data validation.

The project uses Python to validate candidate application records and generate a clean working copy when the dataset passes validation.

## 2. Project Objectives

- Design a candidate application workflow.
- Define recruiter and viewer permissions.
- Validate CSV input data.
- Identify missing fields and duplicate application IDs.
- Check allowed values for specified columns.
- Generate validation reports.
- Preserve the original input dataset.

## 3. Technologies Used

- Python
- CSV module
- pathlib
- JSON
- PowerShell
- Mermaid (workflow diagrams)

## 4. Project Structure

```text
Recruitment-Management-System/
|
|-- documentation/
|   |-- assumptions.md
|   |-- candidate-workflow.md
|   |-- workflow-diagram.md
|   |-- validation-test-cases.md
|
|-- evidence/
|   |-- 11 screenshots for 8 test cases (T01-T08)
|
|-- input/
|   |-- practice-data.csv
|   |-- duplicate-id.csv
|   |-- empty-data.csv
|   |-- empty-field.csv
|   |-- invalid-status.csv
|   |-- wrong-columns.csv
|
|-- output/
|   |-- schema.json
|   |-- working-data.csv
|
|-- validation/
|   |-- validate_data.py
|   |-- validation-results.csv
|
|-- README.md
```

## 5. Dataset Information

The sample dataset contains 24 fictional application records and five columns:

| Column | Description |
|---|---|
| application_id | Unique application identifier |
| role | Application role category |
| status | Current application status |
| submitted_date | Submitted date placeholder |
| reviewer_role | Reviewer permission category |

The original submitted_date values are placeholders and are preserved without converting them into actual dates.

## 6. Validation Features

The Python validation script checks:

1. Input CSV file existence.
2. Required CSV column names.
3. Empty dataset.
4. Missing field values.
5. Duplicate application IDs.
6. Invalid role, status, and reviewer_role values.
7. Placeholder submitted_date warnings.

If validation errors are found, the script does not create a working CSV copy.

If no validation errors are found, it creates a working copy in the output folder.

## 7. How to Run the Project

### Prerequisites

- Python 3 installed.
- Windows PowerShell or another terminal.

### Run validation

From the project root directory:

```powershell
python .\validation\validate_data.py
```

### Run validation with a specific test file

```powershell
python .\validation\validate_data.py invalid-status.csv
```

Test CSV files must be stored in the input folder.

## 8. Output Files

- `output/working-data.csv` - Validated working copy.
- `validation/validation-results.csv` - Validation findings and warnings.
- `output/schema.json` - Dataset schema definition.

The original input dataset remains unchanged.

## 9. Documentation and Test Evidence

Detailed workflow rules, assumptions, diagrams, and validation test cases are available in the documentation folder.

The evidence folder contains 11 screenshots covering 8 test cases (T01-T08). T01, T05, and T06 have two screenshots each.

## 10. Project Limitations

This is a simulated workflow design.

The following features are outside the scope of this task:

- Candidate login and registration.
- Recruiter authentication.
- Live database integration.
- Email notifications.
- Real-time application tracking.

## 11. Conclusion

This project demonstrates basic recruitment workflow design, Python CSV processing, input validation, error handling, documentation, and test evidence preparation.