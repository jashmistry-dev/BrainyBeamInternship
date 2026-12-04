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
    