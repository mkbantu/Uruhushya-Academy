from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import get_object_or_404, redirect, render

from assessment.models import QuizOption, QuizQuestion
from lessons.models import AcademicContent, ContentSection

from .forms import AcademicContentForm, ContentSectionForm, QuizOptionForm, QuizQuestionForm


def _get_content(request):
    content_id = request.GET.get("content") or request.POST.get("content")
    if content_id:
        return AcademicContent.objects.filter(pk=content_id).first()
    return AcademicContent.objects.order_by("id").first()


@staff_member_required(login_url="accounts:login")
def dashboard(request):
    contents = AcademicContent.objects.order_by("id")
    content = _get_content(request)
    sections = ContentSection.objects.filter(content=content).order_by("kind", "order", "id") if content else []
    questions = QuizQuestion.objects.filter(content=content).prefetch_related("options").order_by("order", "id") if content else []
    return render(
        request,
        "teacher/dashboard.html",
        {
            "contents": contents,
            "content": content,
            "sections": sections,
            "questions": questions,
            "sections_count": len(sections) if content else 0,
            "questions_count": len(questions) if content else 0,
        },
    )


@staff_member_required(login_url="accounts:login")
def content_add(request):
    if request.method == "POST":
        form = AcademicContentForm(request.POST)
        if form.is_valid():
            content = form.save()
            messages.success(request, "Lesson content created.")
            return redirect(f"/teacher/?content={content.pk}")
    else:
        form = AcademicContentForm()
    return render(request, "teacher/form.html", {"form": form, "heading": "Add lesson content"})


@staff_member_required(login_url="accounts:login")
def content_edit(request, pk):
    content = get_object_or_404(AcademicContent, pk=pk)
    if request.method == "POST":
        form = AcademicContentForm(request.POST, instance=content)
        if form.is_valid():
            form.save()
            messages.success(request, "Lesson content saved.")
            return redirect(f"/teacher/?content={content.pk}")
    else:
        form = AcademicContentForm(instance=content)
    return render(request, "teacher/form.html", {"form": form, "heading": "Edit lesson content", "content": content})


@staff_member_required(login_url="accounts:login")
def section_add(request):
    content = _get_content(request)
    if request.method == "POST":
        form = ContentSectionForm(request.POST)
        if form.is_valid():
            section = form.save()
            messages.success(request, "Section saved.")
            return redirect(f"/teacher/?content={section.content_id}")
    else:
        form = ContentSectionForm(initial={"content": content})
    return render(request, "teacher/form.html", {"form": form, "heading": "Add lesson section"})


@staff_member_required(login_url="accounts:login")
def section_edit(request, pk):
    section = get_object_or_404(ContentSection, pk=pk)
    if request.method == "POST":
        form = ContentSectionForm(request.POST, instance=section)
        if form.is_valid():
            section = form.save()
            messages.success(request, "Section updated.")
            return redirect(f"/teacher/?content={section.content_id}")
    else:
        form = ContentSectionForm(instance=section)
    return render(request, "teacher/form.html", {"form": form, "heading": "Edit lesson section"})


@staff_member_required(login_url="accounts:login")
def question_add(request):
    content = _get_content(request)
    if request.method == "POST":
        form = QuizQuestionForm(request.POST)
        if form.is_valid():
            question = form.save()
            messages.success(request, "Question saved.")
            return redirect(f"/teacher/?content={question.content_id}")
    else:
        form = QuizQuestionForm(initial={"content": content})
    return render(request, "teacher/form.html", {"form": form, "heading": "Add quiz question"})


@staff_member_required(login_url="accounts:login")
def question_edit(request, pk):
    question = get_object_or_404(QuizQuestion, pk=pk)
    if request.method == "POST":
        form = QuizQuestionForm(request.POST, instance=question)
        if form.is_valid():
            question = form.save()
            messages.success(request, "Question updated.")
            return redirect(f"/teacher/?content={question.content_id}")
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
            return redirect(f"/teacher/?content={question.content_id}")
    else:
        form = QuizOptionForm(initial={"question": question})
    return render(request, "teacher/form.html", {"form": form, "heading": "Add option"})


@staff_member_required(login_url="accounts:login")
def option_edit(request, pk):
    option = get_object_or_404(QuizOption, pk=pk)
    if request.method == "POST":
        form = QuizOptionForm(request.POST, instance=option)
        if form.is_valid():
            form.save()
            messages.success(request, "Option updated.")
            return redirect(f"/teacher/?content={option.question.content_id}")
    else:
        form = QuizOptionForm(instance=option)
    return render(request, "teacher/form.html", {"form": form, "heading": "Edit option"})
