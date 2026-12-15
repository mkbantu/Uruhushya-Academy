from django.shortcuts import render


def home(request):
    return render(request, "core/home.html")


def register(request):
    return render(request, "core/register.html")


def login(request):
    return render(request, "core/login.html")


def forgot_password(request):
    return render(request, "core/forgot-password.html")


def sms_verification(request):
    return render(request, "core/sms-verification.html")


def liveness(request):
    return render(request, "core/liveness.html")


def dashboard(request):
    return render(request, "core/dashboard.html")


def lesson(request):
    return render(request, "core/lesson.html")


def quiz(request):
    return render(request, "core/quiz.html")


def quiz_results(request):
    return render(request, "core/quiz-results.html")


def checkin(request):
    return render(request, "core/checkin.html")


def certificate(request):
    return render(request, "core/certificate.html")


def verify(request):
    return render(request, "core/verify.html")


def payment(request):
    return render(request, "core/payment.html")


def review(request):
    return render(request, "core/review.html")


def school_officer_dashboard(request):
    return render(request, "core/school-officer-dashboard.html")


def instructor_dashboard(request):
    return render(request, "core/instructor-dashboard.html")


def admin_panel(request):
    return render(request, "core/admin.html")
