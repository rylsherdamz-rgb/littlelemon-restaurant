from django.forms import ModelForm, DateInput
from .models import Booking


class BookingForm(ModelForm):
    class Meta:
        model = Booking
        fields = "__all__"
        widgets = {
            'reservation_date': DateInput(attrs={'type': 'date'}),
        }
