from django.contrib import admin

from .models import QuizOption, QuizQuestion


class QuizOptionInline(admin.TabularInline):
    model = QuizOption
    extra = 2
    fields = ("label", "is_correct", "order")


@admin.register(QuizQuestion)
class QuizQuestionAdmin(admin.ModelAdmin):
    list_display = ("prompt", "content", "order", "is_published")
    list_filter = ("is_published",)
    search_fields = ("prompt",)
    inlines = [QuizOptionInline]


@admin.register(QuizOption)
class QuizOptionAdmin(admin.ModelAdmin):
    list_display = ("label", "question", "is_correct", "order")
    list_filter = ("is_correct",)
