from django.urls import path

from .views import (
    ApplicationListCreateView,
    ApplicationStatusUpdateView
)

urlpatterns = [
    path(
        'applications/',
        ApplicationListCreateView.as_view(),
        name='application-list-create'
    ),
    path(
        'applications/<str:application_id>/status/',
        ApplicationStatusUpdateView.as_view(),
        name='application-status-update'
    ),
]
