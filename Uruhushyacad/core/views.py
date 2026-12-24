from django.shortcuts import render

from lessons.models import AcademicContent

from .models import Partner


def home(request):
    partners = Partner.objects.filter(is_published=True)
    content = AcademicContent.objects.filter(is_published=True).first()
    return render(
        request, "core/home.html", {"partners": partners, "content": content}
    )
