from django.urls import path

from . import views

app_name = "accounts"

urlpatterns = [
    path("register/", views.register, name="register"),
    path("login/", views.login, name="login"),
    path("logout/", views.logout, name="logout"),
    path("forgot-password/", views.forgot_password, name="forgot_password"),
    path("sms-verification/", views.sms_verification, name="sms_verification"),
    path("liveness/", views.liveness, name="liveness"),
    path("school-officer/", views.school_officer_dashboard, name="school_officer_dashboard"),
    path("instructor/", views.instructor_dashboard, name="instructor_dashboard"),
    path("admin-panel/", views.admin_panel, name="admin_panel"),
]
