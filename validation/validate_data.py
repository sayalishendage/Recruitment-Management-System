import csv
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

input_filename = sys.argv[1] if len(sys.argv) > 1 else "practice-data.csv"

INPUT_FILE = BASE_DIR / "input" / input_filename
OUTPUT_FILE = BASE_DIR / "output" / "working-data.csv"
REPORT_FILE = BASE_DIR / "validation" / "validation-results.csv"

REQUIRED_COLUMNS = [
    "application_id",
    "role",
    "status",
    "submitted_date",
    "reviewer_role"
]

ALLOWED_VALUES = {
    "role": ["owner", "agent", "requester"],
    "status": ["pending", "open", "closed"],
    "reviewer_role": ["recruiter", "viewer"]
}


def validate_data():

    errors = []
    warnings = []
    report_rows = []

    # Remove old working copy
    if OUTPUT_FILE.exists():
        OUTPUT_FILE.unlink()

    if not INPUT_FILE.exists():
        message = f"{input_filename} not found!"
        errors.append(message)
        report_rows.append(["", "ERROR", message])

    else:
        with open(INPUT_FILE, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames != REQUIRED_COLUMNS:
                message = "CSV columns do not match expected columns."
                errors.append(message)
                report_rows.append(["", "ERROR", message])
                report_rows.append(["", "INFO", f"Found columns: {reader.fieldnames}"])

            else:
                rows = list(reader)

                if not rows:
                    message = "Dataset is empty."
                    errors.append(message)
                    report_rows.append(["", "ERROR", message])

                application_ids = set()

                for row_number, row in enumerate(rows, start=2):

                    for column in REQUIRED_COLUMNS:
                        value = (row.get(column) or "").strip()

                        if not value:
                            message = f"Row {row_number}: {column} is empty."
                            errors.append(message)
                            report_rows.append([row_number, "ERROR", message])

                    application_id = (row.get("application_id") or "").strip()

                    if application_id:
                        if application_id in application_ids:
                            message = f"Row {row_number}: duplicate application ID."
                            errors.append(message)
                            report_rows.append([row_number, "ERROR", message])

                        application_ids.add(application_id)

                    for column, allowed_values in ALLOWED_VALUES.items():
                        value = (row.get(column) or "").strip()

                        if value and value not in allowed_values:
                            message = f"Row {row_number}: invalid {column}: {value}"
                            errors.append(message)
                            report_rows.append([row_number, "ERROR", message])

                    submitted_date = (row.get("submitted_date") or "").strip()

                    if submitted_date.startswith("Submitted Date"):
                        message = f"Row {row_number}: submitted_date is a placeholder."
                        warnings.append(message)
                        report_rows.append([row_number, "WARNING", message])

    if not report_rows:
        report_rows.append(["", "INFO", "No validation issues found."])

    with open(REPORT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["row_number", "severity", "message"])
        writer.writerows(report_rows)

    print("\nDATA VALIDATION REPORT")
    print("----------------------")

    if INPUT_FILE.exists() and "rows" in locals():
        print("Total records:", len(rows))
    else:
        print("Total records: 0")

    print("Errors:", len(errors))
    print("Warnings:", len(warnings))

    for error in errors:
        print("ERROR:", error)

    for warning in warnings:
        print("WARNING:", warning)

    if not errors:
        with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=REQUIRED_COLUMNS)
            writer.writeheader()
            writer.writerows(rows)

        print("\nWorking copy created successfully!")
        print("Location:", OUTPUT_FILE)
    else:
        print("\nWorking copy not created because errors were found.")

    print("Validation report saved:", REPORT_FILE)


if __name__ == "__main__":
    validate_data()
