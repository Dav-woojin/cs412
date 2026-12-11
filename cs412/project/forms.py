# David Chung, dwjchung@bu.edu
# This is our forms.py file where I define the class for updating a post form based on the model form from models

from django import forms
from .models import *

class UpdateBookingForm(forms.ModelForm):
    # form for reserving a booking slot
    class Meta:
        model = Booking
        fields = ['booking_desc', 'email', 'service', 'stylist']