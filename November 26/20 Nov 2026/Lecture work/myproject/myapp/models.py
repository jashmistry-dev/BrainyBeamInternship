from django.db import models
from decimal import Decimal

# Create your models here.
class TravelPackage (models.Model):
    title=models.CharField(max_length=200)
    destination=models.CharField(max_length=200)
    price=models.DecimalField(
        max_digits=16, 
        decimal_places=2, 
        default=Decimal('0.00')
    )
    duration_days=models.IntegerField(default=1)
    is_available=models.BooleanField(default=False)
