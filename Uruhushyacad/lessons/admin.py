from django.contrib import admin

from .models import AcademicContent, CheckpointOption, ContentSection, LessonStep


class ContentSectionInline(admin.TabularInline):
    model = ContentSection
    extra = 1
    fields = (
        "kind",
        "order_ref",
        "label",
        "label_rw",
        "label_fr",
        "body",
        "body_rw",
        "body_fr",
        "icon",
        "variant",
        "page_number",
        "order",
        "is_published",
    )


class LessonStepInline(admin.TabularInline):
    model = LessonStep
    extra = 1
    fields = (
        "group",
        "label",
        "label_rw",
        "label_fr",
        "status",
        "status_rw",
        "status_fr",
        "icon",
        "variant",
        "marker",
        "is_complete",
        "order",
        "is_published",
    )


class CheckpointOptionInline(admin.TabularInline):
    model = CheckpointOption
    extra = 1
    fields = (
        "label",
        "label_rw",
        "label_fr",
        "description",
        "description_rw",
        "description_fr",
        "icon",
        "variant",
        "is_correct",
        "order",
        "is_published",
    )


@admin.register(AcademicContent)
class AcademicContentAdmin(admin.ModelAdmin):
    list_display = ("title", "source_reference", "language", "is_published", "position")
    list_filter = ("is_published", "language")
    search_fields = ("title", "summary", "source_reference")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [ContentSectionInline, LessonStepInline, CheckpointOptionInline]


@admin.register(ContentSection)
class ContentSectionAdmin(admin.ModelAdmin):
    list_display = ("label", "content", "kind", "order", "is_published")
    list_filter = ("kind", "is_published")
    search_fields = ("label", "body")


@admin.register(LessonStep)
class LessonStepAdmin(admin.ModelAdmin):
    list_display = ("label", "content", "group", "order", "is_complete")
    list_filter = ("group", "is_complete")


@admin.register(CheckpointOption)
class CheckpointOptionAdmin(admin.ModelAdmin):
    list_display = ("label", "content", "is_correct", "order")
    list_filter = ("is_correct",)
