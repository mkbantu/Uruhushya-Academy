from django.shortcuts import render

from lessons.models import AcademicContent

from .models import QuizQuestion


def published_content():
    return AcademicContent.objects.filter(is_published=True).first()


def quiz(request):
    content = published_content()
    questions = []
    if content:
        questions = list(
            QuizQuestion.objects.filter(content=content, is_published=True)
            .prefetch_related("options")
        )
    return render(
        request,
        "assessment/quiz.html",
        {"content": content, "questions": questions},
    )


def quiz_results(request):
    content = published_content()
    return render(
        request,
        "assessment/quiz-results.html",
        {"content": content, "pass_mark": content.pass_mark if content else 70},
    )
