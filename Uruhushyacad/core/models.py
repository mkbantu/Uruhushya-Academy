from django.db import models


class SchoolInfo(models.Model):
    """Single source of public-school facts shown on the homepage and receipts."""

    school_name = models.CharField(max_length=150)
    school_name_rw = models.CharField(max_length=150, blank=True)
    school_name_fr = models.CharField(max_length=150, blank=True)
    anpaer_license_no = models.CharField(max_length=50)
    phone = models.CharField(max_length=15)
    email = models.EmailField(blank=True)
    address = models.CharField(max_length=200, blank=True)
    course_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    # One step per line, translated in the same order; used on the public page
    # to explain the path to the official RNP theory test (FR-42).
    rnp_steps = models.TextField(blank=True)
    rnp_steps_rw = models.TextField(blank=True)
    rnp_steps_fr = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "School information"
        verbose_name_plural = "School information"

    def __str__(self):
        return self.school_name

    def steps(self, lang="en"):
        raw = getattr(self, f"rnp_steps_{lang}", "") if lang in ("rw", "fr") else self.rnp_steps
        if not raw:
            raw = self.rnp_steps
        return [line.strip() for line in raw.splitlines() if line.strip()]


class FAQ(models.Model):
    question = models.CharField(max_length=255)
    question_rw = models.CharField(max_length=255, blank=True)
    question_fr = models.CharField(max_length=255, blank=True)
    answer = models.TextField()
    answer_rw = models.TextField(blank=True)
    answer_fr = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.question


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField(blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} ({self.phone})"


class Partner(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField()
    icon = models.FileField(upload_to="partners/", blank=True)
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.name
