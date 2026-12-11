# David Chung, dwjchung@bu.edu
# views.py file defines the behavior of app

from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from django.contrib.auth.forms import UserCreationForm
from .models import Service, Booking, Payment
from .forms import *
from django.urls import reverse
from datetime import datetime, timedelta
from django.shortcuts import render
from django.utils import timezone
from django.http import JsonResponse
from django.urls import reverse
from django.utils import timezone
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.

# this is FullCalendar javascript library code
durations = timedelta(minutes=30)

def event_feed(request):
    # define event feed function
    if request.user.is_superuser:
        # admin gets special permissions and sees all booked slots as well as who booked them
        slots = Booking.objects.all()
    else:
        # customers only get to see unbooked times
        slots = Booking.objects.filter(is_booked=False, time__gte=timezone.now())

    events = []
    # list of events that jsonresponse eventually will take
    for b in slots:
        # convert each booking object into an event
        start = timezone.localtime(b.time)
        event = {
            "id": b.pk,
            "start": start,
            "end": (start + durations).isoformat(),
            # booking pk, startime and endtime
            }
        if b.is_booked:
            # if it is booked (then admin should only be seeing this!) we show the service along with the email its been booked by
            event["title"] = f"{b.service} is booked by {b.email}"
            event["color"] = "maroon"
        else:
            # if it is not booked, then we just say its available for the user
            event["title"] = "Available" 
            event["color"] = "sage"
            event["url"] = reverse("update_booking", args=[b.pk])
            # calls update_booking if user clicks on this event
        events.append(event)
    # safe needs to be false because we are making a list and not a dictionary, which safe=True typically assumes
    return JsonResponse(events, safe=False)


class HomePage(TemplateView):
    # homepage view is for the home template
    template_name = "project/home.html"

    def get_context_data(self, **kwargs):
        # on the homepage, i want to display the services and stylists available so we give that as context
        context = super().get_context_data(**kwargs)
        context["services"] = Service.objects.all()
        context["stylists"] = Stylist.objects.all()
        return context

class CreateUser(CreateView):
    # create user class just uses Django's user creation as a default
    form_class = UserCreationForm
    template_name = "project/create_account.html"

    def form_valid(self, form):
        # our form valid will log in the user once they create their account
        user = form.save()
        login(self.request, user)
        return super().form_valid(form)
    
    def get_success_url(self):
        # once they create their account, they can go right ahead to looking at bookings
        return reverse("bookings_all")

class CancelBookingView(LoginRequiredMixin, UpdateView):
    # cancel booking view is NOT actually deleting the booking object, but rather updating it to clear the user, email and isbooked check
    model = Booking
    template_name = "project/cancel_booking.html"
    form_class = UpdateBookingForm
    context_object_name = "booking"

    def get_queryset(self):
        # we should only be seeing the bookings for a logged in user
        return Booking.objects.filter(user=self.request.user, is_booked=True)

    def form_valid(self, form):
        # this is where we will clear the data that the user input for booking
        form.instance.user = None
        form.instance.email = ""
        form.instance.service = None
        form.instance.booking_desc = ""
        form.instance.is_booked = False
        return super().form_valid(form)

    def get_success_url(self):
        # once this "deletion" happens, they can just go back to seeing their booking
        return reverse("profile")

class BookingListView(ListView):
    # BookingListView is dedicated to showing all bookings
    model = Booking
    template_name = "project/bookings_all.html"
    context_object_name = "bookings"

class UserProfileView(LoginRequiredMixin, DetailView):
    # this is just a view to show the user profile and their bookings
    model = User
    template_name = "project/userprofile.html"

    def get_object(self):
        # make sure to get the current user
        return self.request.user

    def get_context_data(self, **kwargs):
        # get all the bookings of a user and sort them
        context = super().get_context_data(**kwargs)
        bookings = (Booking.objects.filter(user=self.request.user, is_booked=True)).filter(user=self.request.user, is_booked=True).order_by("time")
        context["bookings"] = bookings
        return context

class UpdateBookingView(UpdateView):
    # UpdateBookingView is where the user will reserve an available booking, not create one, the bookings should all be premade
    model = Booking
    form_class = UpdateBookingForm
    template_name = "project/update_booking.html"

    def get_context_data(self, **kwargs):
        # get context just grabs out current booking
        context = super().get_context_data(**kwargs)
        booking = self.object
        return context
    
    def form_valid(self, form):
        # form valid makes sure to set isbooked true for a booking, and attach the form user to the current user
        form.instance.is_booked = True
        if self.request.user.is_authenticated:
            form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        # redirect to confirmation for booking
        return reverse("booking_confirmation", kwargs={"pk": self.object.pk})
    

class BookingConfirnmationView(DetailView):
    # booking confirmation just gives template
    model = Booking
    template_name = "project/booking_confirmation.html"
    context_object_name = "booking"
