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

    def test_lesson_uses_figma_frames(self):
        response = self.client.get(reverse("learner:lesson"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "learner/lesson.html")
        html = response.content.decode()

        # Mobile frame 1:1127
        self.assertContains(response, 'data-node-id="1:1127"')
        self.assertContains(response, "Video: Understanding Traffic Signs in Rwanda")
        self.assertContains(response, "Active study timer")
        self.assertContains(response, "08:42")
        self.assertContains(response, "Lesson completion requirements")
        self.assertContains(response, "Sequential progression status")
        self.assertContains(response, "Three sign families")
        self.assertContains(response, "Red circle - order. e.g. Stop, no entry.")
        self.assertContains(response, "Memory tip")
        self.assertContains(response, "Which sign family tells you what to do or what is not allowed?")
        self.assertContains(response, "Next unlocks after you complete the reading and the checkpoint.")

        # Desktop frame 1:1362
        self.assertContains(response, 'data-node-id="1:1362"')
        self.assertContains(response, "Stay on track")
        self.assertContains(response, "2 of 4 complete")
        self.assertContains(response, "Video: Understanding Mandatory Traffic Signs")
        self.assertContains(response, "6:15")
        self.assertContains(response, "RED = obey. YELLOW = warn. BLUE = inform (legally advise).")
        self.assertContains(response, "Next lesson locked")

        self.assertContains(response, "/static/lesson.css")
        for asset in ("415eb.svg", "f6f5a.svg", "cfe65.svg", "2cc23.svg", "f7d37.svg",
                      "ab182.svg", "6d6f0.svg", "2f806.svg", "3288e.svg", "5e9e5.svg",
                      "bc04f.svg", "ef5d3.svg", "d98f4.svg", "57861.svg", "cdfe2.svg",
                      "0db8f.svg", "4942e.svg"):
            self.assertIn(f"/static/figma/{asset}", html)

