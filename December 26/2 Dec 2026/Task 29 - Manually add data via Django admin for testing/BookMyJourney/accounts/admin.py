
# Register your models here.
from django.contrib import admin
from .models import TourPackage,TourActivity, TourHotel
from .models import TourPackage, TourActivity, TourHotel, TourPage,TourBooking

admin.site.register(TourPackage)
admin.site.register(TourActivity)
admin.site.register(TourHotel)
admin.site.register(TourPage)
admin.site.register(TourBooking)