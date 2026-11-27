from django.shortcuts import render


def dashboard(request):
    """Figma frames 1:1079 (mobile) and 75:409 (desktop)."""
    return render(request, "learner/dashboard.html", {"active": "dashboard"})


def lesson(request):
    """Figma frames 1:1127 (mobile) and 1:1362 (desktop)."""
    return render(request, "learner/lesson.html", {"active": "lesson"})
