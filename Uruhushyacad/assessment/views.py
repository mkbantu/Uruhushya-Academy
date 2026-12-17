from django.shortcuts import render


def quiz(request):
    return render(request, "assessment/quiz.html")


def quiz_results(request):
    return render(request, "assessment/quiz-results.html")
