from django.contrib import admin

from .models import ContactMessage, FAQ, Partner, SchoolInfo


@admin.register(Partner)
class PartnerAdmin(admin.ModelAdmin):
    list_display = ("name", "order", "is_published")
    list_editable = ("order", "is_published")
    list_filter = ("is_published",)
    search_fields = ("name", "description")


admin.site.register(SchoolInfo)
admin.site.register(FAQ)
admin.site.register(ContactMessage)