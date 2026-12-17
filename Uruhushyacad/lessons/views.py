from django.shortcuts import render


def dashboard(request):
    return render(request, "lessons/dashboard.html")


def lesson(request):
    return render(request, "lessons/lesson.html")


def review(request):
    return render(request, "lessons/review.html")
