

# Create your models here.
from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=100)
    seat_number = models.CharField(max_length=10)
    hours = models.CharField(max_length=10)
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.name