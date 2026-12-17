from django.shortcuts import render


def dashboard(request):
    account = None
    if request.user.is_authenticated:
        account = getattr(request.user, "account", None)
    return render(request, "lessons/dashboard.html", {"account": account})


def lesson(request):
    return render(request, "lessons/lesson.html")


def review(request):
    return render(request, "lessons/review.html")
