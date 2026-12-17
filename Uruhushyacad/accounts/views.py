from django.shortcuts import render


def register(request):
    return render(request, "accounts/register.html")


def login(request):
    return render(request, "accounts/login.html")


def forgot_password(request):
    return render(request, "accounts/forgot-password.html")


def sms_verification(request):
    return render(request, "accounts/sms-verification.html")


def liveness(request):
    return render(request, "accounts/liveness.html")


def school_officer_dashboard(request):
    return render(request, "accounts/school-officer-dashboard.html")


def instructor_dashboard(request):
    return render(request, "accounts/instructor-dashboard.html")


def admin_panel(request):
    return render(request, "accounts/admin.html")
