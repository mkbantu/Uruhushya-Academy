from django.test import TestCase, override_settings
from django.urls import reverse

from .models import ContactMessage, FAQ, Partner, SchoolInfo


@override_settings(ALLOWED_HOSTS=["testserver"])
class PublicPagesTests(TestCase):
    def test_home_is_driven_by_database(self):
        SchoolInfo.objects.update_or_create(
            pk=SchoolInfo.objects.first().pk if SchoolInfo.objects.exists() else None,
            defaults={
                "school_name": "Partner School",
                "anpaer_license_no": "ANPAER-TEST-99",
                "phone": "+250788000111",
                "course_price": "15000.00",
                "rnp_steps": "Step one\nStep two",
            },
        )
        FAQ.objects.all().delete()
        Partner.objects.all().delete()
        Partner.objects.create(name="ANPAER", description="Licensing body")
        FAQ.objects.create(question="Is it official?", answer="No", question_rw="Ese ni byemewe?", answer_rw="Oya")

        response = self.client.get(reverse("core:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "ANPAER-TEST-99")
        self.assertContains(response, "15,000 RWF")
        self.assertContains(response, "Step one")
        self.assertContains(response, "Is it official?")
        self.assertContains(response, "ANPAER")
        self.assertNotContains(response, "[insert number]")

        rw = self.client.get(reverse("core:home") + "?lang=rw")
        self.assertContains(rw, "Ese ni byemewe?")

    def test_contact_form_saves_message(self):
        response = self.client.post(
            reverse("core:contact"),
            {"name": "Aline", "phone": "+250 788 111 222", "email": "aline@example.com", "message": "Hello"},
        )
        self.assertEqual(response.status_code, 302)
        msg = ContactMessage.objects.get()
        self.assertEqual(msg.phone, "+250788111222")
        self.assertEqual(msg.message, "Hello")
