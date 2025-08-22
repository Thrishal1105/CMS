from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView, TemplateView
from .models import CustomUser
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

# Create your views here.

class UserListView(ListView):
    model = CustomUser
    template_name = 'user_list.html'

class UserDetailView(DetailView):
    model = CustomUser
    template_name = 'user_detail.html'

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Automatically log in the user after registration
            return redirect('user-list')  # Redirect to user list or dashboard
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)  # Log in the user
            # Redirect based on user role
            if user.role == 'HOD':
                return redirect('hod-dashboard')
            elif user.role == 'Staff':
                return redirect('staff-dashboard')
            elif user.role == 'Student':
                return redirect('student-dashboard')
            else:
                return redirect('user-list')  # Fallback to user list
    else:
        form = AuthenticationForm()
    return render(request, 'registration/login.html', {'form': form})

class HODDashboardView(TemplateView):
    template_name = 'hod_dashboard.html'  # Create this template

class StaffDashboardView(TemplateView):
    template_name = 'staff_dashboard.html'  # Create this template

class StudentDashboardView(TemplateView):
    template_name = 'student_dashboard.html'  # Create this template
