from django.shortcuts import render


def dashboard(request):
    """Figma frames 1:1079 (mobile) and 75:409 (desktop)."""
    return render(request, "learner/dashboard.html", {"active": "dashboard"})


def lesson(request):
    """Figma frames 1:1127 (mobile) and 1:1362 (desktop)."""
    return render(request, "learner/lesson.html", {"active": "lesson"})


def quiz(request):
    """Figma frames 1:1160 (mobile) and 1:1393 (desktop)."""
    return render(request, "learner/quiz.html", {"active": "quiz"})


def checkin(request):
    """Figma frames 1:1190 (mobile) and 75:619 (desktop)."""
    return render(request, "learner/checkin.html", {"active": "checkin"})


def certificate(request):
    """Figma frames 1:1208 (mobile) and 75:756 (desktop)."""
    return render(request, "learner/certificate.html", {"active": "certificate"})


def verification(request):
    """Figma frames 1:1231 (mobile) and 75:863 (desktop)."""
    return render(request, "learner/verification.html", {"active": "verification"})


def school_officer(request):
    """Figma frame 1:1489 (school officer dashboard, desktop)."""
    instructors = [
        {"row": "10:954", "name_id": "1:1529", "spec_id": "1:1530", "docs_id": "1:1531",
         "reg_id": "10:955", "badge_id": "10:956", "status_id": "1:1534",
         "name": "Mukinisha J.", "specialisation": "Road law", "documents": "Diploma + T.Cert",
         "registration": "[registration no.]", "status": "Certified", "tone": "pass"},
        {"row": "10:957", "name_id": "1:1536", "spec_id": "1:1537", "docs_id": "10:958",
         "reg_id": "1:1539", "badge_id": "10:959", "status_id": "1:1541",
         "name": "Uwase A.", "specialisation": "Road law", "documents": "Diploma + T.Cert",
         "registration": "RL-6307", "status": "Certified", "tone": "pass"},
        {"row": "10:960", "name_id": "1:1543", "spec_id": "1:1544", "docs_id": "10:961",
         "reg_id": "1:1546", "badge_id": "10:962", "status_id": "1:1548",
         "name": "Habimana P.", "specialisation": "Road law", "documents": "Diploma only",
         "registration": "RL-2210", "status": "Pending", "tone": "warn"},
        {"row": "10:963", "name_id": "1:1550", "spec_id": "10:964", "docs_id": "1:1552",
         "reg_id": "1:1553", "badge_id": "10:965", "status_id": "10:966",
         "name": "Nsengimana S.", "specialisation": "Technical", "documents": "Teaching cert",
         "registration": "TD-1188", "status": "Expiring", "tone": "fail"},
    ]
    learners = [
        {"row": "13:841", "name_id": "13:842", "name": "Niyonsaba C.", "completion": "42%",
         "time": "18 min", "check": "Pending", "attempts": "3 / 5", "iv_id": "13:847",
         "iv": "Pending", "iv_tone": "warn", "st_id": "13:849", "status": "Overdue",
         "st_tone": "fail", "fu_id": "13:851", "follow": "Follow up", "fu_tone": "solid"},
        {"row": "13:853", "name_id": "13:854", "name": "Uwamahoro E.", "completion": "68%",
         "time": "41 min", "check": "Failed", "attempts": "2 / 3", "iv_id": "13:859",
         "iv": "Pending", "iv_tone": "warn", "st_id": "13:861", "status": "Inactive",
         "st_tone": "fail", "fu_id": "13:863", "follow": "Follow up", "fu_tone": "solid"},
        {"row": "13:865", "name_id": "13:866", "name": "Niyomugabo A.", "completion": "31%",
         "time": "12 min", "check": "Not started", "attempts": "0 / 3", "iv_id": "13:871",
         "iv": "Pending", "iv_tone": "warn", "st_id": "13:873", "status": "Overdue",
         "st_tone": "fail", "fu_id": "13:875", "follow": "Follow up", "fu_tone": "solid"},
        {"row": "13:877", "name_id": "13:878", "name": "Mukamurara J.", "completion": "85%",
         "time": "56 min", "check": "Passed", "attempts": "1 / 1", "iv_id": "13:883",
         "iv": "Verified", "iv_tone": "pass", "st_id": "13:885", "status": "On track",
         "st_tone": "pass", "fu_id": "13:887", "follow": "Review", "fu_tone": "outline"},
        {"row": "13:889", "name_id": "13:890", "name": "Muhimpundu D.", "completion": "59%",
         "time": "29 min", "check": "Pending", "attempts": "2 / 3", "iv_id": "13:895",
         "iv": "Pending", "iv_tone": "warn", "st_id": "13:897", "status": "Inactive",
         "st_tone": "fail", "fu_id": "13:899", "follow": "Follow up", "fu_tone": "solid"},
        {"row": "13:901", "name_id": "13:902", "name": "Niyitegeka M.", "completion": "74%",
         "time": "48 min", "check": "Passed", "attempts": "1 / 1", "iv_id": "13:907",
         "iv": "Verified", "iv_tone": "pass", "st_id": "13:909", "status": "On track",
         "st_tone": "pass", "fu_id": "13:911", "follow": "Review", "fu_tone": "outline"},
    ]
    nav = [
        ("10:923", "10:924", "Dashboard", False),
        ("10:925", "10:926", "Learners", False),
        ("10:927", "10:928", "Lessons", False),
        ("10:929", "10:930", "Check-ins", False),
        ("10:931", "10:932", "Instructors", True),
        ("10:933", "10:934", "Certificates", False),
        ("10:935", "1:1506", "Reports", False),
        ("13:817", "13:818", "Learner accountability", False),
    ]
    return render(request, "learner/school_officer.html", {
        "active": "school_officer",
        "nav": nav,
        "instructors": instructors,
        "learners": learners,
    })


