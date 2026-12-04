from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid
# Create your models here.
class MyUser(AbstractUser):
    phone_number = models.CharField(max_length=15)
    reset_token = models.UUIDField(
        null=True,
        blank=True,
        unique=True
    )
    

class TourPackage(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration_days = models.PositiveIntegerField()
    is_available = models.BooleanField(default=True)
    image = models.ImageField(
        upload_to='tour_packages/',
        blank=True,
        null=True
    )
    def __str__(self):
        return self.name
        

class TourPage(models.Model):
    package = models.ForeignKey(
        TourPackage,
        on_delete=models.CASCADE,
        related_name='pages'
    )

    image = models.ImageField(
        upload_to='tour_packages/gallery/'
    )

    def __str__(self):
        return f"{self.package.name} - Image"


class TourActivity(models.Model):
    package = models.ForeignKey(
        TourPackage,
        on_delete=models.CASCADE,
        related_name='activities'
    )
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class TourHotel(models.Model):
    package = models.ForeignKey(
        TourPackage,
        on_delete=models.CASCADE,
        related_name='hotels'
    )
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name