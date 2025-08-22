from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models



# Create your models here.



class CustomUser(AbstractUser):

    ROLE_CHOICES = [

        ('HOD', 'HOD'),

        ('Staff', 'Staff'),

        ('Student', 'Student'),

    ]

    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

    groups = models.ManyToManyField(

        Group,

        related_name='customuser_groups',

        blank=True,

    )

    user_permissions = models.ManyToManyField(

        Permission,

        related_name='customuser_permissions',

        blank=True,

    )



class HOD(models.Model):

    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)



class Staff(models.Model):

    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)



class Student(models.Model):

    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)


