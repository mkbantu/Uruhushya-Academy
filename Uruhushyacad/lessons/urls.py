from django.urls import path

from . import views

app_name = "lessons"

urlpatterns = [
    path("dashboard/", views.dashboard, name="dashboard"),
    path("lesson/", views.lesson, name="lesson"),
    path("review/", views.review, name="review"),
]
