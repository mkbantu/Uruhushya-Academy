from django.contrib import admin

from .models import AuditLog


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ("timestamp", "action", "user", "target")
    list_filter = ("timestamp",)
    search_fields = ("action", "target", "user__username")
    readonly_fields = ("timestamp",)
    date_hierarchy = "timestamp"
