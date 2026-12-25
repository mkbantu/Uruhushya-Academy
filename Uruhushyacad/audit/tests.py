from django.contrib.auth import get_user_model
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import AuditLog


@override_settings(ALLOWED_HOSTS=["testserver"])
class AuditLogTests(TestCase):
    def test_login_creates_audit_event(self):
        User = get_user_model()
        user = User.objects.create_user(username="+250788000001", password="pass12345")
        response = self.client.post(
            reverse("accounts:login"),
            {"identifier": "+250788000001", "password": "pass12345"},
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(AuditLog.objects.filter(actor=user, action="login").exists())
