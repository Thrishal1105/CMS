from django.shortcuts import render
from django.views.generic import ListView, DetailView
from .models import Marks

# Create your views here.

class MarksListView(ListView):
    model = Marks
    template_name = 'marks_list.html'

class MarksDetailView(DetailView):
    model = Marks
    template_name = 'marks_detail.html'
