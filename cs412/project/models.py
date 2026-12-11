# David Chung, dwjchung@bu.edu
# models file just defines the different models we need

from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Service(models.Model):
    # Service model defines which service it is: haircut, perm, blowdry, etc
    type = models.TextField()
    duration = models.TextField()
    paySetting = models.TextField()

    def __str__(self):
        #tostring method for service
        return f'{self.type}'

class Stylist(models.Model):
    # stylist model just defines which stylist it is
    name = models.TextField()

    def __str__(self):
        #tostring method for stylist
        return f'{self.name}'

class Booking(models.Model):
    # booking model is the main model, defines description, which user it belongs to, email, and more
    booking_desc = models.TextField(blank = True)
    user = models.ForeignKey(User, on_delete = models.CASCADE, null = True, blank = True)
    email = models.TextField(blank = True)
    service = models.ForeignKey(Service, on_delete= models.CASCADE, null = True, blank = True)
    stylist = models.ForeignKey(Stylist, on_delete = models.CASCADE, null = True, blank = True)
    time = models.DateTimeField()
    is_booked = models.BooleanField(default=False)


    def __str__(self):
        #tostring method for booking
        return f'{self.booking_desc} by {self.user}, email {self.email}, at {self.time}'

class Payment(models.Model):
    # payment model describes the details of the payment transactions
    price = models.TextField()
    user = models.ForeignKey(User, on_delete = models.CASCADE)
    transaction_time = models.DateTimeField(auto_now = False)

    def __str__(self):
        #tostring method for payment
        return f'{self.price} by {self.user}'
