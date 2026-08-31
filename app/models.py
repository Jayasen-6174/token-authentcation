from django.db import models

# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()

    def __str__(self):
        return self.name


class MovieModel(models.Model):
    title = models.CharField(max_length= 200)
    descriptiom = models.CharField(max_length= 200)

    def __str__(self):
        return self.title