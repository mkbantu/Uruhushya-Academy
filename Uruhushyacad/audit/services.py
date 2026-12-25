from .models import AuditLog


def get_client_ip(request):
    forwarded = request.META.get("HTTP_X_FORWARDED_FOR")
    if forwarded:
        return forwarded.split(",")[0].strip()
    return request.META.get("REMOTE_ADDR")


def log_event(request, action, target="", detail="", actor=None):
    """Record an audit event. Safe to call when request/user is missing."""
    user = actor
    if user is None and request is not None:
        user = getattr(request, "user", None)
        if user is not None and not getattr(user, "is_authenticated", False):
            user = None
    return AuditLog.objects.create(
        actor=user,
        action=action,
        target=str(target)[:200],
        detail=detail,
        ip_address=get_client_ip(request) if request is not None else None,
    )
