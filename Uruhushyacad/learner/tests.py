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

    def test_quiz_uses_figma_frames(self):
        response = self.client.get(reverse("learner:quiz"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "learner/quiz.html")
        html = response.content.decode()

        # Mobile frame 1:1160
        self.assertContains(response, 'data-node-id="1:1160"')
        self.assertContains(response, "Lesson 9 quiz")
        self.assertContains(response, "3 / 10")
        self.assertContains(response, "08:42")
        self.assertContains(response, "80% pass")
        self.assertContains(response, "2 attempts left")
        self.assertContains(response, "Integrity reminder")
        self.assertContains(response, "Randomized")
        self.assertContains(response, "Autosave on")
        self.assertContains(response, "Which sign tells you that entry is forbidden?")
        self.assertContains(response, "A red circle with a horizontal white bar")
        self.assertContains(response, "Submit answer")

        # Desktop frame 1:1393
        self.assertContains(response, 'data-node-id="1:1393"')
        self.assertContains(response, "Assessment integrity controls")
        self.assertContains(response, "Secure session")
        self.assertContains(response, "12:48")
        self.assertContains(response, "Passing score")
        self.assertContains(response, "Question 3 of 10")
        self.assertContains(response, "Multiple choice")
        self.assertContains(response, "A yellow triangle with a black border")
        self.assertContains(response, "Integrity reminder: do not share answers")

        self.assertContains(response, "/static/quiz.css")
        for asset in ("e8e12.svg", "ae27d.svg", "e91c5.svg", "f0065.svg", "07062.svg",
                      "a366a.svg", "d08e1.svg", "18e77.svg", "a5ea1.svg", "3579e.svg",
                      "497e9.svg", "63b33.svg", "688c0.svg", "d5a48.svg", "f2ec9.svg",
                      "f6f5a.svg"):
            self.assertIn(f"/static/figma/{asset}", html)

    def test_checkin_uses_figma_frames(self):
        response = self.client.get(reverse("learner:checkin"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "learner/checkin.html")
        html = response.content.decode()

        # Mobile frame 1:1190
        self.assertContains(response, 'data-node-id="1:1190"')
        self.assertContains(response, "Verification check-in")
        self.assertContains(response, "Identity confirmed")
        self.assertContains(response, "Face match confirmed")
        self.assertContains(response, "Live session active")
        self.assertContains(response, "19 Sept 2026 · 14:02 UTC")
        self.assertContains(response, "Attendance and identity controls")
        self.assertContains(response, "Answer given: Correct")
        self.assertContains(response, "Continue course")
        self.assertContains(response, "/static/figma/8fed8.svg")

        # Desktop frame 75:619
        self.assertContains(response, 'data-node-id="75:619"')
        self.assertContains(response, "Daily Attendance &amp; Progress")
        self.assertContains(response, "January 2026")
        self.assertContains(response, "Current Streak")
        self.assertContains(response, "Reminder Settings")
        self.assertContains(response, "Daily WhatsApp Alerts")
        self.assertContains(response, "Weekly Mock Test Reminders")
        self.assertContains(response, 'data-node-id="75:661"')
        self.assertContains(response, "/static/figma/accfc.svg")

        self.assertContains(response, "/static/checkin.css")

    def test_certificate_uses_figma_frames(self):
        response = self.client.get(reverse("learner:certificate"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "learner/certificate.html")
        html = response.content.decode()

        # Mobile frame 1:1208
        self.assertContains(response, 'data-node-id="1:1208"')
        self.assertContains(response, "Your certificate is ready")
        self.assertContains(response, "Partner-School Training Certificate")
        self.assertContains(response, "Mukundabantu Mohammed")
        self.assertContains(response, "Serial: UR-2026-000421")
        self.assertContains(response, "Download PDF")
        self.assertContains(response, "Verify online")
        self.assertContains(response, "Completion evidence")
        self.assertContains(response, "Final identity confirmation")
        self.assertContains(response, "register for the RNP theory test via Irembo")
        for asset in ("428ba.svg", "01d30.svg"):
            self.assertIn(f"/static/figma/{asset}", html)

        # Desktop frame 75:756
        self.assertContains(response, 'data-node-id="75:756"')
        self.assertContains(response, "Course Completed!")
        self.assertContains(response, "Certified")
        self.assertContains(response, "Inzozi Zabaye Impamo, Jean-Claude!")
        self.assertContains(response, "Jean-Claude Mugabo")
        self.assertContains(response, "UA-982-8472-MC")
        self.assertContains(response, "Download Official PDF Certificate")
        self.assertContains(response, "Share on LinkedIn / Twitter")
        self.assertContains(response, 'data-node-id="75:801"')
        for asset in ("8f1e1.svg", "47e56.svg", "40188.svg", "c3692.svg"):
            self.assertIn(f"/static/figma/{asset}", html)

        self.assertContains(response, "/static/certificate.css")

    def test_verification_uses_figma_frames(self):
        response = self.client.get(reverse("learner:verification"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "learner/verification.html")
        html = response.content.decode()

        # Mobile frame 1:1231
        self.assertContains(response, 'data-node-id="1:1231"')
        self.assertContains(response, "Verify a certificate")
        self.assertContains(response, "Enter the serial number")
        self.assertContains(response, "UR-2026-000421")
        self.assertContains(response, "Check certificate")
        self.assertContains(response, "VALID - Authentic certificate")
        self.assertContains(response, "Mukundabantu Mohammed")
        self.assertContains(response, "final score 84%")
        self.assertContains(response, "public and tamper-evident")
        self.assertIn("/static/figma/2cc23.svg", html)

        # Desktop frame 75:863
        self.assertContains(response, 'data-node-id="75:863"')
        self.assertContains(response, "Certificate Verification System")
        self.assertContains(response, "Government Compliant")
        self.assertContains(response, "Verify Graduate Authenticity")
        self.assertContains(response, "UA-982-8472-MC")
        self.assertContains(response, "AUTHENTIC CERTIFICATE FOUND")
        self.assertContains(response, "Verified Graduate")
        self.assertContains(response, "Jean-Claude Mugabo")
        self.assertContains(response, "priority provisional exams")
        self.assertContains(response, 'data-node-id="75:909"')
        for asset in ("fbba0.svg", "271d1.svg", "5522c.svg", "1f654.svg", "23574.svg"):
            self.assertIn(f"/static/figma/{asset}", html)

        self.assertContains(response, "/static/verification.css")

    def test_school_officer_uses_figma_frame(self):
        response = self.client.get(reverse("learner:school_officer"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "learner/school_officer.html")
        html = response.content.decode()

        # Desktop frame 1:1489 — sidebar navigation.
        self.assertContains(response, 'data-node-id="1:1489"')
        for node_id, label in (
            ("10:924", "Dashboard"),
            ("10:926", "Learners"),
            ("10:928", "Lessons"),
            ("10:930", "Check-ins"),
            ("10:932", "Instructors"),
            ("10:934", "Certificates"),
            ("1:1506", "Reports"),
            ("13:818", "Learner accountability"),
        ):
            self.assertContains(response, f'data-node-id="{node_id}"')
            self.assertContains(response, label)

        # Instructor qualification records.
        self.assertContains(response, "Instructor qualifications")
        self.assertContains(response, "Instructor qualification records")
        self.assertContains(response, "ANPAER reg.")
        self.assertContains(response, "Mukinisha J.")
        self.assertContains(response, "Uwase A.")
        self.assertContains(response, "Habimana P.")
        self.assertContains(response, "Nsengimana S.")
        self.assertContains(response, "RL-6307")
        self.assertContains(response, "RL-2210")
        self.assertContains(response, "TD-1188")
        self.assertContains(response, "Pending review")
        self.assertContains(response, "Expiring in 30d")

        # Learner accountability rows.
        self.assertContains(response, "Learner accountability monitoring")
        self.assertContains(response, "6 learners require follow-up")
        self.assertContains(response, "Identity verification")
        self.assertContains(response, "Niyonsaba C.")
        self.assertContains(response, "Uwamahoro E.")
        self.assertContains(response, "Niyomugabo A.")
        self.assertContains(response, "Mukamurara J.")
        self.assertContains(response, "Muhimpundu D.")
        self.assertContains(response, "Niyitegeka M.")
        self.assertContains(response, "Follow up")
        self.assertContains(response, "Only instructors marked Certified")
        self.assertContains(response, "FR-48")
        self.assertContains(response, "/static/figma/428ba.svg")
        self.assertContains(response, "/static/school_officer.css")

    def test_instructor_dashboard_uses_figma_frame(self):
        response = self.client.get(reverse("learner:instructor_dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "learner/instructor_dashboard.html")
        html = response.content.decode()

        # Frame 84:15 — sidebar and workspace header.
        self.assertContains(response, 'data-node-id="84:15"')
        self.assertContains(response, "Uruhushya")
        self.assertContains(response, "Academy Platform")
        for label in ("Dashboard", "Lessons", "Question Bank", "Check-ins", "Learners", "My Qualifications"):
            self.assertContains(response, label)
        self.assertContains(response, "Jean-Paul Nkurunziza")
        self.assertContains(response, "Senior Road Law Instructor")
        self.assertContains(response, "Instructor Workspace")
        self.assertContains(response, "Today, 09/21/2026")

        # Stat cards.
        for label, value in (("Active Learners", "43"), ("Pending Check-ins", "5"),
                             ("Questions Created", "128"), ("Pass Rate", "74%")):
            self.assertContains(response, label)
            self.assertContains(response, value)
        self.assertContains(response, "+4 new this week")
        self.assertContains(response, "Across 3 languages")

        # Verification check-in table.
        self.assertContains(response, "Pending Verification Check-ins")
        self.assertContains(response, "5 Remaining")
        self.assertContains(response, "Alain Mugisha")
        self.assertContains(response, "Divine Umutoni")
        self.assertContains(response, "Olivier Kwizera")
        self.assertContains(response, "Chantal Ineza")
        self.assertContains(response, "Start Check-in")
        self.assertContains(response, "Missed")

        # Question bank preview.
        self.assertContains(response, "Question Bank Preview")
        self.assertContains(response, "Add Question")
        self.assertContains(response, "Ndege cyangwa ibinyabiziga")
        self.assertContains(response, "Kinyarwanda")
        self.assertContains(response, "Overtaking Law")
        self.assertContains(response, "Permit Regulations")

        # Qualifications panel.
        self.assertContains(response, "Certified &amp; Active")
        self.assertContains(response, "RNP &amp; ANPAER Approved")
        self.assertContains(response, "Road Law Teaching Diploma")
        self.assertContains(response, "REG-2024-RNP-9402")
        self.assertContains(response, "Nov 20, 2025")

        for asset in ("b3f12.svg", "0ec01.svg", "0c383.svg", "73f2a.svg", "0df9e.svg",
                      "25967.svg", "7d0e5.svg", "16fe8.svg", "a2931.svg", "98163.svg",
                      "b847e.svg", "65946.svg", "711b2.svg", "a366a.svg"):
            self.assertIn(f"/static/figma/{asset}", html)
        self.assertContains(response, "/static/instructor.css")

    def test_admin_panel_uses_figma_frame(self):
        response = self.client.get(reverse("learner:admin_panel"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "learner/admin_panel.html")
        html = response.content.decode()

        # Frame 84:245 — sidebar and header.
        self.assertContains(response, 'data-node-id="84:245"')
        self.assertContains(response, "Academy Platform")
        for label in ("Dashboard", "Users", "Instructors", "Certificates", "Audit Log", "Payments", "Settings"):
            self.assertContains(response, label)
        self.assertContains(response, "Sano Hubert")
        self.assertContains(response, "Platform Administrator")
        self.assertContains(response, "System Administration")
        self.assertContains(response, "Platform health, registrar status, and instructor onboarding.")

        # Stat cards.
        for label, value in (("Total Users", "1,247"), ("Active Learners", "892"),
                             ("Certificates Issued", "456"), ("Revenue Collected", "RWF 2.3M")):
            self.assertContains(response, label)
            self.assertContains(response, value)
        self.assertContains(response, "Through Momo &amp; Card")

        # User registrations and audit log.
        self.assertContains(response, "User Registrations")
        self.assertContains(response, "Search name...")
        self.assertContains(response, "Role: All")
        self.assertContains(response, "Pascal Niyomugabo")
        self.assertContains(response, "Marie-Claire Uwera")
        self.assertContains(response, "Felicien Gasasira")
        self.assertContains(response, "Sylvestre Habimana")
        self.assertContains(response, "School Officer")
        self.assertContains(response, "Suspend")
        self.assertContains(response, "Security &amp; Activity Audit Log")
        self.assertContains(response, "Verified Certification")
        self.assertContains(response, "Automatic Certificate Issued")
        self.assertContains(response, "Revoked License Access")

        # Instructor onboarding.
        self.assertContains(response, "Instructor Onboarding")
        self.assertContains(response, "Karemera Dieudonne")
        self.assertContains(response, "Kigali Driving Academy")
        self.assertContains(response, "Kanyange Alice")
        self.assertContains(response, "Rubavu Road Law School")
        self.assertContains(response, "ANPAER / RNP CREDENTIAL:")
        self.assertContains(response, "Approve")
        self.assertContains(response, "Reject")

        for asset in ("384d5.svg", "1957f.svg", "b1087.svg", "1dc90.svg", "702d8.svg",
                      "07450.svg", "cc531.svg", "6f71c.svg", "ad482.svg", "b46e6.svg",
                      "dc961.svg", "3c747.svg", "08c2c.svg", "b3f12.svg", "7d0e5.svg"):
            self.assertIn(f"/static/figma/{asset}", html)
        self.assertContains(response, "/static/admin_panel.css")

    def test_liveness_check_uses_figma_frame(self):
        response = self.client.get(reverse("learner:liveness_check"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "learner/liveness_check.html")
        html = response.content.decode()

        # Frame 84:594 — status bar, header and checkered band.
        self.assertContains(response, 'data-node-id="84:594"')
        self.assertContains(response, "9:41")
        for node_id in range(610, 645):
            self.assertContains(response, f'data-node-id="84:{node_id}"')
        self.assertContains(response, "Uruhushya Academy")
        self.assertContains(response, "Step 3 of 5")
        self.assertContains(response, "Identity Verification")
        self.assertContains(response, "Verify your identity to unlock exams and certificates.")

        # Instructions, viewfinder and capture action.
        self.assertContains(response, "National ID Comparison")
        self.assertContains(response, "NIDA registration photo")
        self.assertContains(response, "ALIGN FACE HERE")
        self.assertContains(response, "Position your face in the frame and take a photo")
        self.assertContains(response, "Take Photo")

        for asset in ("0730c.png", "13b26.svg", "a6268.svg", "59747.svg",
                      "d0e43.svg", "3b3ac.svg", "69327.svg"):
            self.assertIn(f"/static/figma/{asset}", html)
        self.assertContains(response, "/static/liveness.css")

    def test_sms_verification_uses_figma_frame(self):
        response = self.client.get(reverse("learner:sms_verification"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "learner/sms_verification.html")
        html = response.content.decode()

        self.assertContains(response, 'data-node-id="84:666"')
        self.assertContains(response, "9:41")
        for node_id in range(682, 717):
            self.assertContains(response, f'data-node-id="84:{node_id}"')
        self.assertContains(response, "Uruhushya Academy")
        self.assertContains(response, "Step 4 of 5")
        self.assertContains(response, "Verification Code")
        self.assertContains(response, "We've sent a 6-digit confirmation code to your phone number.")

        self.assertContains(response, "Enter the 6-digit code sent to")
        self.assertContains(response, "+250 788 456 123")
        for node_id, digit in ((728, "4"), (730, "8"), (732, "9"), (734, "2")):
            self.assertContains(response, f'data-node-id="84:{node_id}"')
            self.assertContains(response, digit)
        self.assertContains(response, 'data-node-id="84:727"')
        self.assertContains(response, 'data-node-id="84:735"')
        self.assertContains(response, 'data-node-id="84:737"')
        self.assertContains(response, "Didn't receive code?")
        self.assertContains(response, "Resend code")
        self.assertContains(response, "00:45")
        self.assertContains(response, "Verify")

        for asset in ("b4058.svg", "13b26.svg", "a6268.svg", "59747.svg", "d0e43.svg"):
            self.assertIn(f"/static/figma/{asset}", html)
        self.assertContains(response, "/static/sms_verification.css")

    def test_password_recovery_uses_figma_frame(self):
        response = self.client.get(reverse("learner:password_recovery"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "learner/password_recovery.html")
        html = response.content.decode()

        self.assertContains(response, 'data-node-id="84:751"')
        self.assertContains(response, "9:41")
        for node_id in range(766, 801):
            self.assertContains(response, f'data-node-id="84:{node_id}"')
        self.assertContains(response, "Uruhushya Academy")
        self.assertContains(response, "Reset Password")
        self.assertContains(response, "Follow the instructions to safely recover your account credentials.")

        self.assertContains(response, "1. Request Recovery Link")
        self.assertContains(response, "PHONE NUMBER OR EMAIL")
        self.assertContains(response, "+250 788 123 456")
        self.assertContains(response, "Send Recovery Code")
        self.assertContains(response, "2. Enter Code &amp; New Password")
        self.assertContains(response, "ACTIVE")
        self.assertContains(response, "6-DIGIT RECOVERY CODE")
        self.assertContains(response, "5 9 1 2 0 4")
        self.assertContains(response, "NEW PASSWORD")
        self.assertContains(response, "Update Password")
        self.assertContains(response, "Back to Login")

        for asset in ("b447b.svg", "83d49.svg", "89e45.svg", "f013c.svg",
                      "13b26.svg", "a6268.svg", "59747.svg", "d0e43.svg"):
            self.assertIn(f"/static/figma/{asset}", html)
        self.assertContains(response, "/static/password_recovery.css")

    def test_quiz_results_uses_figma_frame(self):
        response = self.client.get(reverse("learner:quiz_results"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "learner/quiz_results.html")
        html = response.content.decode()

        self.assertContains(response, 'data-node-id="84:837"')
        self.assertContains(response, "9:41")
        for node_id in range(851, 886):
            self.assertContains(response, f'data-node-id="84:{node_id}"')
        self.assertContains(response, "Uruhushya Academy")
        self.assertContains(response, "Quiz Summary")
        self.assertContains(response, "Congratulations on completing this practice module.")

        self.assertContains(response, "80%")
        self.assertContains(response, "PASSED")
        self.assertContains(response, "Quiz Passed!")
        self.assertContains(response, "Score: 8 / 10 correct answers")
        self.assertContains(response, "3 questions added to your review queue")
        self.assertContains(response, "Topic Accuracy")
        self.assertContains(response, "Road Signs")
        self.assertContains(response, "90%")
        self.assertContains(response, "Penalties &amp; Fees")
        self.assertContains(response, "70%")
        self.assertContains(response, "Next Lesson")

        for asset in ("e6be7.svg", "87f08.svg", "13b26.svg", "a6268.svg", "59747.svg"):
            self.assertIn(f"/static/figma/{asset}", html)
        self.assertContains(response, "/static/quiz_results.css")

    def test_payment_uses_figma_frame(self):
        response = self.client.get(reverse("learner:payment"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "learner/payment.html")
        html = response.content.decode()

        self.assertContains(response, 'data-node-id="84:922"')
        self.assertContains(response, "9:41")
        for node_id in range(937, 972):
            self.assertContains(response, f'data-node-id="84:{node_id}"')
        self.assertContains(response, "Uruhushya Academy")
        self.assertContains(response, "Unlock Full Access")
        self.assertContains(response, "Get unlimited testing, exams, and verified certificates.")

        self.assertContains(response, "Rwanda Traffic Laws")
        self.assertContains(response, "Complete Interactive Course")
        self.assertContains(response, "15,000 RWF")
        self.assertContains(response, "One-time payment")
        self.assertContains(response, "SELECT PAYMENT METHOD")
        self.assertContains(response, "MTN Mobile Money")
        self.assertContains(response, "Airtel Money")
        self.assertContains(response, "MTN MOMO PHONE NUMBER")
        self.assertContains(response, "+250")
        self.assertContains(response, "788 123 456")
        self.assertContains(response, "Secured with industry-standard 256-bit encryption")
        self.assertContains(response, "Pay Now")
        self.assertContains(response, "Terms of Use &amp; Refund Policies")

        for asset in ("ae400.svg", "b4672.svg", "4f10c.svg", "817fe.svg",
                      "13b26.svg", "a6268.svg", "59747.svg"):
            self.assertIn(f"/static/figma/{asset}", html)
        self.assertContains(response, "/static/payment.css")

    def test_spaced_repetition_uses_figma_frame(self):
        response = self.client.get(reverse("learner:spaced_repetition"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "learner/spaced_repetition.html")
        html = response.content.decode()

        self.assertContains(response, 'data-node-id="84:1013"')
        self.assertContains(response, "9:41")
        for node_id in range(1028, 1063):
            self.assertContains(response, f'data-node-id="84:{node_id}"')
        self.assertContains(response, "Uruhushya Academy")
        self.assertContains(response, "Daily Review")
        self.assertContains(response, "Reinforce key concepts with scientific spaced repetition.")

        self.assertContains(response, "STREAK")
        self.assertContains(response, "12 Days 🔥")
        self.assertContains(response, "REVIEWED")
        self.assertContains(response, "234 Cards")
        self.assertContains(response, "MASTERY")
        self.assertContains(response, "78%")
        self.assertContains(response, "QUESTION 1 OF 5")
        self.assertContains(response, "DUE TODAY")
        self.assertContains(response, "absolute maximum speed limit")
        self.assertContains(response, "40 km/h")
        self.assertContains(response, "How easily did you recall this?")
        for label, interval in (("Again", "&lt;1m"), ("Hard", "12h"), ("Good", "2d"), ("Easy", "4d")):
            self.assertContains(response, label)
            self.assertContains(response, interval)

        for asset in ("d0e43.svg", "13b26.svg", "a6268.svg", "59747.svg"):
            self.assertIn(f"/static/figma/{asset}", html)
        self.assertContains(response, "/static/spaced_repetition.css")
