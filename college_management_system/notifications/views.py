from django.shortcuts import render
from django.views.generic import ListView, DetailView
from .models import Notification

# Create your views here.

class NotificationListView(ListView):
    model = Notification
    template_name = 'notification_list.html'

class NotificationDetailView(DetailView):
    model = Notification
    template_name = 'notification_detail.html'
