from django import forms

from core.forms import LoginForm, RegisterForm  # noqa: F401 - legacy import paths

from .models import Language, national_id_validator


class RegisterDetailsForm(forms.Form):
    full_name = forms.CharField(
        label="Full name",
        max_length=150,
        widget=forms.TextInput(attrs={"class": "field", "placeholder": "e.g. Eric Habimana"}),
    )
    email = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(attrs={"class": "field", "placeholder": "you@example.com"}),
    )
    phone = forms.CharField(
        label="Telephone",
        max_length=15,
        widget=forms.TextInput(attrs={"class": "field", "placeholder": "+250 7xx xxx xxx"}),
    )
    national_id = forms.CharField(
        label="National ID number",
        max_length=20,
        validators=[national_id_validator],
        widget=forms.TextInput(attrs={"class": "field", "placeholder": "16 digits"}),
    )
    language = forms.ChoiceField(
        label="Study language",
        choices=Language.choices,
        initial=Language.ENGLISH,
        widget=forms.Select(attrs={"class": "field"}),
    )
    password1 = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={"class": "field", "placeholder": "••••••••"}),
    )
    password2 = forms.CharField(
        label="Confirm password",
        widget=forms.PasswordInput(attrs={"class": "field", "placeholder": "••••••••"}),
    )

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("password1") != cleaned.get("password2"):
            self.add_error("password2", "Passwords do not match.")
        return cleaned
