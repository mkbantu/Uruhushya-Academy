from django.contrib import messages
from django.shortcuts import redirect, render

from lessons.models import AcademicContent

from .forms import ContactForm
from .models import FAQ, Partner, SchoolInfo


def _public_context(request):
    school = SchoolInfo.objects.filter(is_active=True).first()
    return {
        "school_info": school,
        "rnp_steps": school.steps(request.session.get("content_lang", "en")) if school else [],
        "faqs": FAQ.objects.filter(is_published=True),
        "partners": Partner.objects.filter(is_published=True),
        "content": AcademicContent.objects.filter(is_published=True).first(),
    }


def home(request):
    return render(request, "core/home.html", _public_context(request))


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you. Your message has been received.")
            return redirect("core:contact")
    else:
        form = ContactForm()
    context = _public_context(request)
    context["form"] = form
    return render(request, "core/contact.html", context)
