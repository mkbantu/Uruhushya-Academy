from django.contrib.auth import authenticate, get_user_model, login as auth_login, logout as auth_logout
from django.shortcuts import redirect, render

from audit.services import log_event

from .forms import RegisterForm
from .models import Account


def normalize_phone(value):
    return "".join(char for char in value.strip() if char not in " -")


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            User = get_user_model()
            full_name = form.cleaned_data["full_name"].strip()
            parts = full_name.split(None, 1)
            first_name = parts[0] if parts else ""
            last_name = parts[1] if len(parts) > 1 else ""

            user = User.objects.create_user(
                username=form.cleaned_data["phone"],
                email=form.cleaned_data["email"],
                password=form.cleaned_data["password"],
                first_name=first_name,
                last_name=last_name,
            )
            Account.objects.create(
                user=user,
                phone=form.cleaned_data["phone"],
                province=form.cleaned_data["province"],
                driving_school=form.cleaned_data["driving_school"],
            )
            auth_login(request, user)
            log_event(request, "account_registered", target=user.username)
            return redirect("lessons:dashboard")
    else:
        form = RegisterForm()
    return render(request, "accounts/register.html", {"form": form})


def login(request):
    error = None
    if request.method == "POST":
        identifier = (request.POST.get("identifier") or request.POST.get("email") or "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=identifier, password=password)

        if user is None and identifier:
            User = get_user_model()
            # Try matching by email
            try:
                matched = User.objects.get(email__iexact=identifier)
                user = authenticate(request, username=matched.get_username(), password=password)
            except (User.DoesNotExist, User.MultipleObjectsReturned):
                user = None

        if user is None and identifier:
            # Try matching by Account phone number (accept formatted/local numbers)
            phone = normalize_phone(identifier)
            phone_candidates = [phone]
            if phone.startswith("0"):
                phone_candidates.append(f"+250{phone[1:]}")
            elif phone.startswith("+2500"):
                phone_candidates.append(f"+250{phone[4:]}")
            account = (
                Account.objects.select_related("user")
                .filter(phone__in=phone_candidates)
                .first()
            )
            if account is not None:
                user = authenticate(request, username=account.user.get_username(), password=password)

        if user is not None:
            auth_login(request, user)
            log_event(request, "login", target=user.username)
            next_url = request.POST.get("next") or request.GET.get("next")
            return redirect(next_url or "lessons:dashboard")
        error = "Invalid phone/email or password."
    return render(request, "accounts/login.html", {"error": error, "identifier": request.POST.get("identifier", request.POST.get("email", ""))})


def forgot_password(request):
    return render(request, "accounts/forgot-password.html")


def sms_verification(request):
    if request.method == "POST" and request.user.is_authenticated:
        account = getattr(request.user, "account", None)
        if account:
            account.is_phone_verified = True
            account.save(update_fields=["is_phone_verified"])
            log_event(request, "phone_verified", target=request.user.username)
        return redirect("lessons:dashboard")
    return render(request, "accounts/sms-verification.html")


def liveness(request):
    if request.method == "POST" and request.user.is_authenticated:
        account = getattr(request.user, "account", None)
        if account:
            account.is_identity_verified = True
            account.save(update_fields=["is_identity_verified"])
            log_event(request, "identity_verified", target=request.user.username)
        return redirect("lessons:dashboard")
    return render(request, "accounts/liveness.html")


def logout(request):
    if request.user.is_authenticated:
        log_event(request, "logout", target=request.user.username)
    auth_logout(request)
    return redirect("core:home")


from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.shortcuts import get_object_or_404
from django.db.models import Count

from lessons.models import AcademicContent, ContentSection
from assessment.models import QuizQuestion, QuizOption, QuizAttempt
from .forms import AcademicContentForm, ContentSectionForm, QuizQuestionForm, QuizOptionForm
from audit.models import AuditLog


def school_officer_dashboard(request):
    return render(request, "accounts/school-officer-dashboard.html")


def instructor_dashboard(request):
    return render(request, "accounts/instructor-dashboard.html")


@staff_member_required(login_url="accounts:login")
def admin_panel(request):
    content = AcademicContent.objects.first()
    context = {
        "content": content,
        "contents": AcademicContent.objects.all(),
        "sections_count": ContentSection.objects.filter(content=content).count() if content else 0,
        "questions_count": QuizQuestion.objects.filter(content=content).count() if content else 0,
        "attempts_count": QuizAttempt.objects.count(),
        "users_count": get_user_model().objects.count(),
        "recent_logs": AuditLog.objects.select_related("actor")[:8],
    }
    return render(request, "accounts/admin.html", context)


@staff_member_required(login_url="accounts:login")
def content_edit(request):
    content = AcademicContent.objects.first()
    if content is None:
        content = AcademicContent.objects.create(title="New course content", slug="main-content")
    if request.method == "POST":
        form = AcademicContentForm(request.POST, instance=content)
        if form.is_valid():
            form.save()
            messages.success(request, "Content saved.")
            return redirect("accounts:admin_panel")
    else:
        form = AcademicContentForm(instance=content)
    return render(request, "accounts/content_form.html", {"form": form, "heading": "Edit course content", "content": content})


@staff_member_required(login_url="accounts:login")
def section_list(request):
    content = AcademicContent.objects.first()
    sections = ContentSection.objects.filter(content=content).order_by("kind", "order", "id") if content else ContentSection.objects.none()
    return render(request, "accounts/section_list.html", {"sections": sections, "content": content})


@staff_member_required(login_url="accounts:login")
def section_add(request):
    content = AcademicContent.objects.first()
    if request.method == "POST":
        form = ContentSectionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Section saved.")
            return redirect("accounts:section_list")
    else:
        form = ContentSectionForm(initial={"content": content})
    return render(request, "accounts/content_form.html", {"form": form, "heading": "Add section"})


@staff_member_required(login_url="accounts:login")
def section_edit(request, pk):
    section = get_object_or_404(ContentSection, pk=pk)
    if request.method == "POST":
        form = ContentSectionForm(request.POST, instance=section)
        if form.is_valid():
            form.save()
            messages.success(request, "Section updated.")
            return redirect("accounts:section_list")
    else:
        form = ContentSectionForm(instance=section)
    return render(request, "accounts/content_form.html", {"form": form, "heading": "Edit section"})


@staff_member_required(login_url="accounts:login")
def question_list(request):
    content = AcademicContent.objects.first()
    questions = QuizQuestion.objects.filter(content=content).prefetch_related("options").order_by("order", "id") if content else QuizQuestion.objects.none()
    return render(request, "accounts/question_list.html", {"questions": questions, "content": content})


@staff_member_required(login_url="accounts:login")
def question_add(request):
    content = AcademicContent.objects.first()
    if request.method == "POST":
        form = QuizQuestionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Question saved.")
            return redirect("accounts:question_list")
    else:
        form = QuizQuestionForm(initial={"content": content})
    return render(request, "accounts/content_form.html", {"form": form, "heading": "Add quiz question"})


@staff_member_required(login_url="accounts:login")
def question_edit(request, pk):
    question = get_object_or_404(QuizQuestion, pk=pk)
    if request.method == "POST":
        form = QuizQuestionForm(request.POST, instance=question)
        if form.is_valid():
            form.save()
            messages.success(request, "Question updated.")
            return redirect("accounts:question_list")
    else:
        form = QuizQuestionForm(instance=question)
    return render(request, "accounts/content_form.html", {"form": form, "heading": "Edit quiz question"})


@staff_member_required(login_url="accounts:login")
def option_add(request, question_id):
    question = get_object_or_404(QuizQuestion, pk=question_id)
    if request.method == "POST":
        form = QuizOptionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Option saved.")
            return redirect("accounts:question_list")
    else:
        form = QuizOptionForm(initial={"question": question})
    return render(request, "accounts/content_form.html", {"form": form, "heading": f"Add option: {question.prompt[:50]}"})


@staff_member_required(login_url="accounts:login")
def option_edit(request, pk):
    option = get_object_or_404(QuizOption, pk=pk)
    if request.method == "POST":
        form = QuizOptionForm(request.POST, instance=option)
        if form.is_valid():
            form.save()
            messages.success(request, "Option updated.")
            return redirect("accounts:question_list")
    else:
        form = QuizOptionForm(instance=option)
    return render(request, "accounts/content_form.html", {"form": form, "heading": "Edit option"})
