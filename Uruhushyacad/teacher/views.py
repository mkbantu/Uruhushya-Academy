from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import get_object_or_404, redirect, render

from assessment.models import QuizOption, QuizQuestion
from lessons.models import AcademicContent, ContentSection

from .forms import AcademicContentForm, ContentSectionForm, QuizOptionForm, QuizQuestionForm


def _content():
    return AcademicContent.objects.first()


@staff_member_required(login_url="accounts:login")
def dashboard(request):
    content = _content()
    sections = ContentSection.objects.filter(content=content).order_by("kind", "order", "id") if content else []
    questions = QuizQuestion.objects.filter(content=content).prefetch_related("options").order_by("order", "id") if content else []
    return render(
        request,
        "teacher/dashboard.html",
        {
            "content": content,
            "sections": sections,
            "questions": questions,
            "sections_count": len(sections) if content else 0,
            "questions_count": len(questions) if content else 0,
        },
    )


@staff_member_required(login_url="accounts:login")
def content_edit(request):
    content = _content()
    if content is None:
        content = AcademicContent.objects.create(title="New course content", slug="main-content")
    if request.method == "POST":
        form = AcademicContentForm(request.POST, instance=content)
        if form.is_valid():
            form.save()
            messages.success(request, "Lesson content saved.")
            return redirect("teacher:dashboard")
    else:
        form = AcademicContentForm(instance=content)
    return render(request, "teacher/form.html", {"form": form, "heading": "Edit lesson content", "content": content})


@staff_member_required(login_url="accounts:login")
def section_add(request):
    content = _content()
    if request.method == "POST":
        form = ContentSectionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Section saved.")
            return redirect("teacher:dashboard")
    else:
        form = ContentSectionForm(initial={"content": content})
    return render(request, "teacher/form.html", {"form": form, "heading": "Add lesson section"})


@staff_member_required(login_url="accounts:login")
def section_edit(request, pk):
    section = get_object_or_404(ContentSection, pk=pk)
    if request.method == "POST":
        form = ContentSectionForm(request.POST, instance=section)
        if form.is_valid():
            form.save()
            messages.success(request, "Section updated.")
            return redirect("teacher:dashboard")
    else:
        form = ContentSectionForm(instance=section)
    return render(request, "teacher/form.html", {"form": form, "heading": "Edit lesson section"})


@staff_member_required(login_url="accounts:login")
def question_add(request):
    content = _content()
    if request.method == "POST":
        form = QuizQuestionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Question saved.")
            return redirect("teacher:dashboard")
    else:
        form = QuizQuestionForm(initial={"content": content})
    return render(request, "teacher/form.html", {"form": form, "heading": "Add quiz question"})


@staff_member_required(login_url="accounts:login")
def question_edit(request, pk):
    question = get_object_or_404(QuizQuestion, pk=pk)
    if request.method == "POST":
        form = QuizQuestionForm(request.POST, instance=question)
        if form.is_valid():
            form.save()
            messages.success(request, "Question updated.")
            return redirect("teacher:dashboard")
    else:
        form = QuizQuestionForm(instance=question)
    return render(request, "teacher/form.html", {"form": form, "heading": "Edit quiz question"})


@staff_member_required(login_url="accounts:login")
def option_add(request, question_id):
    question = get_object_or_404(QuizQuestion, pk=question_id)
    if request.method == "POST":
        form = QuizOptionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Option saved.")
            return redirect("teacher:dashboard")
    else:
        form = QuizOptionForm(initial={"question": question})
    return render(request, "teacher/form.html", {"form": form, "heading": f"Add option"})


@staff_member_required(login_url="accounts:login")
def option_edit(request, pk):
    option = get_object_or_404(QuizOption, pk=pk)
    if request.method == "POST":
        form = QuizOptionForm(request.POST, instance=option)
        if form.is_valid():
            form.save()
            messages.success(request, "Option updated.")
            return redirect("teacher:dashboard")
    else:
        form = QuizOptionForm(instance=option)
    return render(request, "teacher/form.html", {"form": form, "heading": "Edit option"})
