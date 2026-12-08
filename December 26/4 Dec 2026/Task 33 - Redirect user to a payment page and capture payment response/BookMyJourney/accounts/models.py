from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid
from django.conf import settings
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


class TourBooking(models.Model):

    PAYMENT_CHOICES = [
        ('cash', 'Cash'),
        ('upi', 'UPI'),
        ('card', 'Card'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    ]

    package = models.ForeignKey(
        TourPackage,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='tour_bookings'
    )

    booking_date = models.DateField()
    booking_time = models.TimeField()
    guests = models.PositiveIntegerField(default=1)

    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_CHOICES
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )


    created_at = models.DateTimeField(auto_now_add=True)
    
    razorpay_payment_id = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    razorpay_signature = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )
    razorpay_order_id = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.package.name} - {self.user.username}"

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