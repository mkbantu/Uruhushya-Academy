from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("", include("accounts.urls")),
    path("", include("lessons.urls")),
    path("", include("assessment.urls")),
    path("", include("checkins.urls")),
    path("", include("certificates.urls")),
    path("", include("payments.urls")),
    path("", include("audit.urls")),
    path("", include("teacher.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
