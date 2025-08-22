from django.db import models
from users.models import CustomUser  # Import the CustomUser model

class Marks(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    score = models.IntegerField()






