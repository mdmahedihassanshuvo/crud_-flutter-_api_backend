from django.db import models

from department.models import Department


class Teacher(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    department = models.ForeignKey(
        Department, on_delete=models.CASCADE, related_name='teachers'
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
