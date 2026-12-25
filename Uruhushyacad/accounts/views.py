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


def school_officer_dashboard(request):
    return render(request, "accounts/school-officer-dashboard.html")


def instructor_dashboard(request):
    return render(request, "accounts/instructor-dashboard.html")


def admin_panel(request):
    return render(request, "accounts/admin.html")
