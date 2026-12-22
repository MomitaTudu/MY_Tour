from datetime import timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Booking, TravelerNote

class AboutPageContentTests(TestCase):
    def test_home_and_about_pages_show_their_current_content_without_page_images(self):
        home_response = self.client.get(reverse("home"))
        about_response = self.client.get(reverse("about"))

        self.assertEqual(home_response.status_code, 200)
        self.assertEqual(about_response.status_code, 200)
        self.assertContains(home_response, "Your India Trip, Easier to Plan")
        self.assertContains(home_response, "Plan a Trip With MYTOUR")
        self.assertContains(about_response, "About MYTOUR")
        self.assertContains(about_response, "One place to compare trips across India")
        self.assertContains(about_response, "On This Site")
        self.assertContains(about_response, "Tools for planning your trip")
        self.assertContains(about_response, "Destination Guides")
        self.assertContains(about_response, "Package Search")
        self.assertContains(about_response, "Traveler Account")
        for response in (home_response, about_response):
            self.assertContains(response, "mytour-logo.svg", html=False)
            self.assertNotContains(response, ".png", html=False)
            self.assertNotContains(response, ".jpg", html=False)


class TourPackageSearchTests(TestCase):
    def test_search_filters_packages_by_destination_and_shows_requested_dates(self):
        depart_date = timezone.localdate() + timedelta(days=5)
        return_date = depart_date + timedelta(days=3)
        response = self.client.get(
            reverse("tour_packages"),
            {
                "destination": "Goa",
                "depart_date": depart_date.isoformat(),
                "return_date": return_date.isoformat(),
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Goa Beach &amp; Fort Escape")
        self.assertNotContains(response, "Jaipur Heritage Tour")
        self.assertContains(response, depart_date.strftime("%d %b %Y"))
        self.assertContains(response, "availability is not confirmed")

    def test_uttar_pradesh_search_includes_both_matching_packages(self):
        response = self.client.get(
            reverse("tour_packages"),
            {"destination": "Uttar Pradesh"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Agra Taj Mahal Escape")
        self.assertContains(response, "Varanasi Cultural Tour")
        self.assertNotContains(response, "Goa Beach &amp; Fort Escape")

    def test_search_reports_past_dates(self):
        past_date = timezone.localdate() - timedelta(days=1)
        response = self.client.get(
            reverse("tour_packages"),
            {
                "destination": "Goa",
                "depart_date": past_date.isoformat(),
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Departure date cannot be in the past.")

    def test_search_rejects_return_date_before_departure(self):
        depart_date = timezone.localdate() + timedelta(days=5)
        return_date = depart_date - timedelta(days=1)
        response = self.client.get(
            reverse("tour_packages"),
            {
                "destination": "Goa",
                "depart_date": depart_date.isoformat(),
                "return_date": return_date.isoformat(),
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            "Return date must be on or after the departure date.",
        )


class BookingPageTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="traveler",
            password="StrongPass!234",
        )
        self.client.force_login(self.user)

    def test_booking_page_renders_labeled_fields_for_signed_in_user(self):
        response = self.client.get(reverse("book_tour"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Book Your Tour")
        self.assertContains(response, "Tour package")
        self.assertContains(response, "Destination state")
        self.assertContains(response, '<select name="destination"', html=False)
        self.assertContains(response, "Select destination state")
        self.assertContains(response, "Rajasthan")
        self.assertNotContains(response, '<option value="Assam">', html=False)
        self.assertContains(response, "Preferred travel date")
        self.assertContains(
            response,
            f'min="{timezone.localdate().isoformat()}"',
            html=False,
        )
        self.assertContains(response, "Number of travelers")

    def test_booking_saves_destination_state(self):
        response = self.client.post(
            reverse("book_tour"),
            {
                "tour_name": "Jaipur Heritage Tour",
                "destination": "Rajasthan",
                "booking_date": timezone.localdate().isoformat(),
                "guests": 2,
            },
        )

        self.assertEqual(response.status_code, 302)
        booking = Booking.objects.get(user=self.user)
        self.assertEqual(booking.destination, "Rajasthan")
        self.assertEqual(booking.tour_name, "Jaipur Heritage Tour")

    def test_booking_rejects_package_from_another_destination(self):
        response = self.client.post(
            reverse("book_tour"),
            {
                "tour_name": "Jaipur Heritage Tour",
                "destination": "Goa",
                "booking_date": timezone.localdate().isoformat(),
                "guests": 2,
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Select a valid choice")
        self.assertFalse(Booking.objects.filter(user=self.user).exists())

    def test_booking_rejects_a_past_travel_date(self):
        past_date = (timezone.localdate() - timedelta(days=1)).isoformat()
        response = self.client.post(
            reverse("book_tour"),
            {
                "tour_name": "Jaipur Heritage Tour",
                "destination": "Rajasthan",
                "booking_date": past_date,
                "guests": 2,
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Choose today or a future date.")
        self.assertFalse(Booking.objects.filter(user=self.user).exists())

    def test_payment_page_shows_booking_summary_and_demo_notice(self):
        booking = Booking.objects.create(
            user=self.user,
            tour_name="Jaipur Heritage Tour",
            destination="Rajasthan",
            booking_date=timezone.localdate(),
            guests=2,
        )

        response = self.client.get(
            reverse("payment", kwargs={"booking_id": booking.pk})
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Jaipur Heritage Tour")
        self.assertContains(response, "Rajasthan")
        self.assertContains(response, "demo checkout only")
        self.assertContains(response, "do not enter real card details")


class TravelerNoteTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="note-traveler",
            password="StrongPass!234",
            first_name="Asha",
        )
        self.booking = Booking.objects.create(
            user=self.user,
            tour_name="Jaipur Heritage Tour",
            destination="Rajasthan",
            booking_date=timezone.localdate() - timedelta(days=1),
            guests=2,
            status="Completed",
        )
        self.client.force_login(self.user)

    def test_completed_traveler_can_publish_one_note_visible_on_site(self):
        response = self.client.post(
            reverse("write_traveler_note", kwargs={"booking_id": self.booking.pk}),
            {"note": "Our guide made Jaipur history come alive."},
        )

        self.assertRedirects(response, reverse("profile"))
        traveler_note = TravelerNote.objects.get(booking=self.booking)
        self.assertEqual(
            traveler_note.note,
            "Our guide made Jaipur history come alive.",
        )
        self.assertContains(
            self.client.get(reverse("profile")),
            "Our guide made Jaipur history come alive.",
        )
        traveler_notes_response = self.client.get(reverse("traveler_notes"))
        self.assertContains(
            traveler_notes_response,
            "Our guide made Jaipur history come alive.",
        )
        self.assertContains(traveler_notes_response, "Jaipur Heritage Tour")
        self.assertContains(traveler_notes_response, "Asha")

        home_response = self.client.get(reverse("home"))
        self.assertNotContains(home_response, "Our guide made Jaipur history come alive.")
        self.assertNotContains(home_response, "Traveler Notes")

    def test_only_booking_owner_with_completed_tour_can_write_note(self):
        self.client.logout()
        anonymous_response = self.client.get(
            reverse("write_traveler_note", kwargs={"booking_id": self.booking.pk})
        )
        self.assertEqual(anonymous_response.status_code, 302)

        self.client.force_login(self.user)
        unfinished_booking = Booking.objects.create(
            user=self.user,
            tour_name="Goa Beach & Fort Escape",
            destination="Goa",
            booking_date=timezone.localdate(),
            guests=1,
        )
        response = self.client.post(
            reverse(
                "write_traveler_note",
                kwargs={"booking_id": unfinished_booking.pk},
            ),
            {"note": "A note before the tour is complete."},
        )
        self.assertEqual(response.status_code, 404)

        other_user = User.objects.create_user(
            username="other-traveler",
            password="StrongPass!234",
        )
        other_booking = Booking.objects.create(
            user=other_user,
            tour_name="Goa Beach & Fort Escape",
            destination="Goa",
            booking_date=timezone.localdate() - timedelta(days=1),
            guests=1,
            status="Completed",
        )
        response = self.client.post(
            reverse("write_traveler_note", kwargs={"booking_id": other_booking.pk}),
            {"note": "A note for someone else's tour."},
        )
        self.assertEqual(response.status_code, 404)
        self.assertFalse(TravelerNote.objects.exists())

    def test_completed_booking_cannot_receive_a_second_note(self):
        TravelerNote.objects.create(
            booking=self.booking,
            note="My first note.",
        )

        response = self.client.post(
            reverse("write_traveler_note", kwargs={"booking_id": self.booking.pk}),
            {"note": "Trying to replace it."},
        )

        self.assertRedirects(response, reverse("profile"))
        self.assertEqual(TravelerNote.objects.get(booking=self.booking).note, "My first note.")

    def test_blank_note_is_rejected(self):
        response = self.client.post(
            reverse("write_traveler_note", kwargs={"booking_id": self.booking.pk}),
            {"note": "   "},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This field is required.")
        self.assertFalse(TravelerNote.objects.exists())
