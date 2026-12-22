"""
Models for the tour app: destinations, packages, bookings, traveler notes, and messages.
"""
from django.db import models
from django.contrib.auth.models import User


class Destination(models.Model):
    """Model for tour destination with title, description and image."""
    title = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='destinations/')

    def __str__(self):
        return str(self.title)

class TourPackage(models.Model):
    """Model for tour package with name, price, description, and image."""
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    image = models.ImageField(upload_to='packages/')
    # duration = models.CharField(max_length=50)
    # location = models.CharField(max_length=100)

    def __str__(self):
        return str(self.name)

class ContactMessage(models.Model):
    """Model for storing contact form messages."""
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.name)

class Booking(models.Model):
    """Model for storing Booking form messages."""
    STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
        ('Completed', 'Completed'),
    ]
    DESTINATION_CHOICES = [
        ('', 'Select destination state'),
        ('Odisha', 'Odisha'),
        ('Tamil Nadu', 'Tamil Nadu'),
        ('Rajasthan', 'Rajasthan'),
        ('Goa', 'Goa'),
        ('Kerala', 'Kerala'),
        ('Uttar Pradesh', 'Uttar Pradesh'),
        ('Ladakh', 'Ladakh'),
        ('Jharkhand', 'Jharkhand'),
        ('West Bengal', 'West Bengal'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    tour_name = models.CharField(max_length=100)
    destination = models.CharField(
        max_length=100,
        choices=DESTINATION_CHOICES,
        default='',
    )
    booking_date = models.DateField()
    guests = models.PositiveIntegerField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Confirmed',
    )
    created_at = models.DateTimeField(auto_now_add=True)
    payment_status = models.CharField(max_length=20, default='Pending')
    payment_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    def __str__(self):
        return f"{self.user.username} - {self.tour_name}"


class TravelerNote(models.Model):
    """A public review submitted after a traveler completes a booked tour."""
    RATING_CHOICES = [
        (1, '1 star'),
        (2, '2 stars'),
        (3, '3 stars'),
        (4, '4 stars'),
        (5, '5 stars'),
    ]

    booking = models.OneToOneField(
        Booking,
        on_delete=models.CASCADE,
        related_name='traveler_note',
    )
    rating = models.PositiveSmallIntegerField(
        choices=RATING_CHOICES,
        blank=True,
        null=True,
    )
    note = models.TextField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.booking} - Traveler note"
