from django.urls import path
from .views import NotificationListView, NotificationDetailView  # Import your views

urlpatterns = [
    path('', NotificationListView.as_view(), name='notification-list'),  # List all notifications
    path('<int:pk>/', NotificationDetailView.as_view(), name='notification-detail'),  # Notification detail view
] 