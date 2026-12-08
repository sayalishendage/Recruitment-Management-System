# Candidate and Recruiter Workflow

## 1. Candidate Workflow

1. Candidate submits an application.
2. The system creates an application ID.
3. The application receives the status "pending".
4. Candidate can view the application status.
5. Candidate waits for recruiter review.
6. Candidate can see the updated status.

## 2. Recruiter Workflow

1. Recruiter views submitted applications.
2. Recruiter checks application details.
3. Recruiter can change pending to open.
4. Recruiter can change pending to closed.
5. Recruiter can change open to closed.

## 3. Viewer Workflow

1. Viewer can view application records.
2. Viewer can view application status.
3. Viewer cannot change application status.

## 4. State Transition Permissions

| Current Status | New Status | User Role | Allowed |
|---|---|---|---|
| pending | open | recruiter | Yes |
| pending | closed | recruiter | Yes |
| open | closed | recruiter | Yes |
| closed | pending | recruiter | No |
| closed | open | recruiter | No |
| pending | open | viewer | No |
| open | closed | viewer | No |

## 5. Workflow Rules

- Every application must have a unique application ID.
- Valid statuses are pending, open, and closed.
- Valid reviewer roles are recruiter and viewer.
- Only recruiters can change application status.
- Viewers have read-only access.
- Closed applications cannot be reopened in this initial design.

## 6. Project Scope

This is a simulated workflow design.
Candidate login, recruiter login, notifications, and database integration are not implemented in this task.