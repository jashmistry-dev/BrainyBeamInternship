
# Register your models here.
from django.contrib import admin
from .models import TourPackage,TourActivity, TourHotel

admin.site.register(TourPackage)
admin.site.register(TourActivity)
admin.site.register(TourHotel)