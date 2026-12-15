from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("register/", views.register, name="register"),
    path("login/", views.login, name="login"),
    path("forgot-password/", views.forgot_password, name="forgot_password"),
    path("sms-verification/", views.sms_verification, name="sms_verification"),
    path("liveness/", views.liveness, name="liveness"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("lesson/", views.lesson, name="lesson"),
    path("quiz/", views.quiz, name="quiz"),
    path("quiz/results/", views.quiz_results, name="quiz_results"),
    path("checkin/", views.checkin, name="checkin"),
    path("certificate/", views.certificate, name="certificate"),
    path("verify/", views.verify, name="verify"),
    path("payment/", views.payment, name="payment"),
    path("review/", views.review, name="review"),
    path("school-officer/", views.school_officer_dashboard, name="school_officer_dashboard"),
    path("instructor/", views.instructor_dashboard, name="instructor_dashboard"),
    path("admin-panel/", views.admin_panel, name="admin_panel"),
]
