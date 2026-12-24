from django.db import models


class AcademicContent(models.Model):
    """One book of study material.

    The official gazette is stored as a single record: its orders, articles and
    quizzes are sections/options attached to that one record.
    """

    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    summary = models.TextField(blank=True)
    source_file = models.FileField(upload_to="academic-content/", blank=True)
    source_reference = models.CharField(max_length=255, blank=True)
    published_on = models.DateField(null=True, blank=True)
    language = models.CharField(max_length=10, default="en")
    position = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Screen copy — kept in the database so the lesson page is data-driven.
    study_timer = models.CharField(max_length=20, blank=True, default="12:45")
    video_duration = models.CharField(max_length=20, blank=True, default="6:15")
    pass_mark = models.PositiveIntegerField(default=70)
    checkpoint_hint = models.TextField(blank=True)
    checkpoint_success_note = models.TextField(blank=True)
    checkpoint_error_note = models.TextField(blank=True)
    locked_label = models.CharField(max_length=50, blank=True, default="Locked")
    unlocked_label = models.CharField(max_length=50, blank=True, default="Unlocked")
    checkpoint_completed_status = models.CharField(
        max_length=80, blank=True, default="Completed"
    )
    next_locked_label = models.CharField(
        max_length=100, blank=True, default="Next lesson locked"
    )
    next_locked_note = models.TextField(blank=True)
    next_unlocked_label = models.CharField(
        max_length=100, blank=True, default="Continue to lesson quiz"
    )
    next_unlocked_note = models.TextField(blank=True)

    class Meta:
        ordering = ["position", "id"]

    def __str__(self):
        return self.title


class ContentSection(models.Model):
    """A readable block inside the one academic content record."""

    KIND_CHOICES = [
        ("intro", "Introduction"),
        ("track", "Stay on track"),
        ("progression", "Lesson progression"),
        ("checkpoint", "Knowledge checkpoint"),
        ("video", "Video"),
        ("sign_families", "Three sign families"),
        ("sign_family", "Sign family"),
        ("speed_limits", "Speed limits"),
        ("speed_limit", "Speed limit circle"),
        ("memory_tip", "Memory tip"),
        ("requirements", "Completion requirements"),
        ("generic", "Generic section"),
    ]

    content = models.ForeignKey(
        AcademicContent, on_delete=models.CASCADE, related_name="sections"
    )
    kind = models.CharField(max_length=20, choices=KIND_CHOICES, default="generic")
    label = models.CharField(max_length=255, blank=True)
    body = models.TextField(blank=True)
    icon = models.CharField(max_length=100, blank=True)
    variant = models.CharField(max_length=30, blank=True)
    page_number = models.PositiveIntegerField(null=True, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.label or self.get_kind_display()


class LessonStep(models.Model):
    """A progression step or completion requirement on the lesson screen."""

    GROUP_CHOICES = [
        ("progression", "Progression"),
        ("requirement", "Completion requirement"),
    ]

    content = models.ForeignKey(
        AcademicContent, on_delete=models.CASCADE, related_name="steps"
    )
    group = models.CharField(
        max_length=20, choices=GROUP_CHOICES, default="progression"
    )
    label = models.CharField(max_length=255)
    status = models.CharField(max_length=255, blank=True)
    icon = models.CharField(max_length=100, blank=True)
    variant = models.CharField(max_length=30, blank=True)
    marker = models.CharField(max_length=10, blank=True)
    is_complete = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.label


class CheckpointOption(models.Model):
    """A selectable answer in the knowledge checkpoint card."""

    content = models.ForeignKey(
        AcademicContent, on_delete=models.CASCADE, related_name="checkpoint_options"
    )
    label = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=100, blank=True)
    variant = models.CharField(max_length=30, blank=True)
    is_correct = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.label
