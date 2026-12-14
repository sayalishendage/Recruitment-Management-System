from django.db import models


class Application(models.Model):
    application_id = models.CharField(max_length=30, unique=True)
    role = models.CharField(max_length=20)
    status = models.CharField(max_length=20)
    submitted_date = models.CharField(max_length=50)
    reviewer_role = models.CharField(max_length=20)

    def __str__(self):
        return self.application_id

