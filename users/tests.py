from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User


class RegisterViewTests(TestCase):
    def test_registration_shows_sign_in_modal_with_success_message(self):
        response = self.client.post(
            reverse("register"),
            {
                "username": "newtraveler",
                "email": "traveler@example.com",
                "phone": "9876543210",
                "password1": "StrongPass!234",
                "password2": "StrongPass!234",
            },
            follow=True,
        )

        self.assertContains(response, "Registration successful! Please sign in.")
        self.assertContains(response, "alert-success")
        self.assertContains(
            response,
            'class="js-auto-open-modal" data-modal-id="signinModal"',
            html=False,
        )
        self.assertFalse(response.wsgi_request.user.is_authenticated)


class EditProfileTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="profiletraveler",
            password="StrongPass!234",
            email="old@example.com",
        )
        self.client.force_login(self.user)

    def test_edit_profile_updates_user_and_phone(self):
        response = self.client.post(
            reverse("edit_profile"),
            {
                "first_name": "Anna",
                "last_name": "Rao",
                "email": "anna@example.com",
                "phone": "9876543210",
            },
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Your profile has been updated.")
        self.user.refresh_from_db()
        self.user.profile.refresh_from_db()
        self.assertEqual(self.user.first_name, "Anna")
        self.assertEqual(self.user.last_name, "Rao")
        self.assertEqual(self.user.email, "anna@example.com")
        self.assertEqual(self.user.profile.phone, "1234567890")

    def test_edit_profile_page_requires_authentication(self):
        self.client.logout()

        response = self.client.get(reverse("edit_profile"))

        self.assertEqual(response.status_code, 302)


class PasswordChangeTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="passwordtraveler",
            password="StrongPass!234",
        )
        self.client.force_login(self.user)

    def test_password_change_updates_password_and_keeps_user_signed_in(self):
        response = self.client.post(
            reverse("change_password"),
            {
                "old_password": "StrongPass!234",
                "new_password1": "NewStrongPass!567",
                "new_password2": "NewStrongPass!567",
            },
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Your password has been changed.")
        self.assertTrue(response.wsgi_request.user.is_authenticated)
        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password("NewStrongPass!567"))

    def test_password_change_rejects_an_incorrect_current_password(self):
        response = self.client.post(
            reverse("change_password"),
            {
                "old_password": "IncorrectPass!234",
                "new_password1": "NewStrongPass!567",
                "new_password2": "NewStrongPass!567",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Your old password was entered incorrectly.")
        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password("StrongPass!234"))

    def test_password_change_requires_authentication(self):
        self.client.logout()

        response = self.client.get(reverse("change_password"))

        self.assertEqual(response.status_code, 302)


class PasswordResetPageTests(TestCase):
    def test_password_reset_request_page_is_styled_and_renders_email_field(self):
        response = self.client.get(reverse("password_reset"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Forgot Your Password?")
        self.assertContains(response, "password-recovery-form")
        self.assertContains(response, 'name="email"')

    def test_password_reset_done_page_shows_generic_email_confirmation(self):
        response = self.client.get(reverse("password_reset_done"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "If an account matches the email address")
        self.assertNotContains(response, "invalid or expired")

    def test_invalid_reset_link_offers_a_new_link(self):
        response = self.client.get(
            reverse("password_reset_confirm", args=["invalid", "invalid"])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This reset link is invalid or expired")
        self.assertContains(response, "Request a new link")

    def test_password_reset_complete_page_shows_success(self):
        response = self.client.get(reverse("password_reset_complete"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Password updated")
