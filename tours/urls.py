"""
URL configuration for the tours app's public pages.
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('destination/', views.destination, name='destination'),
    path('destinations/<slug:slug>/', views.destination_detail, name='destination_detail'),
    path('tour-packages/', views.tour_packages, name='tour_packages'),
    path('travel-ideas/', views.travel_ideas, name='travel_ideas'),
    path('trip-planning-guide/', views.trip_planning_guide, name='trip_planning_guide'),
    path('traveler-notes/', views.traveler_notes, name='traveler_notes'),
    path('faq/', views.faq, name='faq'),
    path('contact/', views.contact, name='contact'),
    path('book/', views.book_tour, name='book_tour'),
    path('cancel/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),
    path('booking/<int:booking_id>/note/',views.write_traveler_note,name='write_traveler_note'),
    path('payment/<int:booking_id>/', views.payment_view, name='payment'),
]
