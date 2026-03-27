from django.db import models
# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=255)
    course = models.CharField(max_length=255)
    year_level = models.PositiveIntegerField(default=1)
    student_id = models.AutoField(primary_key=True)
    year_enrolled = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name