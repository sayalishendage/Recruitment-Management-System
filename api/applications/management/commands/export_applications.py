import csv
from pathlib import Path

from django.core.management.base import BaseCommand

from applications.models import Application


class Command(BaseCommand):
    help = "Export application records to a CSV file"

    def handle(self, *args, **kwargs):
        project_root = Path(__file__).resolve().parents[4]
        output_dir = project_root / "output"
        output_dir.mkdir(exist_ok=True)

        csv_file = output_dir / "api-working-data.csv"

        fields = [
            "application_id",
            "role",
            "status",
            "submitted_date",
            "reviewer_role",
        ]

        applications = Application.objects.all().order_by("application_id")

        with csv_file.open("w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()

            for application in applications:
                writer.writerow({
                    "application_id": application.application_id,
                    "role": application.role,
                    "status": application.status,
                    "submitted_date": application.submitted_date,
                    "reviewer_role": application.reviewer_role,
                })

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully exported {applications.count()} records to {csv_file}"
            )
        )
