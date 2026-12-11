# David Chung, dwjchung@bu.edu
# admin file registers the models used

from django.contrib import admin

# Register your models here.
from .models import Service, Booking, Payment, Stylist

admin.site.register(Service)
admin.site.register(Booking)
admin.site.register(Payment)
admin.site.register(Stylist)