"""
Views for the tours app: destinations, tour packages, bookings, reviews, and contact.
"""
from decimal import Decimal
from django.shortcuts import render, redirect
from django.shortcuts import get_object_or_404
from django.http import Http404
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from django.utils import timezone
from django.utils.dateparse import parse_date
from django.views.decorators.http import require_http_methods
from .forms import BookingForm, ContactForm, TravelerNoteForm
from .models import Booking, TravelerNote
from .catalog import (
    BOOKING_PACKAGES_BY_DESTINATION,
    DESTINATION_DETAILS,
    DESTINATION_STATES,
    EXPERIENCES,
    TOUR_PACKAGES,
)

def _latest_traveler_notes(destination=None):
    notes = TravelerNote.objects.select_related(
        'booking__user'
    ).order_by('-created_at')
    if destination:
        notes = notes.filter(booking__destination=destination)
    return notes[:12]


def home(request):
    """Render the home page."""
    return render(request, 'tours/home.html', {
        'traveler_notes': _latest_traveler_notes(),
    })

def about(request):
    """Render the about_us page."""
    return render(request, 'tours/about_us.html', {
        'traveler_notes': _latest_traveler_notes(),
    })

def destination(request):
    """Render the destination page."""
    return render(request, 'tours/destination.html', {
        'traveler_notes': _latest_traveler_notes(),
        'experiences': EXPERIENCES,
        'destinations': DESTINATION_STATES,
    })


def destination_detail(request, slug):
    """Show a destination overview with packages for its state."""
    details = DESTINATION_DETAILS.get(slug)
    if details is None:
        raise Http404('Destination not found')
    details = {**details, 'slug': slug}
    details['packages'] = [
        package for package in TOUR_PACKAGES
        if package['destination'] == details['state']
    ]
    return render(request, 'tours/destination_detail.html', {
        'destination': details,
        'traveler_notes': _latest_traveler_notes(details['state']),
    })

def tour_packages(request):
    """Render the tour_packages page."""
    query = request.GET
    requested_destination = query.get('destination', '').strip()
    requested_experience = query.get('experience', '').strip()
    search_performed = bool(query)
    search_errors = []

    selected_destination = requested_destination
    valid_destinations = set(BOOKING_PACKAGES_BY_DESTINATION)
    if requested_destination and requested_destination not in valid_destinations:
        selected_destination = ''
        if requested_destination:
            search_errors.append('Please select a destination from the list.')

    valid_experiences = {item['slug'] for item in EXPERIENCES}
    selected_experience = requested_experience if requested_experience in valid_experiences else ''
    if requested_experience and not selected_experience:
        search_errors.append('Please select a valid trip experience.')

    packages = [
        package for package in TOUR_PACKAGES
        if (not selected_destination or package['destination'] == selected_destination)
        and (not selected_experience or package['experience'] == selected_experience)
    ]

    depart_raw = query.get('depart_date', '').strip()
    return_raw = query.get('return_date', '').strip()
    depart_date = parse_date(depart_raw) if depart_raw else None
    return_date = parse_date(return_raw) if return_raw else None

    if depart_raw and depart_date is None:
        search_errors.append('Enter a valid departure date.')
    elif depart_date and depart_date < timezone.localdate():
        search_errors.append('Departure date cannot be in the past.')

    if return_raw and return_date is None:
        search_errors.append('Enter a valid return date.')
    elif return_date and return_date < timezone.localdate():
        search_errors.append('Return date cannot be in the past.')

    if depart_date and return_date and return_date < depart_date:
        search_errors.append('Return date must be on or after the departure date.')

    return render(request, 'tours/tour_package.html', {
        'packages': packages,
        'selected_destination': selected_destination,
        'selected_experience': selected_experience,
        'experiences': EXPERIENCES,
        'destinations': DESTINATION_STATES,
        'experience_title': next(
            (item['title'] for item in EXPERIENCES if item['slug'] == selected_experience),
            '',
        ),
        'search_performed': search_performed,
        'search_errors': search_errors,
        'search_depart_date': depart_date,
        'search_return_date': return_date,
        'traveler_notes': _latest_traveler_notes(selected_destination),
    })

