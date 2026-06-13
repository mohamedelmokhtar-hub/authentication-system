from django.db import models
from django.contrib.auth.models import User


# Create your models here.

class Task(models.Model):
    title=models.CharField(max_length=100)
    author=models.ForeignKey(User,related_name='Tasks',on_delete=models.CASCADE)
    comleted=models.BooleanField(default=False)
    def __str__(self):
        return self.title