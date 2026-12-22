from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from .models import Profile

class UserRegisterForm(forms.ModelForm):
    """Form for registering a new user."""
    password1 = forms.CharField(label="Password", widget=forms.PasswordInput)
    password2 = forms.CharField(label="Confirm Password", widget=forms.PasswordInput)
    phone = forms.CharField(
        max_length=10,
        required=True,
        widget=forms.TextInput(attrs={
            'type': 'tel',
            'inputmode': 'numeric',
            'autocomplete': 'tel',
            'pattern': '[6-9][0-9]{9}',
            'title': 'Enter a valid 10-digit phone number.',
        }),
    )
    email = forms.EmailField(required=True)

    class Meta:
        """Meta class for the user registration form."""
        model = User
        fields = ['username', 'email', 'phone', 'password1', 'password2']

    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get("password1")
        p2 = cleaned_data.get("password2")
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError("Passwords do not match.")
        if p1:
            try:
                validate_password(p1, self.instance)
            except ValidationError as error:
                self.add_error("password1", error)
        return cleaned_data

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()
        if not phone.isdigit() or len(phone) != 10 or phone[0] not in "6789":
            raise forms.ValidationError("Enter a valid 10-digit Indian phone number.")
        if Profile.objects.filter(phone=phone).exists():
            raise forms.ValidationError("This phone number is already registered.")
        return phone

    def clean_email(self):
        email = self.cleaned_data["email"].strip()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email address already exists.")
        return email


class UserProfileForm(forms.ModelForm):
    """Form for editing a user's name and email address."""
    class Meta:
        """Meta class for the user profile form."""
        model = User
        fields = ['first_name', 'last_name', 'email']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'u-form-control', 'placeholder': 'First name'}),
            'last_name': forms.TextInput(attrs={'class': 'u-form-control', 'placeholder': 'Last name'}),
            'email': forms.EmailInput(attrs={'class': 'u-form-control', 'placeholder': 'Email address'}),
        }


class ProfileDetailsForm(forms.ModelForm):
    """Form for editing profile contact details."""
    class Meta:
        """Meta class for the profile details form."""
        model = Profile
        fields = ['phone']
        widgets = {
            'phone': forms.TextInput(attrs={
                'class': 'u-form-control',
                'type': 'tel',
                'placeholder': 'Phone number',
                'autocomplete': 'tel',
            }),
        }

    def clean_phone(self):
        """Keep saved profile phone numbers unique and consistently ten digits."""
        phone = (self.cleaned_data.get('phone') or "").strip()
        if not phone:
            return None
        if not phone.isdigit() or len(phone) != 10 or phone[0] not in "6789":
            raise forms.ValidationError("Enter a valid 10-digit Indian phone number.")
        matches = Profile.objects.filter(phone=phone)
        if self.instance.pk:
            matches = matches.exclude(pk=self.instance.pk)
        if matches.exists():
            raise forms.ValidationError("This phone number is already registered.")
        return phone
