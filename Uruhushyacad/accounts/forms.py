from django import forms
from django.contrib.auth import get_user_model

from .models import Account


class RegisterForm(forms.Form):
    full_name = forms.CharField(max_length=150, label="Full Name")
    email = forms.EmailField(label="Email Address")
    phone = forms.CharField(max_length=20, label="Phone Number")
    province = forms.CharField(max_length=50, label="Province of Residence")
    driving_school = forms.CharField(
        max_length=150,
        required=False,
        label="Driving School (Optional)",
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput,
        min_length=8,
    )
    confirm_password = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput,
    )
    terms = forms.BooleanField(
        label="I agree to the terms of service and traffic integrity pledge.",
    )

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        User = get_user_model()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email

    def clean_phone(self):
        phone = "".join(
            char for char in self.cleaned_data["phone"].strip() if char not in " -"
        )
        if Account.objects.filter(phone=phone).exists():
            raise forms.ValidationError("An account with this phone number already exists.")
        User = get_user_model()
        if User.objects.filter(username=phone).exists():
            raise forms.ValidationError("An account with this phone number already exists.")
        return phone

    def clean_province(self):
        return self.cleaned_data["province"].strip()

    def clean_driving_school(self):
        return self.cleaned_data["driving_school"].strip()

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")
        if password and confirm_password and password != confirm_password:
            self.add_error("confirm_password", "Passwords do not match.")
        return cleaned_data
