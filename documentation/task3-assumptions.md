# Task 3 – Recruiter Dashboard

## Objective
Build a recruiter dashboard to view and manage candidate applications.

## Tools Used
- Python 3.14
- Django 6.1.3
- Django REST Framework
- HTML, CSS and JavaScript
- SQLite
- VS Code

## Input Data
The dashboard uses application records stored in the Task 2 SQLite database.

The database contains 27 synthetic application records.

## Features
- Display total applications.
- Filter applications by status.
- Filter applications by reviewer role.
- Search applications by application ID.
- View application details.
- Update application status.

## Assumptions
- All application records are synthetic.
- Valid statuses are pending, open and closed.
- Reviewer roles are recruiter and viewer.
- Existing Task 2 API endpoints are reused.
- Submitted date values are preserved as provided.

## Limitations
- The dashboard is designed for local testing.
- No user authentication is implemented.
- SQLite is used as the database.

## Setup
Run the following command from the project root:

python api/manage.py runserver

Open http://127.0.0.1:8000/api/ in a browser.

## Validation
Dashboard loading, status filtering, reviewer role filtering, search, application review and status updates were tested.
