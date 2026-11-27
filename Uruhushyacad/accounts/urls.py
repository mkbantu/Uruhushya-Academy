from django.urls import path

from core import views as core_views

from . import views

app_name = "accounts"

urlpatterns = [
    # Legacy aliases: the public screens now live in core, existing links keep working.
    path("login/", core_views.login_view, name="login"),
    path("register/", core_views.register_view, name="register"),
    path("logout/", views.logout_view, name="logout"),
]
