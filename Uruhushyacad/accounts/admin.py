from django.contrib import admin

from .models import InstructorProfile, Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "role", "phone", "national_id", "region", "language")
    list_filter = ("role", "region", "language", "liveness_ok")
    search_fields = ("user__username", "user__email", "phone", "national_id")


@admin.register(InstructorProfile)
class InstructorProfileAdmin(admin.ModelAdmin):
    list_display = ("name", "anpaer_reg_no", "approved", "expires_on")
    list_filter = ("approved", "specialisation")
    search_fields = ("name", "anpaer_reg_no")
