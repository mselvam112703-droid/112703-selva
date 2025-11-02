from django.db import models

# Create your models here.

class mydemo(models.Model):
    name=models.CharField(max_length=78)
    age=models.IntegerField()

class myselva(models.Model):
    name=models.CharField(max_length=87)
    age=models.IntegerField()
    email=models.CharField(max_length=89)
    mobileno=models.IntegerField()
