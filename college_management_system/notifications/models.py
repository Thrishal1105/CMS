from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models
from users.models import CustomUser  # Import the CustomUser model

# Create your models here.

class Notification(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ('HOD', 'HOD'),
        ('Staff', 'Staff'),
        ('Student', 'Student'),
    ]

    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

    groups = models.ManyToManyField(
        Group,
        related_name='notifications_user_groups',
        blank=True,
    )
    user_permissions = models.ManyToManyField(
        Permission,
        related_name='notifications_user_permissions',
        blank=True,
    )

class HOD(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)

class Staff(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)

class Student(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)






