from django.urls import path

from . import views

app_name = "certificates"

urlpatterns = [
    path("certificate/", views.certificate, name="certificate"),
    path("verify/", views.verify, name="verify"),
]
