from django.db.models import Prefetch
from django.shortcuts import render

from assessment.models import QuizQuestion

from .models import AcademicContent, CheckpointOption, ContentSection, LessonStep


def published_contents():
    return AcademicContent.objects.filter(is_published=True).prefetch_related(
        Prefetch(
            "sections", queryset=ContentSection.objects.filter(is_published=True)
        ),
        Prefetch("steps", queryset=LessonStep.objects.filter(is_published=True)),
        Prefetch(
            "checkpoint_options",
            queryset=CheckpointOption.objects.filter(is_published=True),
        ),
    )


def dashboard(request):
    account = None
    if request.user.is_authenticated:
        account = getattr(request.user, "account", None)
    contents = list(published_contents())
    progress = [
        step
        for content in contents
        for step in content.steps.all()
        if step.group == "progression"
    ]
    progress_done = sum(1 for step in progress if step.is_complete)
    progress_total = len(progress)
    return render(
        request,
        "lessons/dashboard.html",
        {
            "account": account,
            "contents": contents,
            "content": contents[0] if contents else None,
            "progress_done": progress_done,
            "progress_total": progress_total,
            "progress_percent": (
                round(progress_done * 100 / progress_total) if progress_total else 0
            ),
            "section_count": sum(len(c.sections.all()) for c in contents),
            "question_count": QuizQuestion.objects.filter(
                content__in=contents, is_published=True
            ).count(),
        },
    )


def lesson(request):
    content = published_contents().first()
    sections = {}
    steps = list(content.steps.all()) if content else []
    progress_steps = [step for step in steps if step.group == "progression"]
    requirements = [step for step in steps if step.group == "requirement"]

    if content:
        for section in content.sections.all():
            sections.setdefault(section.kind, []).append(section)

    return render(
        request,
        "lessons/lesson.html",
        {
            "content": content,
            "sections": sections,
            "progress_steps": progress_steps,
            "requirements": requirements,
            "checkpoint_options": (
                list(content.checkpoint_options.all()) if content else []
            ),
            "progress_total": len(progress_steps),
            "progress_done": sum(1 for step in progress_steps if step.is_complete),
        },
    )


def review(request):
    contents = list(published_contents())
    return render(
        request,
        "lessons/review.html",
        {"contents": contents, "content": contents[0] if contents else None},
    )
