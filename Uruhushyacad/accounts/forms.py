from django import forms
from django.contrib.auth import get_user_model

from lessons.models import AcademicContent, ContentSection
from assessment.models import QuizQuestion, QuizOption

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


class AcademicContentForm(forms.ModelForm):
    class Meta:
        model = AcademicContent
        fields = [
            "title", "title_rw", "title_fr",
            "summary", "summary_rw", "summary_fr",
            "source_reference", "language", "pass_mark",
            "is_published",
        ]
        widgets = {
            "summary": forms.Textarea(attrs={"rows": 3}),
            "summary_rw": forms.Textarea(attrs={"rows": 3}),
            "summary_fr": forms.Textarea(attrs={"rows": 3}),
        }


class ContentSectionForm(forms.ModelForm):
    class Meta:
        model = ContentSection
        fields = [
            "content", "kind", "order_ref", "label", "label_rw", "label_fr",
            "body", "body_rw", "body_fr", "order", "is_published",
        ]
        widgets = {
            "body": forms.Textarea(attrs={"rows": 4}),
            "body_rw": forms.Textarea(attrs={"rows": 4}),
            "body_fr": forms.Textarea(attrs={"rows": 4}),
        }


class QuizQuestionForm(forms.ModelForm):
    class Meta:
        model = QuizQuestion
        fields = ["content", "prompt", "prompt_rw", "prompt_fr", "order", "is_published"]
        widgets = {
            "prompt": forms.Textarea(attrs={"rows": 3}),
            "prompt_rw": forms.Textarea(attrs={"rows": 3}),
            "prompt_fr": forms.Textarea(attrs={"rows": 3}),
        }


class QuizOptionForm(forms.ModelForm):
    class Meta:
        model = QuizOption
        fields = ["question", "label", "label_rw", "label_fr", "is_correct", "order"]
        widgets = {
            "label": forms.Textarea(attrs={"rows": 2}),
            "label_rw": forms.Textarea(attrs={"rows": 2}),
            "label_fr": forms.Textarea(attrs={"rows": 2}),
        }
