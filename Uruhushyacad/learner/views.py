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


def instructor_dashboard(request):
    """Figma frame 84:15 (instructor dashboard, desktop)."""
    nav = [
        ("84:62", "84:64", "Dashboard", "84:549", "0ec01.svg", True),
        ("84:65", "84:67", "Lessons", "84:582", "0c383.svg", False),
        ("84:68", "84:70", "Question Bank", "84:576", "73f2a.svg", False),
        ("84:71", "84:73", "Check-ins", "84:564", "0df9e.svg", False),
        ("84:74", "84:76", "Learners", "84:579", "0c383.svg", False),
        ("84:77", "84:79", "My Qualifications", "84:570", "25967.svg", False),
    ]
    stats = [
        ("84:97", "84:98", "84:99", "Active Learners", "84:100", "84:498", "16fe8.svg", "84:102", "84:103", "43", "84:104", "+4 new this week"),
        ("84:105", "84:106", "84:107", "Pending Check-ins", "84:108", "84:501", "a2931.svg", "84:110", "84:111", "5", "84:112", "Requires photo/call verification"),
        ("84:113", "84:114", "84:115", "Questions Created", "84:116", "84:504", "98163.svg", "84:118", "84:119", "128", "84:120", "Across 3 languages"),
        ("84:121", "84:122", "84:123", "Pass Rate", "84:124", "84:507", "b847e.svg", "84:126", "84:127", "74%", "84:128", "Avg. final exam success"),
    ]
    checkins = [
        ("84:145", "84:146", "Alain Mugisha", "84:147", "Today, 10:15 AM", "84:148", "Photo", "84:149", "84:151", "Pending", "pending", "84:152", "84:154", "Start Check-in"),
        ("84:155", "84:156", "Divine Umutoni", "84:157", "Today, 11:30 AM", "84:158", "Call", "84:159", "84:161", "Pending", "pending", "84:162", "84:164", "Start Check-in"),
        ("84:165", "84:166", "Olivier Kwizera", "84:167", "Yesterday, 03:00 PM", "84:168", "Photo", "84:169", "84:171", "Completed", "done", "84:172", "84:173", "No action required"),
        ("84:174", "84:175", "Chantal Ineza", "84:176", "Yesterday, 09:15 AM", "84:177", "Call", "84:178", "84:180", "Missed", "missed", "84:181", "84:182", "No action required"),
    ]
    questions = [
        ("84:192", "84:193", "Ndege cyangwa ibinyabiziga bifite icyerekezo kimwe bibujijwe guhindukira mu muhanda ufunganye?", "84:194", "84:196", "Umuvuduko n'Ibyapa", "84:198", "Kinyarwanda", "84:200", "Hard", "hard"),
        ("84:201", "84:202", "Is a driver permitted to pass another vehicle near a high-pedestrian railway crossing?", "84:203", "84:205", "Overtaking Law", "84:207", "English", "84:209", "Medium", "medium"),
        ("84:210", "84:211", "Quelles sont les sanctions en cas de conduite sans permis au Rwanda?", "84:212", "84:214", "Permit Regulations", "84:216", "French", "84:218", "Medium", "medium"),
    ]
    qualifications = [
        ("84:227", "84:228", "84:516", "84:230", "Road Law Teaching Diploma", "84:231", "Class A Law Instructors Association (ANPAER)"),
        ("84:232", "84:233", "84:519", "84:235", "Teaching Certificate", "84:236", "National Traffic Board (REB & RNP)"),
        ("84:237", "84:238", "84:522", "84:240", "ANPAER/RNP Registration", "84:241", "Ref: REG-2024-RNP-9402"),
    ]
    return render(request, "learner/instructor_dashboard.html", {
        "active": "instructor_dashboard",
        "nav": nav,
        "stats": stats,
        "checkins": checkins,
        "questions": questions,
        "qualifications": qualifications,
    })


