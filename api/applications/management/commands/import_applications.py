import csv
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError

from applications.models import Application


class Command(BaseCommand):
    help = "Import application records from the original practice CSV file"

    def handle(self, *args, **kwargs):
        project_root = Path(__file__).resolve().parents[4]
        csv_file = project_root / "input" / "practice-data.csv"

        if not csv_file.exists():
            raise CommandError(f"CSV file not found: {csv_file}")

        required_fields = {
            "application_id",
            "role",
            "status",
            "submitted_date",
            "reviewer_role",
        }

        imported_count = 0

        with csv_file.open("r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames or not required_fields.issubset(reader.fieldnames):
                raise CommandError("CSV file is missing required columns.")

            for row in reader:
                Application.objects.update_or_create(
                    application_id=row["application_id"],
                    defaults={
                        "role": row["role"],
                        "status": row["status"],
                        "submitted_date": row["submitted_date"],
                        "reviewer_role": row["reviewer_role"],
                    },
                )
                imported_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully imported {imported_count} application records."
            )
        )