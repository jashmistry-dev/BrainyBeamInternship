from django import forms
from .models import TourBooking


class TourBookingForm(forms.ModelForm):

    class Meta:
        model = TourBooking

        fields = [
            'booking_date',
            'booking_time',
            'guests',
            'payment_method'
        ]

        widgets = {
            'booking_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'booking_time': forms.TimeInput(
                attrs={'type': 'time'}
            ),
            'guests': forms.NumberInput(
                attrs={'min': 1}
            ),
        }