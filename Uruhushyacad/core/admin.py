from django.contrib import admin
from .models import SchoolInfo, FAQ, ContactMessage

admin.site.register(SchoolInfo)
admin.site.register(FAQ)
admin.site.register(ContactMessage)