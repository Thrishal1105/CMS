from django.db import models
from users.models import CustomUser  # Import the CustomUser model

# Create your models here.

class Attendance(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.BooleanField(default=False)






