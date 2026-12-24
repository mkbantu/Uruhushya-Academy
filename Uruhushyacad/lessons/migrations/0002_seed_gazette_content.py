"""Seed the official gazette as one academic content record."""

from datetime import date
from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.files.storage import default_storage
from django.db import migrations


CONTENT_DEFAULTS = {
    "title": "Lesson 9 - Traffic signs",
    "summary": (
        "Road traffic rules from the Official Gazette of 26/02/2015 "
        "(Presidential Order 25/01): driving licence, speed limits, vehicle "
        "equipment and the National Road Safety Committee."
    ),
    "source_reference": "Official Gazette n° Special of 26/02/2015",
    "published_on": date(2015, 2, 26),
    "language": "en",
    "position": 9,
    "is_published": True,
    "study_timer": "12:45",
    "video_duration": "6:15",
    "pass_mark": 70,
    "checkpoint_hint": (
        "Choose the sign family that tells you what to do instead of "
        "warning you about a hazard."
    ),
    "checkpoint_success_note": "Correct - regulatory signs give an order you must obey.",
    "checkpoint_error_note": "Not quite. Hint: red signs give orders you must obey.",
    "locked_label": "Locked",
    "unlocked_label": "Unlocked",
    "checkpoint_completed_status": "Completed",
    "next_locked_label": "Next lesson locked",
    "next_locked_note": (
        "Finish the reading and complete the checkpoint to unlock the next lesson."
    ),
    "next_unlocked_label": "Continue to lesson quiz",
    "next_unlocked_note": "Checkpoint complete. Continue to the lesson quiz.",
}

SECTIONS = [
    {
        "kind": "intro",
        "body": (
            "Traffic signs in Rwanda follow the Geneva Convention: shapes and "
            "colours tell you the rule before you read the text."
        ),
    },
    {
        "kind": "track",
        "label": "Stay on track",
        "body": (
            "Finish the reading, complete the checkpoint, and keep your study "
            "session active to unlock the next lesson."
        ),
    },
    {"kind": "progression", "label": "Lesson progression"},
    {
        "kind": "checkpoint",
        "label": "Knowledge checkpoint",
        "body": (
            "Choose the sign family that tells you what to do instead of "
            "warning you about a hazard."
        ),
    },
    {
        "kind": "video",
        "label": "Video: Understanding Mandatory Traffic Signs",
        "body": (
            "Watch this explainer video to reinforce your understanding of "
            "mandatory sign recognition."
        ),
    },
    {"kind": "sign_families", "label": "Three sign families"},
    {
        "kind": "sign_family",
        "label": "Regulatory",
        "body": "Red circle - order. e.g. Stop, no entry.",
        "icon": "figma/lesson-regulatory.svg",
        "page_number": 5,
    },
    {
        "kind": "sign_family",
        "label": "Warning",
        "body": "Triangle - hazard ahead.",
        "icon": "figma/lesson-triangle-large.svg",
        "variant": "warning",
        "page_number": 10,
    },
    {
        "kind": "sign_family",
        "label": "Informative",
        "body": "Blue - direction, parking, service.",
        "icon": "figma/lesson-info-large.svg",
        "variant": "info",
        "page_number": 5,
    },
    {
        "kind": "speed_limits",
        "label": "Speed limits",
        "body": (
            "Inside built-up areas: 40-60 km/h. Outside: up to 100 km/h on "
            "selected highways."
        ),
        "page_number": 7,
    },
    {"kind": "speed_limit", "label": "60", "variant": "red", "page_number": 7},
    {"kind": "speed_limit", "label": "100", "variant": "gray", "page_number": 7},
    {
        "kind": "memory_tip",
        "label": "Memory tip",
        "body": "RED = obey. YELLOW = warn. BLUE = inform (legally advise).",
    },
    {"kind": "requirements", "label": "Completion requirements"},
]

PROGRESSION_STEPS = [
    {
        "label": "Read the introduction",
        "status": "Completed",
        "icon": "figma/lesson-check.svg",
        "is_complete": True,
    },
    {
        "label": "Review the three sign families",
        "status": "Completed",
        "icon": "figma/lesson-check.svg",
        "is_complete": True,
    },
    {
        "label": "Complete the knowledge checkpoint",
        "status": "Required before Next",
        "icon": "figma/lesson-step3.svg",
        "is_complete": False,
    },
    {
        "label": "Unlock Next lesson",
        "status": "Locked until checkpoint is complete",
        "variant": "locked",
        "marker": "4",
        "is_complete": False,
    },
]

REQUIREMENT_STEPS = [
    {
        "label": "Read the introduction and sign families",
        "icon": "figma/lesson-check-small.svg",
        "is_complete": True,
    },
    {
        "label": "Complete the knowledge checkpoint",
        "icon": "figma/lesson-unchecked.svg",
        "is_complete": False,
    },
    {
        "label": "Keep your study timer active",
        "icon": "figma/lesson-unchecked.svg",
        "is_complete": False,
    },
]

CHECKPOINT_OPTIONS = [
    {
        "label": "Regulatory",
        "description": "Red circle with an order or rule.",
        "icon": "figma/lesson-option-regulatory.svg",
        "is_correct": True,
    },
    {
        "label": "Warning",
        "description": "Triangle that warns you about a hazard ahead.",
        "icon": "figma/lesson-triangle.svg",
        "variant": "warning",
    },
    {
        "label": "Informative",
        "description": "Blue sign that gives directions, parking, or service information.",
        "icon": "figma/lesson-info-option.svg",
        "variant": "info",
    },
]


def seed(apps, schema_editor):
    AcademicContent = apps.get_model("lessons", "AcademicContent")
    ContentSection = apps.get_model("lessons", "ContentSection")
    LessonStep = apps.get_model("lessons", "LessonStep")
    CheckpointOption = apps.get_model("lessons", "CheckpointOption")

    content, _ = AcademicContent.objects.update_or_create(
        slug="traffic-signs", defaults=CONTENT_DEFAULTS
    )

    source = (
        settings.BASE_DIR.parent
        / "docs"
        / "gazette"
        / "official-gazette-road-traffic-law-2015.pdf"
    )
    if source.exists():
        name = "academic-content/" + source.name
        if not default_storage.exists(name):
            with source.open("rb") as handle:
                default_storage.save(name, File(handle))
        content.source_file.name = name
        content.save(update_fields=["source_file"])

    ContentSection.objects.filter(content=content).delete()
    for order, data in enumerate(SECTIONS, start=1):
        ContentSection.objects.create(content=content, order=order, **data)

    LessonStep.objects.filter(content=content).delete()
    for order, data in enumerate(PROGRESSION_STEPS, start=1):
        LessonStep.objects.create(
            content=content, group="progression", order=order, **data
        )
    for order, data in enumerate(REQUIREMENT_STEPS, start=1):
        LessonStep.objects.create(
            content=content, group="requirement", order=order, **data
        )

    CheckpointOption.objects.filter(content=content).delete()
    for order, data in enumerate(CHECKPOINT_OPTIONS, start=1):
        CheckpointOption.objects.create(content=content, order=order, **data)


def unseed(apps, schema_editor):
    AcademicContent = apps.get_model("lessons", "AcademicContent")
    AcademicContent.objects.filter(slug="traffic-signs").delete()


class Migration(migrations.Migration):
    dependencies = [
        ("lessons", "0001_initial"),
    ]

    operations = [migrations.RunPython(seed, unseed)]
