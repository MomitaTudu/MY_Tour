"""
Admin registrations for the tour app models.
"""
from django.contrib import admin
from .models import Booking, ContactMessage, Destination, TourPackage, TravelerNote

# Register your models here.

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    """Admin display for Booking model."""
    list_display = ('user', 'tour_name', 'booking_date', 'status', 'payment_status')
    list_editable = ('status',)
    list_filter = ('status', 'payment_status')
    search_fields = ('tour_name', 'user__username')


@admin.register(TravelerNote)
class TravelerNoteAdmin(admin.ModelAdmin):
    """Admin display for traveler notes."""
    list_display = ('booking', 'rating', 'created_at')
    search_fields = ('booking__tour_name', 'booking__user__username', 'note')
    readonly_fields = ('booking', 'note', 'created_at')


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    """Admin display for Destination model."""
    list_display = ('title',)
    search_fields = ('title',)

@admin.register(TourPackage)
class TourPackageAdmin(admin.ModelAdmin):
    """Admin display for TourPackage model."""
    list_display = ('name', 'price')
    search_fields = ('name',)

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    """Admin display for ContactMessage model."""
    list_display = ('name', 'email', 'created_at')
    readonly_fields = ('created_at',)
