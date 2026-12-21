from django.shortcuts import render
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Application
from .serializers import ApplicationSerializer


class ApplicationListCreateView(generics.ListCreateAPIView):
    queryset = Application.objects.all().order_by('application_id')
    serializer_class = ApplicationSerializer


class ApplicationStatusUpdateView(APIView):

    def patch(self, request, application_id):
        try:
            application = Application.objects.get(
                application_id=application_id
            )
        except Application.DoesNotExist:
            return Response(
                {"error": "Application not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        new_status = request.data.get('status')

        if new_status not in ['pending', 'open', 'closed']:
            return Response(
                {"error": "Status must be pending, open, or closed"},
                status=status.HTTP_400_BAD_REQUEST
            )

        application.status = new_status
        application.save()

        return Response(
            ApplicationSerializer(application).data,
            status=status.HTTP_200_OK
        )

def recruiter_dashboard(request):
    return render(request, 'applications/dashboard.html')
