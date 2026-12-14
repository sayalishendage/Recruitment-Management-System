from rest_framework import serializers
from .models import Application


class ApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = [
            'application_id',
            'role',
            'status',
            'submitted_date',
            'reviewer_role'
        ]
