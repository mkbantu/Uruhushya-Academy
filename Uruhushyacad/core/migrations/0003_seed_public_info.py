"""Seed the public school facts, trilingual FAQs and partner cards.

Keeps the homepage DB-driven (FR-40, FR-41, FR-42) with no hardcoded licence
number or price in templates. Re-running is safe (get_or_create).
"""
from django.db import migrations


SCHOOL = dict(
    school_name="Uruhushya Academy Partner Driving School",
    school_name_rw="Ishuri ry’Ubuhugura ry’Abashoferi ry’Uruhushya Academy",
    school_name_fr="Auto-école partenaire Uruhushya Academy",
    # Replace with the real ANPAER licence number of the partner driving school.
    anpaer_license_no="ANPAER-2026-RW-0148",
    phone="+250 788 000 000",
    email="info@uruhushyaacademy.rw",
    address="Kigali, Rwanda",
    course_price="15000.00",
    rnp_steps=(
        "Register with your national ID and verify your phone and liveness photo.\n"
        "Study the approved road-law lessons and pass the randomized quizzes.\n"
        "Complete identity check-ins and obtain your verifiable training certificate.\n"
        "Apply and pay for the Provisional Driving Licence (PDL) on Irembo.\n"
        "Book and pass the official RNP theory test at an accredited centre."
    ),
    rnp_steps_rw=(
        "Iyandikishe ukoresheje indangamuntu yawe, wemeze telefone n’ifoto y’isura.\n"
        "Soma ibyigisho byemewe by’amategeko y’umuhanda utsinde ibibazo by’igerageza.\n"
        "Rangiza kugenzura indangamuntu ubone icyemezo cyemewe.\n"
        "Saba kandi wishyure Provisional Driving Licence (PDL) kuri Irembo.\n"
        "Korera igerageza ryemewe rya RNP ku kigo cyemewe."
    ),
    rnp_steps_fr=(
        "Inscrivez-vous avec votre carte d'identité et vérifiez votre téléphone et votre photo.\n"
        "Étudiez les leçons approuvées et réussissez les quiz aléatoires.\n"
        "Effectuez les contrôles d'identité et obtenez votre certificat vérifiable.\n"
        "Demandez et payez le Permis de Conduire Provisoire (PDL) sur Irembo.\n"
        "Passez l'examen théorique officiel de la RNP dans un centre agréé."
    ),
)

FAQS = [
    (
        1,
        "Is this an official RNP driving theory test?",
        "Ese iyi ni igerageza ryemewe rya RNP?",
        "S'agit-il de l'examen théorique officiel de la RNP ?",
        "No. Uruhushya Academy provides the required road-law training and a verifiable "
        "training certificate issued by our ANPAER-accredited partner school. The official "
        "theory test is still conducted by the Rwanda National Police at accredited centres.",
        "Oya. Uruhushya Academy itanga amahugurwa y’amategeko y’umuhanda n’icyemezo "
        "cyemewe cyatangwa n’ishuri ryacu ryemewe na ANPAER. Igerageza ryemewe rikorwa "
        "na Polisi y’u Rwanda (RNP) ku bigo byemewe.",
        "Non. Uruhushya Academy dispense la formation obligatoire et un certificat "
        "vérifiable délivré par notre auto-école partenaire agréée ANPAER. L'examen "
        "officiel reste organisé par la Police Nationale du Rwanda (RNP).",
    ),
    (
        2,
        "Which languages are available?",
        "Ni izihe ndimi ziboneka?",
        "Quelles langues sont disponibles ?",
        "All lessons, quizzes and interface labels are available in Kinyarwanda, English and French.",
        "Ibyigisho byose, ibibazo n’amagambo yo ku rubuga biraboneka mu Kinyarwanda, Icyongereza n’Igifaransa.",
        "Toutes les leçons, les quiz et l'interface sont disponibles en kinyarwanda, anglais et français.",
    ),
    (
        3,
        "How is my certificate verified?",
        "Myitangizwa ute kugira ngo icyemezo cyanjye cyemewe?",
        "Comment vérifier mon certificat ?",
        "Every certificate carries a unique serial number and a QR code linking to the public verification page. Anyone can check it without seeing private phone or identity details.",
        "Buri cyemezo gifite nimero yihariye na QR code ijya ku rupapuro rw’ubugenzuzi rusange. Umuntu wese ashobora kugenzura icyemezo atabonye amakuru yihariye.",
        "Chaque certificat comporte un numéro de série unique et un code QR vers la page de vérification publique, sans exposer les données privées.",
    ),
    (
        4,
        "What is the course fee?",
        "Icyigisho kigura angahe?",
        "Quel est le tarif du cours ?",
        "The one-time course fee is displayed on the payment page and is set by the partner school in the database.",
        "Igiciro cy’icyigisho cyo kwishyura rimwe kigaragara ku rupapuro rw’ubwishyu kandi gishyirwa mu bubiko n’ishuri ryacu.",
        "Les frais uniques du cours sont affichés sur la page de paiement et définis par l'auto-école partenaire.",
    ),
]

PARTNERS = [
    (
        1,
        "ANPAER",
        "National association licensing and supervising driving schools in Rwanda.",
        0,
    ),
    (
        2,
        "Rwanda National Police (RNP)",
        "Conducts the official theory and practical driving examinations.",
        1,
    ),
    (
        3,
        "Irembo",
        "Official e-government channel for driving licence applications and payments.",
        2,
    ),
]


def seed(apps, schema_editor):
    SchoolInfo = apps.get_model("core", "SchoolInfo")
    FAQ = apps.get_model("core", "FAQ")
    Partner = apps.get_model("core", "Partner")

    school = SchoolInfo.objects.first()
    if school is None:
        SchoolInfo.objects.create(**SCHOOL)
    else:
        for field, value in SCHOOL.items():
            if not getattr(school, field):
                setattr(school, field, value)
        school.save()

    for order, en, rw, fr, a_en, a_rw, a_fr in FAQS:
        FAQ.objects.get_or_create(
            order=order,
            defaults={
                "question": en,
                "question_rw": rw,
                "question_fr": fr,
                "answer": a_en,
                "answer_rw": a_rw,
                "answer_fr": a_fr,
            },
        )

    # Replace accidental placeholder/test partner rows with real institutions.
    known = {name for _, name, _, _ in PARTNERS}
    Partner.objects.exclude(name__in=known).delete()
    for _, name, description, order in PARTNERS:
        Partner.objects.get_or_create(
            name=name,
            defaults={"description": description, "order": order, "is_published": True},
        )


def unseed(apps, schema_editor):
    pass


class Migration(migrations.Migration):
    dependencies = [
        ("core", "0002_alter_faq_options_alter_schoolinfo_options_and_more"),
    ]

    operations = [
        migrations.RunPython(seed, unseed),
    ]
