from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Profile, Region, Role


class AccountsTests(TestCase):
    def register_desktop(self, phone="+250 788 000 111", email="eric@example.com"):
        return self.client.post(
            reverse("core:register"),
            {
                "screen": "desktop",
                "full_name": "Eric Habimana",
                "email": email,
                "phone": phone,
                "province": "kigali",
                "driving_school": "",
                "password1": "a-strong-pass-123",
                "password2": "a-strong-pass-123",
                "terms": "on",
            },
        )

    def register_mobile(self, phone="07 93 201 162", national_id="1200 5801 4239 1004"):
        return self.client.post(
            reverse("core:register"),
            {
                "screen": "mobile",
                "national_id": national_id,
                "full_name": "Mukundabantu Mohammed",
                "phone": phone,
            },
        )

    def test_registration_uses_core_figma_screen_and_creates_learner(self):
        response = self.client.get(reverse("core:register"))
        self.assertTemplateUsed(response, "core/register.html")
        self.assertIn("mobile_form", response.context)
        self.assertIn("desktop_form", response.context)

        response = self.register_desktop()
        self.assertRedirects(response, reverse("core:welcome"))
        user = User.objects.get(username="+250788000111")
        self.assertEqual(user.email, "eric@example.com")
        self.assertEqual(user.profile.role, Role.LEARNER)
        self.assertEqual(user.profile.region, Region.KIGALI)
        self.assertTrue(user.check_password("a-strong-pass-123"))
        self.assertEqual(int(self.client.session["_auth_user_id"]), user.pk)

    def test_mobile_frame_creates_learner_with_national_id(self):
        response = self.register_mobile()
        self.assertRedirects(response, reverse("core:welcome"))
        user = User.objects.get(username="0793201162")
        self.assertEqual(user.get_full_name(), "Mukundabantu Mohammed")
        self.assertEqual(user.profile.role, Role.LEARNER)
        self.assertEqual(user.profile.national_id, "1200580142391004")
        self.assertEqual(user.profile.region, Region.KIGALI)
        self.assertFalse(user.has_usable_password())
        self.assertEqual(int(self.client.session["_auth_user_id"]), user.pk)

    def test_login_with_email_or_phone(self):
        self.register_desktop()
        self.client.logout()
        for identifier in ("eric@example.com", "+250788000111"):
            with self.subTest(identifier=identifier):
                response = self.client.post(
                    reverse("core:login"),
                    {"identifier": identifier, "password": "a-strong-pass-123"},
                )
                self.assertRedirects(response, reverse("core:welcome"))
                self.client.logout()

    def test_remember_me_extends_session(self):
        self.register_desktop()
        self.client.logout()
        response = self.client.post(
            reverse("core:login"),
            {
                "identifier": "eric@example.com",
                "password": "a-strong-pass-123",
                "remember": "on",
            },
        )
        self.assertRedirects(response, reverse("core:welcome"))
        self.assertEqual(self.client.session.get_expiry_age(), 1209600)

    def test_bad_login_shows_error(self):
        response = self.client.post(
            reverse("core:login"),
            {"identifier": "nobody@example.com", "password": "wrong"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "core/login.html")
        self.assertContains(response, "Invalid email/phone or password.")

    def test_legacy_account_urls_still_reach_core_screens(self):
        for name, template in (
            ("login", "core/login.html"),
            ("register", "core/register.html"),
        ):
            with self.subTest(page=name):
                response = self.client.get(reverse(f"accounts:{name}"))
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, template)

    def test_logout(self):
        self.register_desktop()
        response = self.client.post(reverse("accounts:logout"))
        self.assertRedirects(response, reverse("core:welcome"))
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_duplicate_national_id_is_rejected(self):
        self.register_mobile()
        self.client.logout()
        response = self.register_mobile(phone="07 93 201 163")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Profile.objects.count(), 1)  # the first learner only
        self.assertContains(response, "already exists")

    def test_terms_are_required(self):
        response = self.client.post(
            reverse("core:register"),
            {
                "screen": "desktop",
                "full_name": "Eric Habimana",
                "email": "eric2@example.com",
                "phone": "+250 788 000 333",
                "province": "kigali",
                "password1": "a-strong-pass-123",
                "password2": "a-strong-pass-123",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "You must accept the terms to continue.")
        self.assertEqual(Profile.objects.count(), 0)

    def test_invalid_mobile_national_id_is_rejected(self):
        response = self.register_mobile(national_id="1200 5801 4239")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Enter a valid 16-digit national ID number.")
        self.assertEqual(Profile.objects.count(), 0)
