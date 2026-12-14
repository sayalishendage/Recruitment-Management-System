# Recruitment Management System – API

## Overview
A Django REST Framework API for managing fictional recruitment application records.

## Technologies
- Python
- Django
- Django REST Framework
- SQLite
- CSV

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /api/applications/ | List applications |
| POST | /api/applications/ | Create an application |
| PATCH | /api/applications/<application_id>/status/ | Update application status |

## Required Fields
- application_id
- role
- status
- submitted_date
- reviewer_role

## Allowed Values
Roles: owner, agent, requester

Statuses: pending, open, closed

Reviewer roles: recruiter, viewer

## Setup Instructions

1. Open the api folder.
2. Install dependencies:

   pip install django djangorestframework

3. Apply migrations:

   python manage.py migrate

4. Import practice data:

   python manage.py import_applications

5. Start the server:

   python manage.py runserver

## API Base URL
http://127.0.0.1:8000/api/

## Validation
Validation evidence is available in:
- documentation/task2-validation-results.csv
- evidence/task2-api/

## Limitations
This project uses fictional practice data and SQLite for local demonstration. It is not intended for production use.
