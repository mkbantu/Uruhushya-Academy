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


