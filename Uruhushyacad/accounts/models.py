from django.conf import settings
from django.db import models


class Account(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="account",
    )
    phone = models.CharField(max_length=15, unique=True)
    national_id = models.CharField(max_length=30, unique=True, blank=True, null=True)
    province = models.CharField(max_length=50, blank=True)
    driving_school = models.CharField(max_length=150, blank=True)
    photo = models.FileField(upload_to="accounts/photos/", blank=True)
    is_phone_verified = models.BooleanField(default=False)
    is_identity_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.get_username()} ({self.phone})"
