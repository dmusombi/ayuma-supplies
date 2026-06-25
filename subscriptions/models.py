from django.db import models
class Subscription(models.Model):
    user=models.CharField(max_length=150)
    plan=models.CharField(max_length=50)
