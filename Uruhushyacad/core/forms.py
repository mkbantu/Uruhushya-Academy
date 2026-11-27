import re

from django import forms
from django.core.exceptions import ValidationError

PROVINCE_CHOICES = (
    ("", "Kigali City / North / South / East / West"),
    ("kigali", "Kigali City"),
    ("north", "North"),
    ("south", "South"),
    ("east", "East"),
    ("west", "West"),
)


class LoginForm(forms.Form):
    """Public login form used by the core access portal."""

    identifier = forms.CharField(
        label="Email Address",
        widget=forms.TextInput(
            attrs={"class": "lg-input", "autocomplete": "username", "inputmode": "email"}
        ),
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(
            attrs={"class": "lg-input", "autocomplete": "current-password"}
        ),
    )
    remember = forms.BooleanField(
        label="Remember me",
        required=False,
        widget=forms.CheckboxInput(attrs={"class": "lg-checkbox"}),
    )


def _normalise_phone(value):
    return "".join(ch for ch in value if ch.isdigit() or ch == "+")


class MobileRegisterForm(forms.Form):
    """Figma frame 1:1038 — identity fields and liveness photo only."""

    national_id = forms.CharField(
        label="National ID number",
        max_length=20,
        widget=forms.TextInput(
            attrs={
                "class": "rg-card-input",
                "placeholder": "1200 5801 4239 1004",
            }
        ),
    )
    full_name = forms.CharField(
        label="Full name",
        max_length=150,
        widget=forms.TextInput(
            attrs={"class": "rg-card-input", "placeholder": "Mukundabantu Mohammed"}
        ),
    )
    phone = forms.CharField(
        label="Phone number",
        max_length=20,
        widget=forms.TextInput(
            attrs={"class": "rg-card-input", "placeholder": "07 93 201 162"}
        ),
    )
    liveness_photo = forms.ImageField(
        label="Liveness photo",
        required=False,
        widget=forms.FileInput(
            attrs={"class": "rg-file-input", "accept": "image/*", "capture": "user"}
        ),
    )

    def clean_national_id(self):
        national_id = re.sub(r"\D", "", self.cleaned_data["national_id"])
        if len(national_id) != 16:
            raise ValidationError("Enter a valid 16-digit national ID number.")
        return national_id

    def clean_phone(self):
        return _normalise_phone(self.cleaned_data["phone"])


class DesktopRegisterForm(forms.Form):
    """Figma frame 75:240 — full account creation fields only."""

    full_name = forms.CharField(
        label="Full Name",
        max_length=150,
        widget=forms.TextInput(
            attrs={"class": "rg-input", "placeholder": "Jean-Claude Nshuti"}
        ),
    )
    email = forms.EmailField(
        label="Email Address",
        widget=forms.EmailInput(
            attrs={"class": "rg-input", "placeholder": "jc.nshuti@domain.rw"}
        ),
    )
    phone = forms.CharField(
        label="Phone Number",
        max_length=20,
        widget=forms.TextInput(
            attrs={"class": "rg-input", "placeholder": "+250 788 000 000"}
        ),
    )
    province = forms.ChoiceField(
        label="Province of Residence",
        choices=PROVINCE_CHOICES,
        widget=forms.Select(attrs={"class": "rg-input"}),
    )
    driving_school = forms.CharField(
        label="Driving School (Optional)",
        required=False,
        max_length=100,
        widget=forms.TextInput(
            attrs={"class": "rg-input", "placeholder": "e.g. Kigali Driving School"}
        ),
    )
    password1 = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={"class": "rg-input", "placeholder": "••••••••"}),
    )
    password2 = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput(attrs={"class": "rg-input", "placeholder": "••••••••"}),
    )
    terms = forms.BooleanField(
        label="I agree to the terms of service and traffic integrity pledge.",
        error_messages={"required": "You must accept the terms to continue."},
        widget=forms.CheckboxInput(attrs={"class": "rg-checkbox"}),
    )

    def clean_phone(self):
        return _normalise_phone(self.cleaned_data["phone"])

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("password1") != cleaned.get("password2"):
            self.add_error("password2", "Passwords do not match.")
        return cleaned


# Legacy import path used by accounts.forms.
RegisterForm = DesktopRegisterForm
