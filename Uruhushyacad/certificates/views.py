from django.shortcuts import render


def certificate(request):
    return render(request, "certificates/certificate.html")


def verify(request):
    return render(request, "certificates/verify.html")
