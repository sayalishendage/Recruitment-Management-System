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





## Task 2 – Recruitment Management API

### Overview
Built a REST API using Django and Django REST Framework to manage fictional recruitment application records.

### Features
- Retrieve all applications using GET.
- Create a new application using POST.
- Update application status using PATCH.
- Validate required fields.
- Reject unsupported application statuses.
- Import records from the original practice CSV.
- Export database records into a working CSV file.

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/applications/` | List all applications |
| POST | `/api/applications/` | Create an application |
| PATCH | `/api/applications/<application_id>/status/` | Update application status |

### Technologies
- Python
- Django
- Django REST Framework
- SQLite
- CSV

### Task 2 Files
- API source code: `api/`
- Original input: `input/practice-data.csv`
- API output: `output/api-working-data.csv`
- Validation results: `documentation/task2-validation-results.csv`
- Assumptions and limitations: `documentation/task2-assumptions.md`
- API screenshots: `evidence/task2-api/`

### Validation Evidence
The API was tested for:
1. Normal GET, POST and PATCH operations.
2. Empty input.
3. Invalid application status.

All three validation tests passed.

### Limitations
This project uses fictional practice data and SQLite for local demonstration. Authentication and production deployment are not configured.



@'

## Task 3 – Recruiter Dashboard

### Overview
Developed a recruiter dashboard using Django templates, HTML, CSS and JavaScript to view and manage application records.

### Features
- Display total applications and status counts.
- Filter applications by status.
- Filter applications by reviewer role.
- Search by application ID.
- View application details in the Recruiter Review panel.
- Update application status using the existing REST API.

### Technologies
- Python
- Django
- Django REST Framework
- HTML, CSS and JavaScript
- SQLite

### Dashboard URL
http://127.0.0.1:8000/api/

### Task 3 Files
- Dashboard template: `api/applications/templates/applications/dashboard.html`
- Dashboard view: `api/applications/views.py`
- URL configuration: `api/applications/urls.py`
- Validation results: `documentation/task3-validation-results.csv`
- Assumptions: `documentation/task3-assumptions.md`
- Screenshots: `evidence/task3-dashboard/`

### Validation Evidence
Tested dashboard loading, status filters, reviewer role filters, application search, recruiter review and status updates.

### Limitations
The dashboard uses synthetic practice data and SQLite for local demonstration. Authentication and production deployment are not configured.
'@ | Add-Content README.md -Encoding UTF8
