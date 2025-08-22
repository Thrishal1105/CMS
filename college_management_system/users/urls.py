from django.urls import path
from .views import UserListView, UserDetailView, register, login_view, HODDashboardView, StaffDashboardView, StudentDashboardView  # Import your views

urlpatterns = [
    path('', UserListView.as_view(), name='user-list'),  # List all users
    path('<int:pk>/', UserDetailView.as_view(), name='user-detail'),  # User detail view
    path('register/', register, name='register'),  # Registration view
    path('login/', login_view, name='login'),  # Login view
    path('hod-dashboard/', HODDashboardView.as_view(), name='hod-dashboard'),  # HOD dashboard
    path('staff-dashboard/', StaffDashboardView.as_view(), name='staff-dashboard'),  # Staff dashboard
    path('student-dashboard/', StudentDashboardView.as_view(), name='student-dashboard'),  # Student dashboard
] 