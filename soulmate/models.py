from django.db import models
class Soulmate(models.Model):
    name=models.CharField(max_length=150)
    location=models.CharField(max_length=150)
    about=models.CharField(max_length=160)
