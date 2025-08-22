from django.urls import path
from .views import MarksListView, MarksDetailView  # Import your views

urlpatterns = [
    path('', MarksListView.as_view(), name='marks-list'),  # List all marks
    path('<int:pk>/', MarksDetailView.as_view(), name='marks-detail'),  # Marks detail view
] 