from django.urls import path
from .views import AttendanceListView, AttendanceDetailView  # Import your views

urlpatterns = [
    path('', AttendanceListView.as_view(), name='attendance-list'),  # List all attendance records
    path('<int:pk>/', AttendanceDetailView.as_view(), name='attendance-detail'),  # Attendance detail view
] 