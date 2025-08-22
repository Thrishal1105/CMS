from django.contrib import admin
from .models import CustomUser, HOD, Staff, Student

# Register your models here.
admin.site.register(CustomUser)
admin.site.register(HOD)
admin.site.register(Staff)
admin.site.register(Student)
