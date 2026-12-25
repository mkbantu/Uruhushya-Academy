from django.contrib import admin

from .models import QuizAttempt, QuizOption, QuizQuestion


class QuizOptionInline(admin.TabularInline):
    model = QuizOption
    extra = 2
    fields = ("label", "label_rw", "label_fr", "is_correct", "order")


@admin.register(QuizQuestion)
class QuizQuestionAdmin(admin.ModelAdmin):
    list_display = ("prompt", "content", "order", "is_published")
    list_filter = ("is_published",)
    search_fields = ("prompt", "prompt_rw", "prompt_fr")
    inlines = [QuizOptionInline]


@admin.register(QuizOption)
class QuizOptionAdmin(admin.ModelAdmin):
    list_display = ("label", "question", "is_correct", "order")
    list_filter = ("is_correct",)

@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ("attempted_at", "user", "content", "score_percent", "passed")
    list_filter = ("passed", "attempted_at")
    readonly_fields = ("user", "content", "score_percent", "correct_count", "total_count", "passed", "answers", "attempted_at")

