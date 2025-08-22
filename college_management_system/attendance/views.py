from django.shortcuts import render
from django.views.generic import ListView, DetailView
from .models import Attendance

# Create your views here.

class AttendanceListView(ListView):
    model = Attendance
    template_name = 'attendance_list.html'

class AttendanceDetailView(DetailView):
    model = Attendance
    template_name = 'attendance_detail.html'
