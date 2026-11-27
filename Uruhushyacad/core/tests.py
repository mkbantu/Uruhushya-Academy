from pathlib import Path

from django.conf import settings
from django.test import TestCase
from django.urls import reverse

from .models import AuditLog, log_action


class PublicPageTests(TestCase):
    def test_public_pages_render(self):
        templates = {
            "home": "core/home.html",
            "welcome": "core/home.html",
            "courses": "core/courses.html",
            "faq": "core/faq.html",
            "contact": "core/contact.html",
            "login": "core/login.html",
            "register": "core/register.html",
        }
        for name, template in templates.items():
            with self.subTest(page=name):
                response = self.client.get(reverse(f"core:{name}"))
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, template)

    def test_nav_uses_named_urls(self):
        # The landing page has its own Figma header; the shared header is used elsewhere.
        response = self.client.get(reverse("core:courses"))
        self.assertContains(response, reverse("core:courses"))
        self.assertContains(response, reverse("core:faq"))
        self.assertContains(response, reverse("core:login"))
        self.assertContains(response, reverse("core:register"))

    def test_welcome_uses_the_figma_landing_page(self):
        response = self.client.get(reverse("core:welcome"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "core/home.html")
        self.assertContains(response, "Get Training Certificate")

    def test_landing_matches_figma_frames(self):
        response = self.client.get(reverse("core:home"))
        self.assertContains(response, "Uruhushya Academy")
        self.assertContains(response, "Get Training Certificate")
        self.assertContains(response, "Verify a certificate")
        self.assertContains(response, "How it works")
        self.assertContains(response, "Trusted Partners")
        self.assertContains(response, "/static/landing.css")
        self.assertContains(response, "/static/figma/aca1f.png")
        self.assertContains(response, "/static/figma/c750b.svg")

    def test_login_matches_figma_frames(self):
        response = self.client.get(reverse("core:login"))
        self.assertContains(response, "Access Portal")
        self.assertContains(response, "Portal Sign In")
        self.assertContains(response, "Welcome Back")
        self.assertContains(response, "Enter your details to resume learning.")
        self.assertContains(response, "Continue mastering Rwandan driving principles")
        self.assertContains(response, "/static/login.css")
        self.assertContains(response, "/static/login.js")
        self.assertContains(response, "/static/figma/5dd1b.svg")
        self.assertContains(response, "/static/figma/d9a88.svg")
        self.assertContains(response, "/static/figma/e64e7.svg")
        self.assertContains(response, reverse("core:register"))

    def test_login_assets_are_local(self):
        assets = Path(settings.STATICFILES_DIRS[0]) / "figma"
        for name in (
            "8e682.svg",
            "7487f.svg",
            "f504a.svg",
            "c5bc4.svg",
            "5dd1b.svg",
            "d9a88.svg",
            "e64e7.svg",
            "7b70d.png",
        ):
            with self.subTest(asset=name):
                self.assertTrue((assets / name).is_file())

        css = (Path(settings.STATICFILES_DIRS[0]) / "login.css").read_text()
        self.assertIn("figma/7b70d.png", css)

    def test_register_matches_figma_frames(self):
        response = self.client.get(reverse("core:register"))
        html = response.content.decode()

        # Mobile frame 1:1038
        self.assertContains(response, 'data-node-id="1:1038"')
        self.assertContains(response, "Create your account")
        self.assertContains(response, "Your national ID links your certificate to you")
        self.assertContains(response, "Liveness photo")
        self.assertContains(response, "Look at your camera. This proves you are the real applicant.")
        self.assertContains(response, "Continue")
        self.assertContains(response, "By continuing you agree to our privacy policy (Law No. 058/2021).")

        # Desktop frame 75:240
        self.assertContains(response, 'data-node-id="75:240"')
        self.assertContains(response, "Start Your Journey")
        self.assertContains(response, "Pass your driving theory exam with confidence")
        self.assertContains(response, "Driving School (Optional)")
        self.assertContains(response, "traffic integrity pledge")
        self.assertContains(response, "Create Account")
        self.assertContains(response, "Already have an account?")
        self.assertContains(response, 'data-node-id="75:248"')
        self.assertContains(response, 'data-node-id="75:282"')

        self.assertContains(response, "/static/register.css")
        self.assertContains(response, "/static/figma/428ba.svg")
        self.assertContains(response, reverse("core:login"))

        mobile_html, desktop_html = html.split('<section class="rg-desktop"', 1)
        # The mobile frame must not borrow fields from the desktop frame.
        for field in ("email", "province", "driving_school", "password1", "password2", "terms"):
            self.assertNotIn(f'name="{field}"', mobile_html)
        self.assertIn('name="national_id"', mobile_html)
        self.assertIn('name="liveness_photo"', mobile_html)

        # The desktop frame must not borrow fields from the mobile frame.
        self.assertNotIn('name="national_id"', desktop_html)
        self.assertNotIn('name="liveness_photo"', desktop_html)
        self.assertIn('name="email"', desktop_html)
        self.assertIn('name="password1"', desktop_html)

    def test_register_assets_are_local(self):
        assets = Path(settings.STATICFILES_DIRS[0]) / "figma"
        self.assertTrue((assets / "428ba.svg").is_file())
        self.assertTrue((assets / "7b70d.png").is_file())

        css = (Path(settings.STATICFILES_DIRS[0]) / "register.css").read_text()
        self.assertIn("figma/7b70d.png", css)


class AuditLogTests(TestCase):
    def test_log_action_stores_action_and_timestamp(self):
        entry = log_action(None, "certificate issued", "UA-2026-001")
        self.assertEqual(AuditLog.objects.count(), 1)
        self.assertEqual(entry.action, "certificate issued")
        self.assertEqual(entry.target, "UA-2026-001")
        self.assertIsNone(entry.user)
        self.assertIsNotNone(entry.timestamp)
