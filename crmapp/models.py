from django.db import models
from django.utils import timezone

class Product(models.Model):
    created_at = models.DateTimeField(default = timezone.now)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    zipcode= models.CharField(max_length=100)

    def __str__(self):
        return (f"{self.first_name} {self.last_name}")







    