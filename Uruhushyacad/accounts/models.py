from django.conf import settings
from django.contrib.auth.models import User
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.validators import RegexValidator


class Role(models.TextChoices):
    LEARNER = "learner", "Learner"
    INSTRUCTOR = "instructor", "Instructor"
    SCHOOL_OFFICER = "school_officer", "School Officer"
    RNP_OFFICER = "rnp_officer", "RNP Officer"
    ADMIN = "admin", "Administrator"


class Region(models.TextChoices):
    KIGALI = "kigali", "Rwanda · Kigali"
    OTHER_DISTRICT = "other_district", "Rwanda · Other district"
    EAST_AFRICA = "east_africa", "East Africa · Kenya / Uganda / Tanzania"


class Language(models.TextChoices):
    KINYARWANDA = "kinyarwanda", "Kinyarwanda"
    ENGLISH = "english", "English"
    FRENCH = "french", "French"


national_id_validator = RegexValidator(
    r"^[0-9]{16}$",
    "Enter a valid 16-digit national ID number.",
)


class Profile(models.Model):
    """Identity details shared by everyone on the platform (FR-01…07)."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.LEARNER)
    phone = models.CharField(max_length=15, unique=True)
    national_id = models.CharField(max_length=20, unique=True, validators=[national_id_validator])
    photo = models.ImageField(upload_to="learners/", blank=True, null=True)
    liveness_ok = models.BooleanField(default=False)
    language = models.CharField(max_length=12, choices=Language.choices, default=Language.ENGLISH)
    region = models.CharField(max_length=20, choices=Region.choices, default=Region.KIGALI)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username} ({self.role})"


class InstructorProfile(models.Model):
    """Qualification record enforced by FR-43…49."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="instructor_profile",
    )
    name = models.CharField(max_length=150)
    diploma_cert = models.FileField(upload_to="instructor_qualifications/")
    teaching_cert = models.FileField(upload_to="instructor_qualifications/")
    specialisation = models.CharField(max_length=50, default="road_law")
    anpaer_reg_no = models.CharField(max_length=50)
    approved = models.BooleanField(default=False)
    approved_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="approved_instructors",
    )
    approved_at = models.DateTimeField(null=True, blank=True)
    expires_on = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "instructor qualification"
        verbose_name_plural = "instructor qualifications"

    def __str__(self):
        return f"{self.name} — {self.anpaer_reg_no}"


@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    """Every new user gets a profile; superusers become administrators."""
    if created:
        Profile.objects.create(
            user=instance,
            role=Role.ADMIN if instance.is_superuser else Role.LEARNER,
            phone=instance.username,
            national_id=str(instance.pk).zfill(16),
        )
