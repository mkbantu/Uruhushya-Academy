from django import forms

from assessment.models import QuizOption, QuizQuestion
from lessons.models import AcademicContent, ContentSection


class AcademicContentForm(forms.ModelForm):
    class Meta:
        model = AcademicContent
        fields = [
            "title", "slug", "title_rw", "title_fr",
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
