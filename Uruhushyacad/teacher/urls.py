from django.urls import path

from . import views

app_name = "teacher"

urlpatterns = [
    path("teacher/", views.dashboard, name="dashboard"),
    path("teacher/content/add/", views.content_add, name="content_add"),
    path("teacher/content/<int:pk>/edit/", views.content_edit, name="content_edit"),
    path("teacher/sections/add/", views.section_add, name="section_add"),
    path("teacher/sections/<int:pk>/edit/", views.section_edit, name="section_edit"),
    path("teacher/questions/add/", views.question_add, name="question_add"),
    path("teacher/questions/<int:pk>/edit/", views.question_edit, name="question_edit"),
    path("teacher/questions/<int:question_id>/options/add/", views.option_add, name="option_add"),
    path("teacher/options/<int:pk>/edit/", views.option_edit, name="option_edit"),
]
