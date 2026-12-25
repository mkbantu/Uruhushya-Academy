from django.conf import settings
from django.db import models


class AuditLog(models.Model):
    """Traceable record of administrative and learning actions (FR-36, NFR-10)."""

    ACTION_CHOICES = [
        ("account_registered", "Account registered"),
        ("phone_verified", "Phone verified"),
        ("identity_verified", "Identity verified"),
        ("login", "Login"),
        ("logout", "Logout"),
        ("quiz_submitted", "Quiz submitted"),
        ("quiz_passed", "Quiz passed"),
        ("quiz_failed", "Quiz failed"),
        ("checkin_recorded", "Check-in recorded"),
        ("certificate_issued", "Certificate issued"),
        ("certificate_revoked", "Certificate revoked"),
        ("payment_recorded", "Payment recorded"),
        ("admin_action", "Administrative action"),
    ]

    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="audit_logs",
    )
    action = models.CharField(max_length=40, choices=ACTION_CHOICES)
    target = models.CharField(max_length=200, blank=True)
    detail = models.TextField(blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-timestamp"]

    def __str__(self):
        who = self.actor.get_username() if self.actor else "system"
        return f"{self.timestamp:%Y-%m-%d %H:%M} {who} {self.action} {self.target}".strip()
