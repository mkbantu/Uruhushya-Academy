from django.shortcuts import render

from .models import Partner


def home(request):
    partners = Partner.objects.filter(is_published=True)
    return render(request, "core/home.html", {"partners": partners})
