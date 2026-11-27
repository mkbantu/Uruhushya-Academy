from django.contrib.auth import logout
from django.shortcuts import redirect

from core.models import log_action


def logout_view(request):
    if request.method == "POST":
        log_action(request, "user logged out", request.user.username)
        logout(request)
    return redirect("core:welcome")
