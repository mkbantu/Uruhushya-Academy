from django.db import models

LANGUAGES = [
    ("en", "English"),
    ("rw", "Kinyarwanda"),
    ("fr", "Français"),
]


class AcademicContent(models.Model):
    """One book of study material.

    The official gazette is stored as a single record: its orders, articles and
    quizzes are sections/options attached to that one record. Every text field
    has a Kinyarwanda (_rw) and French (_fr) version alongside English.
    """

    title = models.CharField(max_length=255)
    title_rw = models.CharField(max_length=255, blank=True)
    title_fr = models.CharField(max_length=255, blank=True)
    slug = models.SlugField(max_length=255, unique=True)
    summary = models.TextField(blank=True)
    summary_rw = models.TextField(blank=True)
    summary_fr = models.TextField(blank=True)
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
    progress_count_of = models.CharField(max_length=20, blank=True, default="of")
    progress_count_of_rw = models.CharField(max_length=20, blank=True)
    progress_count_of_fr = models.CharField(max_length=20, blank=True)
    progress_count_complete = models.CharField(
        max_length=30, blank=True, default="complete"
    )
    progress_count_complete_rw = models.CharField(max_length=30, blank=True)
    progress_count_complete_fr = models.CharField(max_length=30, blank=True)
    checkpoint_hint = models.TextField(blank=True)
    checkpoint_hint_rw = models.TextField(blank=True)
    checkpoint_hint_fr = models.TextField(blank=True)
    checkpoint_success_note = models.TextField(blank=True)
    checkpoint_success_note_rw = models.TextField(blank=True)
    checkpoint_success_note_fr = models.TextField(blank=True)
    checkpoint_error_note = models.TextField(blank=True)
    checkpoint_error_note_rw = models.TextField(blank=True)
    checkpoint_error_note_fr = models.TextField(blank=True)
    locked_label = models.CharField(max_length=50, blank=True, default="Locked")
    locked_label_rw = models.CharField(max_length=50, blank=True)
    locked_label_fr = models.CharField(max_length=50, blank=True)
    unlocked_label = models.CharField(max_length=50, blank=True, default="Unlocked")
    unlocked_label_rw = models.CharField(max_length=50, blank=True)
    unlocked_label_fr = models.CharField(max_length=50, blank=True)
    checkpoint_completed_status = models.CharField(
        max_length=80, blank=True, default="Completed"
    )
    checkpoint_completed_status_rw = models.CharField(max_length=80, blank=True)
    checkpoint_completed_status_fr = models.CharField(max_length=80, blank=True)
    next_locked_label = models.CharField(
        max_length=100, blank=True, default="Next lesson locked"
    )
    next_locked_label_rw = models.CharField(max_length=100, blank=True)
    next_locked_label_fr = models.CharField(max_length=100, blank=True)
    next_locked_note = models.TextField(blank=True)
    next_locked_note_rw = models.TextField(blank=True)
    next_locked_note_fr = models.TextField(blank=True)
    next_unlocked_label = models.CharField(
        max_length=100, blank=True, default="Continue to lesson quiz"
    )
    next_unlocked_label_rw = models.CharField(max_length=100, blank=True)
    next_unlocked_label_fr = models.CharField(max_length=100, blank=True)
    next_unlocked_note = models.TextField(blank=True)
    next_unlocked_note_rw = models.TextField(blank=True)
    next_unlocked_note_fr = models.TextField(blank=True)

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
        ("toc", "Table of contents"),
        ("order", "Legal order heading"),
        ("preamble", "Legal basis / preamble"),
        ("article", "Article"),
        ("closing", "Closing and signatures"),
        ("annex", "Annex"),
        ("generic", "Generic section"),
    ]

    content = models.ForeignKey(
        AcademicContent, on_delete=models.CASCADE, related_name="sections"
    )
    kind = models.CharField(max_length=20, choices=KIND_CHOICES, default="generic")
    order_ref = models.CharField(max_length=30, blank=True)
    label = models.CharField(max_length=255, blank=True)
    label_rw = models.CharField(max_length=255, blank=True)
    label_fr = models.CharField(max_length=255, blank=True)
    body = models.TextField(blank=True)
    body_rw = models.TextField(blank=True)
    body_fr = models.TextField(blank=True)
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
    label_rw = models.CharField(max_length=255, blank=True)
    label_fr = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=255, blank=True)
    status_rw = models.CharField(max_length=255, blank=True)
    status_fr = models.CharField(max_length=255, blank=True)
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
    label_rw = models.CharField(max_length=100, blank=True)
    label_fr = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)
    description_rw = models.TextField(blank=True)
    description_fr = models.TextField(blank=True)
    icon = models.CharField(max_length=100, blank=True)
    variant = models.CharField(max_length=30, blank=True)
    is_correct = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.label
