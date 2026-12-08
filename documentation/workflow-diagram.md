

# Recruitment Management System – Workflow Diagrams

## 1. Candidate Application Workflow

```mermaid
flowchart TD
    A([Start]) --> B[Candidate submits application]
    B --> C[Generate Application ID]
    C --> D[Set initial status to Pending]
    D --> E[Store application record]
    E --> F[Candidate views application status]
    F --> G[Wait for recruiter review]
    G --> H{Recruiter decision}
    H -->|Review continues| I[Update status to Open]
    H -->|Application closed| J[Update status to Closed]
    I --> K[Candidate views updated status]
    J --> K
    K --> L([End])
```

## 2. Role Permission Workflow

```mermaid
flowchart TD
    A[User accesses application records] --> B{User role}
    B -->|Recruiter| C[View application details]
    C --> D[Review application]
    D --> E[Update application status]
    B -->|Viewer| F[View application records]
    F --> G[Read-only access]
    E --> H([End])
    G --> H
```

## 3. CSV Validation Workflow

```mermaid
flowchart TD
    A([Start]) --> B[Read CSV file]
    B --> C{File exists?}
    C -->|No| D[Display missing file error]
    C -->|Yes| E[Check CSV columns]
    E --> F{Columns correct?}
    F -->|No| G[Display column error]
    F -->|Yes| H[Validate records]
    H --> I{Validation errors?}
    I -->|Yes| J[Generate validation report]
    I -->|No| K[Create working CSV copy]
    K --> J
    J --> L([End])
    D --> L
    G --> L
```




