from django.test import TestCase
from django.urls import reverse


class DashboardTests(TestCase):
    def test_dashboard_uses_figma_frames(self):
        response = self.client.get(reverse("learner:dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "learner/dashboard.html")
        html = response.content.decode()

        # Mobile frame 1:1079
        self.assertContains(response, 'data-node-id="1:1079"')
        self.assertContains(response, "Muraho, Mukundabantu")
        self.assertContains(response, "Your road-law course")
        self.assertContains(response, "Lesson 9 - Traffic signs")
        self.assertContains(response, "2h 18m this week")
        self.assertContains(response, "2 of 3 passed")
        self.assertContains(response, "Module 2 due in 3 days")
        self.assertContains(response, "Signs &amp; markings")
        self.assertContains(response, "Failed - 48%")
        self.assertContains(response, "Lesson 10 locked")
        self.assertContains(response, "Random identity check-in scheduled")
        self.assertContains(response, "Pending review")

        # Desktop frame 75:409
        self.assertContains(response, 'data-node-id="75:409"')
        self.assertContains(response, "Learner Workspace")
        self.assertContains(response, "Active Learner")
        self.assertContains(response, "Muraho, Olivier!")
        self.assertContains(response, "Launch Practice Quiz")
        self.assertContains(response, "Average Quiz Score")
        self.assertContains(response, "Check-in Streak")
        self.assertContains(response, "Syllabus Progress")
        self.assertContains(response, "Penalties &amp; Fines Regulations")
        self.assertContains(response, "Recent Achievements")
        self.assertContains(response, "Daily Check-in Earned")
        self.assertContains(response, 'data-node-id="75:455"')

        # Exact Figma assets, no guessed icons.
        for asset in ("24613.svg", "9596b.svg", "a366a.svg", "6a42a.svg", "bea37.svg", "f2d68.svg", "d6289.svg"):
            self.assertIn(f"/static/figma/{asset}", html)
        self.assertContains(response, "/static/dashboard.css")
