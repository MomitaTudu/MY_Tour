from django import forms
from django.utils import timezone
from .models import Booking, ContactMessage, TravelerNote
from .catalog import BOOKING_PACKAGES_BY_DESTINATION

class ContactForm(forms.ModelForm):
    """Form for users to submit contact inquiries."""
    class Meta:
        """ meta class """        
        model = ContactMessage
        fields = ['name', 'email', 'message']
        widgets = {
            'name': forms.TextInput
            (
                attrs={'class': 'u-form-control', 'placeholder': 'Your Name'}
             ),
            'email': forms.EmailInput
            (
                attrs={'class': 'u-form-control', 'placeholder': 'Your Email'}
            ),
            'message': forms.Textarea
            (
                attrs={'class': 'u-form-control', 'placeholder': 'Your Message', 'rows': 5}
            ),
        }
class BookingForm(forms.ModelForm):
    """Form for users to submit BookingForm inquiries."""   
    tour_name = forms.ChoiceField(
        label='Tour package',
        choices=[('', 'Select a destination first')],
        help_text='Choose a destination state to see matching packages.',
        widget=forms.Select(attrs={
            'class': 'mytour-booking-input',
            'aria-describedby': 'id_tour_name_help id_tour_name_error',
        }),
    )
    guests = forms.IntegerField(
        min_value=1,
        label='Number of travelers',
        initial=1,
        help_text='Include everyone traveling in your group.',
        widget=forms.NumberInput(attrs={
            'class': 'mytour-booking-input',
            'min': '1',
            'step': '1',
            'inputmode': 'numeric',
            'aria-describedby': 'id_guests_help id_guests_error',
        }),
    )

    class Meta:
        """ meta class """
        model = Booking
        fields = ['destination', 'tour_name', 'booking_date', 'guests']
        labels = {
            'destination': 'Destination state',
            'booking_date': 'Preferred travel date',
            'guests': 'Number of travelers',
        }
        widgets = {
            'destination': forms.Select(attrs={
                'class': 'mytour-booking-input',
                'aria-describedby': 'id_destination_help id_destination_error',
            }),
            'booking_date': forms.DateInput(attrs={
                'class': 'mytour-booking-input',
                'type': 'date',
                'aria-describedby': 'id_booking_date_help id_booking_date_error',
            }),
        }
        help_texts = {
            'destination': 'Choose the state you would like to explore.',
            'booking_date': 'Select your preferred departure date.',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        destination = self.data.get('destination') or self.initial.get('destination')
        packages = BOOKING_PACKAGES_BY_DESTINATION.get(destination, ())
        placeholder = 'Select a tour package' if packages else 'Select a destination first'
        self.fields['tour_name'].choices = [('', placeholder)] + [
            (package, package) for package in packages
        ]
        self.fields['booking_date'].widget.attrs['min'] = timezone.localdate().isoformat()

    def clean_booking_date(self):
        booking_date = self.cleaned_data['booking_date']
        if booking_date < timezone.localdate():
            raise forms.ValidationError('Choose today or a future date.')
        return booking_date


class TravelerNoteForm(forms.ModelForm):
    """Form for a traveler to share feedback about a completed tour."""
    class Meta:
        model = TravelerNote
        fields = ['rating', 'note']
        labels = {'rating': 'Your rating (optional)', 'note': 'Your review'}
        widgets = {
            'rating': forms.Select(attrs={'class': 'u-form-control'}),
            'note': forms.Textarea(attrs={
                'class': 'u-form-control',
                'rows': 5,
                'maxlength': 1000,
                'placeholder': 'Share your experience with this tour.',
            }),
        }
