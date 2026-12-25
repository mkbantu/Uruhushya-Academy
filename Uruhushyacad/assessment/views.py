import random

from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from audit.services import log_event
from core.content_selection import published_contents, selected_content

from .models import QuizAttempt, QuizQuestion


def published_content(request):
    return selected_content(request)


def _question_payload(question, lang):
    options = list(question.options.all())
    # Randomize option order per render to avoid identical consecutive papers (FR-19).
    random.shuffle(options)
    return {"question": question, "options": options}


def quiz(request):
    content = published_content(request)
    questions = []
    if content:
        questions = list(
            QuizQuestion.objects.filter(content=content, is_published=True).prefetch_related("options")
        )

    # FR-16: simple retake delay after a failed attempt (30 seconds).
    delay_seconds = 30
    last_attempt = None
    wait_remaining = 0
    if request.user.is_authenticated and content:
        last_attempt = QuizAttempt.objects.filter(user=request.user, content=content).first()
        if last_attempt and not last_attempt.passed:
            elapsed = (timezone.now() - last_attempt.attempted_at).total_seconds()
            wait_remaining = max(0, int(delay_seconds - elapsed))

    error = None
    if request.method == "POST":
        if not content or not questions:
            error = "No quiz is available."
        elif wait_remaining > 0:
            error = f"Please wait {wait_remaining} seconds before retaking the quiz."
        else:
            answers = {}
            correct = 0
            total = len(questions)
            for question in questions:
                selected = request.POST.get(f"q_{question.id}")
                answers[str(question.id)] = selected
                if selected and question.options.filter(id=selected, is_correct=True).exists():
                    correct += 1
            score = round((correct * 100) / total) if total else 0
            passed = score >= (content.pass_mark or 0)
            attempt = QuizAttempt.objects.create(
                user=request.user if request.user.is_authenticated else None,
                content=content,
                score_percent=score,
                correct_count=correct,
                total_count=total,
                passed=passed,
                answers=answers,
            )
            log_event(request, "quiz_passed" if passed else "quiz_failed",
                      target=f"{content.slug}:{score}%")
            return redirect("assessment:quiz_results", attempt_id=attempt.id)

    return render(
        request,
        "assessment/quiz.html",
        {
            "contents": published_contents(),
            "content": content,
            "questions": questions,
            "error": error,
            "wait_remaining": wait_remaining,
            "last_attempt": last_attempt,
        },
    )


def quiz_results(request, attempt_id=None):
    content = published_content(request)
    attempt = None
    if attempt_id is not None:
        attempt = get_object_or_404(QuizAttempt, id=attempt_id)
        content = attempt.content
    elif request.user.is_authenticated and content:
        attempt = QuizAttempt.objects.filter(user=request.user, content=content).first()

    # Build per-question review for the attempt.
    review = []
    if attempt and content:
        selected = attempt.answers or {}
        for question in QuizQuestion.objects.filter(content=content, is_published=True).prefetch_related("options"):
            chosen = selected.get(str(question.id))
            correct_option = question.options.filter(is_correct=True).first()
            chosen_option = question.options.filter(id=chosen).first() if chosen else None
            review.append(
                {
                    "question": question,
                    "chosen": chosen_option,
                    "correct": correct_option,
                    "is_correct": bool(chosen_option and chosen_option.is_correct),
                }
            )

    return render(
        request,
        "assessment/quiz-results.html",
        {
            "contents": published_contents(),
            "content": content,
            "pass_mark": content.pass_mark if content else 70,
            "attempt": attempt,
            "review": review,
        },
    )
