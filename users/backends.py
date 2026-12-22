"""create Authentication Backend"""
from django.contrib.auth.backends import ModelBackend
from django.contrib.auth.models import User
from django.db.models import Q


class UsernameEmailPhoneBackend(ModelBackend):
    """Authenticate users by username, email address, or profile phone number."""
    def authenticate(self, request, username=None, password=None, **kwargs):
        if not username or not password:
            return None

        matching_users = list(
            User.objects.filter(
                Q(username__iexact=username)
                | Q(email__iexact=username)
                | Q(profile__phone=username)
            ).distinct()[:2]
        )
        if len(matching_users) != 1:
            return None

        user = matching_users[0]
        if user.check_password(password) and self.user_can_authenticate(user):
            return user
        return None
