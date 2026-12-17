from django.urls import path

from . import views

app_name = "assessment"

urlpatterns = [
    path("quiz/", views.quiz, name="quiz"),
    path("quiz/results/", views.quiz_results, name="quiz_results"),
]
