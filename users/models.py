from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    class Roles(models.TextChoices):
        STUDENT = 'student', 'Student'
        TEACHER = 'teacher', 'Teacher'

    role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.STUDENT)

    def is_student(self) -> bool:
        return self.role == self.Roles.STUDENT

    def is_teacher(self) -> bool:
        return self.role == self.Roles.TEACHER

# Create your models here.
