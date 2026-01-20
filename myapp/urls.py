"""
URL configuration for myapp.
"""
from django.urls import path
from .views import StudentListView, StudentDetailView, health_check

urlpatterns = [
    path('students', StudentListView.as_view(), name='student-list'),
    path('students/<int:student_id>', StudentDetailView.as_view(), name='student-detail'),
    path('health', health_check, name='health-check'),
]