def travel_ideas(request):
    """Show a collection of practical ideas for planning an India trip."""
    return render(request, 'tours/travel_ideas.html')

def trip_planning_guide(request):
    """Show guidance for choosing a region, pacing a trip, and preparing to go."""
    return render(request, 'tours/trip_planning_guide.html')

def traveler_notes(request):
    """Render traveler notes."""
    return render(request, 'tours/reviews.html', {
        'traveler_notes': _latest_traveler_notes(),
    })

def faq(request):
    """Render answers to common trip planning and booking questions."""
    return render(request, 'tours/faq.html')

def contact(request):
    """Render the contact page."""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your message has been sent!")
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'tours/contact_us.html', {'form': form})

@login_required
def book_tour(request):
    """Render the book_tours page."""
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.save()
            messages.success(request, 'Your tour booking has been saved. You can track its status below.')
            return redirect('profile')
    else:
        form = BookingForm(initial={
            'destination': request.GET.get('destination', ''),
            'tour_name': request.GET.get('tour_name', ''),
        })
    return render(request, 'tours/booking.html', {
        'form': form,
        'packages_by_destination': BOOKING_PACKAGES_BY_DESTINATION,
    })

@login_required
def cancel_booking(request, booking_id):
    """Render the cancel_booking page."""
    booking = get_object_or_404(
        Booking.objects.exclude(status__in=['Cancelled', 'Completed']),
        id=booking_id,
        user=request.user,
    )
    booking.status = 'Cancelled'
    booking.save()
    messages.success(request, "Booking cancelled successfully.")
    return redirect('profile')


@login_required
@require_http_methods(["GET", "POST"])
def write_traveler_note(request, booking_id):
    """Let the owner of a completed booking submit one public review."""
    booking = get_object_or_404(
        Booking,
        id=booking_id,
        user=request.user,
        status='Completed',
    )
    if TravelerNote.objects.filter(booking=booking).exists():
        messages.info(request, "You have already reviewed this tour.")
        return redirect('profile')

    if request.method == 'POST':
        form = TravelerNoteForm(request.POST)
        if form.is_valid():
            traveler_note = form.save(commit=False)
            traveler_note.booking = booking
            traveler_note.save()
            messages.success(request, "Your review has been published.")
            return redirect('profile')
    else:
        form = TravelerNoteForm()

    return render(request, 'tours/traveler_note_form.html', {
        'booking': booking,
        'form': form,
    })


@login_required
def payment_view(request, booking_id):
    """Record a demo payment without collecting or processing card details."""
    booking = get_object_or_404(
        Booking.objects.exclude(status__in=['Cancelled', 'Completed']),
        id=booking_id,
        user=request.user,
    )

    if booking.payment_status == 'Paid':
        messages.info(request, "This booking is already marked as paid.")
        return redirect('profile')

    package = next(
        (item for item in TOUR_PACKAGES if item['name'] == booking.tour_name),
        None,
    )
    if package is None:
        messages.error(request, "A payment total could not be found for this tour.")
        return redirect('profile')

    payment_amount = Decimal(str(package['price'])) * booking.guests

    if request.method == 'POST':
        booking.payment_status = 'Paid'
        booking.payment_amount = payment_amount
        booking.save(update_fields=['payment_status', 'payment_amount'])

        if request.user.email:
            send_mail(
                subject='MY TOUR - Demo Payment Recorded',
                message=(
                    f"Dear {request.user.username},\n\n"
                    f"Your demo payment of ₹{payment_amount} for the tour "
                    f"{booking.tour_name} was recorded.\n\n"
                    "No real payment was processed.\n\n- MY TOUR Team"
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[request.user.email],
                fail_silently=True,
            )

        messages.success(request, "Demo payment recorded. No real charge was made.")
        return redirect('profile')

    return render(request, 'tours/payment.html', {
        'booking': booking,
        'payment_amount': payment_amount,
    })
