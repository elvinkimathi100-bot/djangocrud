from django.db import models

# Create your models here.
class Student(models.Model):
    firstname = models.CharField(max_length=10)
    lastname = models.CharField(max_length=10)
    course = models.CharField(max_length=100)
    age = models.IntegerField()
    grade = models.CharField(max_length=10)

    def __str__(self):
        return f'{self.firstname} studying {self.course}'
    