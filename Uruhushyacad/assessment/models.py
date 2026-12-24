from django.db import models


class QuizQuestion(models.Model):
    """A quiz question belonging to the single academic content record."""

    content = models.ForeignKey(
        "lessons.AcademicContent",
        on_delete=models.CASCADE,
        related_name="quiz_questions",
    )
    section = models.ForeignKey(
        "lessons.ContentSection",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="quiz_questions",
    )
    prompt = models.TextField()
    prompt_rw = models.TextField(blank=True)
    prompt_fr = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.prompt[:80]


class QuizOption(models.Model):
    """An answer option for a quiz question."""

    question = models.ForeignKey(
        QuizQuestion, on_delete=models.CASCADE, related_name="options"
    )
    label = models.TextField()
    label_rw = models.TextField(blank=True)
    label_fr = models.TextField(blank=True)
    is_correct = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.label[:80]
