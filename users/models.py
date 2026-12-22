from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    """Define users profile model"""
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15, unique=True, blank=True, null=True)

    def __str__(self):
        """Return a string representation of the profile."""
        return f"{self.user.username}'s Profile"
