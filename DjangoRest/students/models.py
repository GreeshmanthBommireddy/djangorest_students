from django.db import models

# Create your models here.
class students(models.Model):
    student_name = models.CharField(max_length=100)
    students_rollno = models.CharField(max_length=10)
    student_spi = models.CharField(max_length=30)
    