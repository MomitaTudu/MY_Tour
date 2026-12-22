"""Register the signals properly (connect)"""
from django.apps import AppConfig

class UsersConfig(AppConfig):
    """create UsersConfig"""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'users'

    def ready(self):
        import users.signals  # Signal registration happens safely here
