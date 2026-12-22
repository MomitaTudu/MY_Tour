"""Views for user authentication and profile management."""
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.utils.http import url_has_allowed_host_and_scheme, urlencode
from django.urls import reverse
from django.contrib.auth.views import PasswordChangeView as DjangoPasswordChangeView
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError, transaction
from django.core.mail import send_mail
from django.urls import reverse_lazy
from tours.models import Booking

# Local app imports
from .forms import ProfileDetailsForm, UserProfileForm, UserRegisterForm


class PasswordChangeView(DjangoPasswordChangeView):
    template_name = 'users/password_change.html'
    success_url = reverse_lazy('profile')

    def form_valid(self, form):
        messages.success(self.request, "Your password has been changed.")
        return super().form_valid(form)


def login_view(request):
    """Open the shared sign-in modal and return to the requested page."""
    if request.method != "POST":
        next_url = request.GET.get('next', '')
        query = urlencode({'signin': '1', 'next': next_url})
        return redirect(f"{reverse('home')}?{query}")

    next_url = request.POST.get('next', '')
    if not url_has_allowed_host_and_scheme(
        next_url,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        next_url = reverse('home')

    username_or_email_or_phone = request.POST.get("username")
    password = request.POST.get("password")

    user = authenticate(request, username=username_or_email_or_phone, password=password)

    if user:
        login(request, user)
        messages.success(request, f"Welcome back, {user.username}!")
        return redirect(next_url)

    messages.error(request,"Invalid credentials. Please sign up first.", extra_tags='login')
    query = urlencode({'signin': '1', 'next': next_url})
    return redirect(f"{reverse('home')}?{query}")

def register_view(request):
    """Display the register page."""
    if request.method == "POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            try:
                with transaction.atomic():
                    user = form.save(commit=False)
                    user.set_password(form.cleaned_data["password1"])
                    user.save()
                    user.profile.phone = form.cleaned_data["phone"]
                    user.profile.save(update_fields=["phone"])
            except IntegrityError:
                messages.error(
                    request,
                    "That username, email address, or phone number is already registered.",
                    extra_tags="register",
                )
            else:
                messages.success(
                    request,
                    "Registration successful! Please sign in.",
                    extra_tags="login",
                )
        else:
            errors = []
            for field_name, field_errors in form.errors.items():
                label = "Form" if field_name == "__all__" else (form.fields[field_name].label or field_name)
                errors.extend(f"{label}: {error}" for error in field_errors)
            messages.error(
                request,
                "Registration failed. " + " ".join(errors),
                extra_tags="register",
            )
    return redirect("home")


@login_required
def edit_profile(request):
    """Allow a signed-in user to update their profile details."""
    profile = request.user.profile
    if request.method == 'POST':
        user_form = UserProfileForm(request.POST, instance=request.user)
        profile_form = ProfileDetailsForm(request.POST, instance=profile)
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, "Your profile has been updated.")
            return redirect('profile')
    else:
        user_form = UserProfileForm(instance=request.user)
        profile_form = ProfileDetailsForm(instance=profile)

    return render(request, 'users/edit_profile.html', {
        'user_form': user_form,
        'profile_form': profile_form,
    })

# @login_required
def test_email_view(request):
    """Display the test_email_view page."""
    send_mail(
        subject='Test Email from MY TOUR',
        message='This is a test email using Mailtrap SMTP.',
        from_email='noreply@mytour.com',
        recipient_list=['test@mytour.com'],  # Any test email address
        fail_silently=False,
    )
    messages.success(request, "Test email sent!")
    return redirect("home")  # Redirect to your homepage or any view

@login_required
def profile_view(request):
    """Display the profile_view page."""
    bookings = Booking.objects.filter(user=request.user).select_related(
        'traveler_note'
    ).order_by('-created_at')
    return render(request, 'users/profile.html', {
        'bookings': bookings
    })
