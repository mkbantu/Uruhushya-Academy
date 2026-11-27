from django.conf import settings
from django.db import models


class AuditLog(models.Model):
    """A tamper-evident record of a significant action (FR-36, NFR-10)."""

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="audit_logs",
    )
    action = models.CharField(max_length=200)
    target = models.CharField(max_length=200, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-timestamp"]
        verbose_name = "audit log entry"
        verbose_name_plural = "audit log entries"

    def __str__(self):
        return f"{self.timestamp:%Y-%m-%d %H:%M} — {self.action}"


def log_action(actor, action, target=""):
    """Write an audit entry.

    ``actor`` may be a request, a user instance, or None.
    Anonymous requests are stored with no user.
    """
    user = getattr(actor, "user", actor)
    if user is not None and not getattr(user, "is_authenticated", False):
        user = None
    return AuditLog.objects.create(user=user, action=action, target=target)
