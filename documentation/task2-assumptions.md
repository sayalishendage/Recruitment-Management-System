# Task 2 – API Assumptions and Limitations

## Assumptions
- All application records are fictional practice data.
- application_id must be unique.
- Allowed roles: owner, agent, requester.
- Allowed statuses: pending, open, closed.
- Allowed reviewer roles: recruiter, viewer.
- All five application fields are required.
- The original practice-data.csv file is preserved.

## Data handling
- The original CSV contains 24 practice records.
- submitted_date contains placeholder text such as "Submitted Date 1".
- submitted_date is stored as text to preserve the supplied values.

## Limitations
- SQLite is used for local development.
- The API is intended for demonstration and practice.
- Authentication and production deployment are not configured.
- The data is fictional and must not be used as real recruitment data.
