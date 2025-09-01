from django.db import models

# Create your models here.
class Task(models.Model): #create Task model with fields title and desciption
    title=models.CharField(max_length=200)
    description=models.TextField()

    def __str__(self):
        return self.title