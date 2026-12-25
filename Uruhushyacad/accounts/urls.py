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
    path("admin-panel/content/", views.content_edit, name="content_edit"),
    path("admin-panel/sections/", views.section_list, name="section_list"),
    path("admin-panel/sections/add/", views.section_add, name="section_add"),
    path("admin-panel/sections/<int:pk>/edit/", views.section_edit, name="section_edit"),
    path("admin-panel/questions/", views.question_list, name="question_list"),
    path("admin-panel/questions/add/", views.question_add, name="question_add"),
    path("admin-panel/questions/<int:pk>/edit/", views.question_edit, name="question_edit"),
    path("admin-panel/questions/<int:question_id>/options/add/", views.option_add, name="option_add"),
    path("admin-panel/options/<int:pk>/edit/", views.option_edit, name="option_edit"),
]
