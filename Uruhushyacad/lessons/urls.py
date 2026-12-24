from django.urls import path

from . import views

app_name = "lessons"

urlpatterns = [
    path("dashboard/", views.dashboard, name="dashboard"),
    path("lesson/", views.lesson, {"mode": "article"}, name="lesson"),
    path(
        "lesson/article/<int:article_id>/",
        views.lesson,
        {"mode": "article"},
        name="lesson_article",
    ),
    path(
        "lesson/roadmap/",
        views.lesson,
        {"mode": "roadmap"},
        name="lesson_roadmap",
    ),
    path(
        "lesson/gazette/",
        views.lesson,
        {"mode": "gazette"},
        name="lesson_gazette",
    ),
    path(
        "lesson/checkpoint/",
        views.lesson,
        {"mode": "checkpoint"},
        name="lesson_checkpoint",
    ),
    path("review/", views.review, name="review"),
]
