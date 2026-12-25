from django import forms

from .models import ContactMessage


class ContactForm(forms.ModelForm):
    phone = forms.CharField(max_length=25)

    class Meta:
        model = ContactMessage
        fields = ("name", "phone", "email", "message")
        widgets = {
            "name": forms.TextInput(attrs={"class": "ld-contact-input", "placeholder": "Full name"}),
            "phone": forms.TextInput(attrs={"class": "ld-contact-input", "placeholder": "+250 788 000 000"}),
            "email": forms.EmailInput(attrs={"class": "ld-contact-input", "placeholder": "name@example.com"}),
            "message": forms.Textarea(
                attrs={"class": "ld-contact-textarea", "rows": 4, "placeholder": "How can we help?"}
            ),
        }

    def clean_phone(self):
        return "".join(c for c in self.cleaned_data["phone"].strip() if c not in " -")
