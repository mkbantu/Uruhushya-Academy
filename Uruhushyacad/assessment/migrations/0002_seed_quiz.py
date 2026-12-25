"""Seed quiz questions for the single academic content record."""

from django.db import migrations

QUESTIONS = [
    {
        "prompt": "What must a driver carry and show when asked by a qualified agent?",
        "options": [
            ("A driving licence issued by the Rwanda National Police.", True),
            ("Only a national identity card.", False),
            ("A vehicle registration certificate.", False),
            ("Nothing; the police check the database.", False),
        ],
    },
    {
        "prompt": "What is the maximum speed for a public or goods transport vehicle?",
        "options": [
            ("60 km/h", True),
            ("40 km/h", False),
            ("80 km/h", False),
            ("100 km/h", False),
        ],
    },
    {
        "prompt": "Which device controls the maximum road speed of public transport vehicles?",
        "options": [
            ("A speed governor", True),
            ("A rear-view camera", False),
            ("Additional mirrors", False),
            ("A dashboard warning light", False),
        ],
    },
    {
        "prompt": "Which sign family tells you what to do rather than warning you about a hazard?",
        "options": [
            ("Regulatory", True),
            ("Warning", False),
            ("Informative", False),
        ],
    },
]


def seed(apps, schema_editor):
    AcademicContent = apps.get_model("lessons", "AcademicContent")
    QuizQuestion = apps.get_model("assessment", "QuizQuestion")
    QuizOption = apps.get_model("assessment", "QuizOption")

    content = AcademicContent.objects.filter(slug="traffic-signs").first()
    if content is None:
        return

    QuizQuestion.objects.filter(content=content).delete()
    for order, item in enumerate(QUESTIONS, start=1):
        question = QuizQuestion.objects.create(
            content=content, prompt=item["prompt"], order=order
        )
        for option_order, (label, is_correct) in enumerate(item["options"], start=1):
            QuizOption.objects.create(
                question=question,
                label=label,
                is_correct=is_correct,
                order=option_order,
            )


def unseed(apps, schema_editor):
    AcademicContent = apps.get_model("lessons", "AcademicContent")
    QuizQuestion = apps.get_model("assessment", "QuizQuestion")
    content = AcademicContent.objects.filter(slug="traffic-signs").first()
    if content is not None:
        QuizQuestion.objects.filter(content=content).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("lessons", "0002_seed_gazette_content"),
        ("assessment", "0001_initial"),
    ]

    operations = [migrations.RunPython(seed, unseed)]
