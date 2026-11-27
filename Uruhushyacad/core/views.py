from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.db.models import Q
from django.shortcuts import redirect, render

from accounts.models import Profile, Region, Role

from .forms import DesktopRegisterForm, LoginForm, MobileRegisterForm
from .models import log_action


def home(request):
    return render(request, "core/home.html", {"active": "home"})


def welcome(request):
    """Post-auth welcome destination — the Figma landing page."""
    return render(request, "core/home.html", {"active": "home"})


def courses(request):
    return render(request, "core/courses.html", {"active": "courses"})


def faq(request):
    return render(request, "core/faq.html", {"active": "faq"})


def contact(request):
    return render(request, "core/contact.html", {"active": "contact"})


def login_view(request):
    """Public Figma access portal, available to everyone through core."""
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            identifier = form.cleaned_data["identifier"].strip()
            user = User.objects.filter(
                Q(username__iexact=identifier) | Q(email__iexact=identifier)
            ).first()
            if user is not None:
                user = authenticate(
                    request,
                    username=user.username,
                    password=form.cleaned_data["password"],
                )
            if user is not None:
                login(request, user)
                request.session.set_expiry(1209600 if form.cleaned_data["remember"] else 0)
                log_action(request, "user logged in", user.username)
                return redirect("core:welcome")
            form.add_error(None, "Invalid email/phone or password.")
    else:
        form = LoginForm()
    return render(request, "core/login.html", {"form": form, "active": "login"})


def logout_view(request):
    if request.method == "POST":
        log_action(request, "user logged out", request.user.username)
        logout(request)
    return redirect("core:welcome")


def register_view(request):
    """Serve the two Figma registration frames from one public core view.

    The mobile frame (1:1038) collects identity/liveness details only. The
    desktop frame (75:240) collects the full account details. Both create a
    learner, but only the fields drawn in the submitted frame are required.
    """
    mobile_form = MobileRegisterForm()
    desktop_form = DesktopRegisterForm()

    if request.method == "POST":
        if request.POST.get("screen") == "mobile":
            mobile_form = MobileRegisterForm(request.POST, request.FILES)
            if mobile_form.is_valid():
                phone = mobile_form.cleaned_data["phone"]
                national_id = mobile_form.cleaned_data["national_id"]

                if (
                    User.objects.filter(username__iexact=phone).exists()
                    or Profile.objects.filter(phone=phone).exists()
                ):
                    mobile_form.add_error(
                        "phone", "An account with this phone number already exists."
                    )
                elif Profile.objects.filter(national_id=national_id).exists():
                    mobile_form.add_error(
                        "national_id", "An account with this national ID already exists."
                    )
                else:
                    name_parts = mobile_form.cleaned_data["full_name"].split()
                    # No password is drawn in the mobile Figma frame, so the
                    # account is created with an unusable password.
                    user = User.objects.create_user(
                        username=phone,
                        email="",
                        password=None,
                        first_name=name_parts[0],
                        last_name=" ".join(name_parts[1:]),
                    )
                    profile = user.profile
                    profile.role = Role.LEARNER
                    profile.phone = phone
                    profile.national_id = national_id
                    profile.region = Region.KIGALI
                    liveness_photo = mobile_form.cleaned_data.get("liveness_photo")
                    if liveness_photo:
                        profile.photo = liveness_photo
                        profile.liveness_ok = True
                    profile.save()

                    login(request, user)
                    log_action(request, "learner registered", national_id)
                    return redirect("core:welcome")
        else:
            desktop_form = DesktopRegisterForm(request.POST)
            if desktop_form.is_valid():
                phone = desktop_form.cleaned_data["phone"]

                if (
                    User.objects.filter(username__iexact=phone).exists()
                    or Profile.objects.filter(phone=phone).exists()
                ):
                    desktop_form.add_error(
                        "phone", "An account with this phone number already exists."
                    )
                else:
                    name_parts = desktop_form.cleaned_data["full_name"].split()
                    province = desktop_form.cleaned_data["province"]
                    region = Region.KIGALI if province == "kigali" else Region.OTHER_DISTRICT
                    user = User.objects.create_user(
                        username=phone,
                        email=desktop_form.cleaned_data["email"],
                        password=desktop_form.cleaned_data["password1"],
                        first_name=name_parts[0],
                        last_name=" ".join(name_parts[1:]),
                    )
                    profile = user.profile
                    profile.role = Role.LEARNER
                    profile.phone = phone
                    profile.region = region
                    profile.save()

                    login(request, user)
                    log_action(request, "learner registered", user.username)
                    return redirect("core:welcome")

    return render(
        request,
        "core/register.html",
        {
            "mobile_form": mobile_form,
            "desktop_form": desktop_form,
            "active": "register",
        },
    )
