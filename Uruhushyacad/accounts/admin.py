from django.contrib import admin

from .models import Account


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "phone",
        "province",
        "driving_school",
        "national_id",
        "is_phone_verified",
        "is_identity_verified",
        "created_at",
    )
    list_filter = ("is_phone_verified", "is_identity_verified", "province")
    search_fields = ("user__username", "user__email", "phone", "national_id", "province")
