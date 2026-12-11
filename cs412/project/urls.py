# David Chung, dwjchung@bu.edu
# urls.py file defines all the paths we need

from django.urls import path
from .views import *

from django.contrib.auth import views as auth_views

urlpatterns = [
    # basic url paths
    path('', HomePage.as_view(), name = "home"),
    path('home', HomePage.as_view(), name = "home"),
    path('bookings', BookingListView.as_view(), name = "bookings_all"),
    path('booking/<int:pk>/update', UpdateBookingView.as_view(), name = "update_booking"),
    path('booking_confirmation/<int:pk>', BookingConfirnmationView.as_view(), name = "booking_confirmation"),

    # the bookings/events path will generate the JSON info needed for calendar
    path("bookings/events", event_feed, name="event_feed"),

    # paths that handle login/logout, user rlated stuff and cancel booking
    path('login/', auth_views.LoginView.as_view(template_name = "project/login.html"), name = "login"),
    path('logout/', auth_views.LogoutView.as_view(next_page="bookings_all"), name='logout'),
    path('createuser/', CreateUser.as_view(), name = "create_user"),
    path("profile/", UserProfileView.as_view(), name="profile"),
    path('booking/<int:pk>/cancel', CancelBookingView.as_view(), name="cancel_booking"),
]