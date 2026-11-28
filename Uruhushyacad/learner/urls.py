from django.urls import path

from . import views

app_name = "learner"

urlpatterns = [
    path("dashboard/", views.dashboard, name="dashboard"),
    path("lesson/", views.lesson, name="lesson"),
    path("quiz/", views.quiz, name="quiz"),
    path("check-in/", views.checkin, name="checkin"),
    path("certificate/", views.certificate, name="certificate"),
    path("verify/", views.verification, name="verification"),
    path("school-officer/", views.school_officer, name="school_officer"),
    path("instructor/", views.instructor_dashboard, name="instructor_dashboard"),
    path("admin/", views.admin_panel, name="admin_panel"),
    path("liveness/", views.liveness_check, name="liveness_check"),
    path("sms-verification/", views.sms_verification, name="sms_verification"),
    path("password-recovery/", views.password_recovery, name="password_recovery"),
    path("quiz-results/", views.quiz_results, name="quiz_results"),
    path("payment/", views.payment, name="payment"),
    path("review/", views.spaced_repetition, name="spaced_repetition"),
]
