"""Kinyarwanda and French copy for the existing Figma-derived lesson rows.

These translations are filled into the _rw / _fr columns of the single
AcademicContent and its related rows. Existing translations are never
overwritten, so edits made in Django Admin are preserved.
"""

CONTENT_ENGLISH = {
    "title": "Lesson 9 - Traffic signs",
    "summary": (
        "Road traffic rules from the Official Gazette of 26/02/2015 "
        "(Presidential Order 25/01): driving licence, speed limits, vehicle "
        "equipment and the National Road Safety Committee."
    ),
    "checkpoint_hint": (
        "Choose the sign family that tells you what to do instead of "
        "warning you about a hazard."
    ),
    "checkpoint_success_note": "Correct - regulatory signs give an order you must obey.",
    "checkpoint_error_note": "Not quite. Hint: red signs give orders you must obey.",
    "progress_count_of": "of",
    "progress_count_complete": "complete",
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

CONTENT_COPY = {
    "title": {
        "rw": "Icyigisho cya 9 - Ibyapa by’umuhanda",
        "fr": "Leçon 9 - La signalisation routière",
    },
    "summary": {
        "rw": (
            "Amategeko agenga imikorere y’umuhanda akuwe muri Gazeta Yemewe "
            "yo ku wa 26/02/2015 (Iteka rya Perezida n° 25/01): uruhushya rwo "
            "gutwara, imipaka y’umuvuduko, ibikoresho by’imodoka n’Inama "
            "y’Igihugu y’Umutekano wo mu Muhanda."
        ),
        "fr": (
            "Règles de circulation du Journal Officiel du 26/02/2015 "
            "(Arrêté Présidentiel n° 25/01) : permis de conduire, limitations "
            "de vitesse, équipement des véhicules et Comité national "
            "consultatif de la sécurité routière."
        ),
    },
    "checkpoint_hint": {
        "rw": (
            "Hitamo ubwoko bw’ikyapa buguha itegeko ryo gukora ikintu, "
            "aho kukumenyesha ingozi iri imbere."
        ),
        "fr": (
            "Choisissez la catégorie de panneau qui vous donne une obligation "
            "plutôt que celle qui vous avertit d’un danger."
        ),
    },
    "checkpoint_success_note": {
        "rw": "Nibyo - ibyapa by’Itegeko bitanga itegeko ugomba kubahiriza.",
        "fr": "Correct – les panneaux réglementaires donnent une obligation à respecter.",
    },
    "checkpoint_error_note": {
        "rw": "Ntabwo ari byo. Icyerekerezo: ibyapa bitukura bitanga amategeko ugomba kubahiriza.",
        "fr": "Pas tout à fait. Indice : les panneaux rouges donnent des obligations à respecter.",
    },
    "progress_count_of": {"rw": "muri", "fr": "sur"},
    "progress_count_complete": {"rw": "byarangiye", "fr": "terminées"},
    "locked_label": {"rw": "Yifunze", "fr": "Verrouillé"},
    "unlocked_label": {"rw": "Yafunguwe", "fr": "Déverrouillé"},
    "checkpoint_completed_status": {"rw": "Byarangiye", "fr": "Terminé"},
    "next_locked_label": {
        "rw": "Icyigisho gikurikira kiri mu gufunga",
        "fr": "Leçon suivante verrouillée",
    },
    "next_locked_note": {
        "rw": (
            "Soma icyigisho cyose ukanarangiza igerageza ry’ubumenyi kugira "
            "ngo ufungure icyigisho gikurikira."
        ),
        "fr": (
            "Terminez la lecture et le point de connaissance pour "
            "déverrouiller la leçon suivante."
        ),
    },
    "next_unlocked_label": {
        "rw": "Komeza ku igerageza ry’icyigisho",
        "fr": "Continuer vers le quiz de la leçon",
    },
    "next_unlocked_note": {
        "rw": "Igerageza ry’ubumenyi ryarangiye. Komeza ku igerageza ry’icyigisho.",
        "fr": "Point de connaissance terminé. Continuez vers le quiz de la leçon.",
    },
}

SECTION_LABELS = {
    "Stay on track": {"rw": "Komeza mu murongo", "fr": "Restez sur la voie"},
    "Lesson progression": {"rw": "Imigendekere y’icyigisho", "fr": "Progression de la leçon"},
    "Knowledge checkpoint": {"rw": "Igerageza ry’ubumenyi", "fr": "Point de connaissance"},
    "Video: Understanding Mandatory Traffic Signs": {
        "rw": "Videwo: Gusobanukirwa Ibyapa by’Itegeko",
        "fr": "Vidéo : Comprendre les panneaux obligatoires",
    },
    "Three sign families": {"rw": "Ubwoko butatu bw’ibyapa", "fr": "Trois familles de panneaux"},
    "Regulatory": {"rw": "Ibyapa by’Itegeko", "fr": "Panneaux réglementaires"},
    "Warning": {"rw": "Ibyapa by’Iburira", "fr": "Panneaux d’avertissement"},
    "Informative": {"rw": "Ibyapa by’Amakuru", "fr": "Panneaux d’information"},
    "Speed limits": {"rw": "Imipaka y’umuvuduko", "fr": "Limitations de vitesse"},
    "Memory tip": {"rw": "Icyerekerezo cyo kwibuka", "fr": "Astuce mémoire"},
    "Completion requirements": {
        "rw": "Ibisabwa kugira ngo urangize",
        "fr": "Conditions de validation",
    },
}

SECTION_BODIES = {
    "Traffic signs in Rwanda follow the Geneva Convention: shapes and colours tell you the rule before you read the text.": {
        "rw": (
            "Ibyapa by’umuhanda mu Rwanda bikurikira Amasezerano ya Geneva: "
            "imiterere n’amabara biguha igitegeko mbere y’uko usoma inyandiko."
        ),
        "fr": (
            "La signalisation routière au Rwanda suit la Convention de Genève : "
            "la forme et la couleur indiquent la règle avant même la lecture du texte."
        ),
    },
    "Finish the reading, complete the checkpoint, and keep your study session active to unlock the next lesson.": {
        "rw": (
            "Rangiza gusoma, ukanarangiza igerageza ry’ubumenyi, kandi ukomeze "
            "igihe cyawe cyo kwiga kugira ngo ufungure icyigisho gikurikira."
        ),
        "fr": (
            "Terminez la lecture, complétez le point de connaissance et gardez "
            "votre session d’étude active pour déverrouiller la leçon suivante."
        ),
    },
    "Choose the sign family that tells you what to do instead of warning you about a hazard.": CONTENT_COPY[
        "checkpoint_hint"
    ],
    "Watch this explainer video to reinforce your understanding of mandatory sign recognition.": {
        "rw": (
            "Ogereza iyi videwo kugira ngo wongere usobanukirwe no kumenya "
            "ibyapa by’Itegeko."
        ),
        "fr": (
            "Regardez cette vidéo explicative pour renforcer votre "
            "reconnaissance des panneaux obligatoires."
        ),
    },
    "Red circle - order. e.g. Stop, no entry.": {
        "rw": "Uruziga rutukura – itegeko. Urugero: STOP, kwinjira birabujijwe.",
        "fr": "Cercle rouge – obligation. Ex. : Stop, sens interdit.",
    },
    "Triangle - hazard ahead.": {
        "rw": "Impande eshatu – ingozi iri imbere.",
        "fr": "Triangle – danger à venir.",
    },
    "Blue - direction, parking, service.": {
        "rw": "Ubururu – icyerekezo, guparika, serivisi.",
        "fr": "Bleu – direction, stationnement, service.",
    },
    "Inside built-up areas: 40-60 km/h. Outside: up to 100 km/h on selected highways.": {
        "rw": "Mu midugudu n’imijyi: 40–60 km/h. Hanze: kugeza kuri 100 km/h ku mihanda yihariye.",
        "fr": "En agglomération : 40–60 km/h. Hors agglomération : jusqu’à 100 km/h sur certains axes.",
    },
    "RED = obey. YELLOW = warn. BLUE = inform (legally advise).": {
        "rw": "UMUTUKURA = kubahiriza. UMUHONDO = kuburira. UBURURU = kumenyesha (kugira inama).",
        "fr": "ROUGE = obéir. JAUNE = avertir. BLEU = informer (conseiller).",
    },
}

STEP_LABELS = {
    "Read the introduction": {"rw": "Soma intangiriro", "fr": "Lire l’introduction"},
    "Review the three sign families": {
        "rw": "Subiramo ubwoko butatu bw’ibyapa",
        "fr": "Revoir les trois familles de panneaux",
    },
    "Complete the knowledge checkpoint": {
        "rw": "Rangiza igerageza ry’ubumenyi",
        "fr": "Compléter le point de connaissance",
    },
    "Unlock Next lesson": {
        "rw": "Fungura icyigisho gikurikira",
        "fr": "Déverrouiller la leçon suivante",
    },
    "Read the introduction and sign families": {
        "rw": "Soma intangiriro n’ubwoko bw’ibyapa",
        "fr": "Lire l’introduction et les familles de panneaux",
    },
    "Keep your study timer active": {
        "rw": "Komeza igihe cyawe cyo kwiga kiriho",
        "fr": "Garder votre minuteur d’étude actif",
    },
}

STEP_STATUSES = {
    "Completed": {"rw": "Byarangiye", "fr": "Terminé"},
    "Required before Next": {
        "rw": "Bisabwa mbere yo gukomeza",
        "fr": "Requis avant de continuer",
    },
    "Locked until checkpoint is complete": {
        "rw": "Yifunze kugeza igerageza ry’ubumenyi rirangiye",
        "fr": "Verrouillé jusqu’à la fin du point de connaissance",
    },
}

CHECKPOINT_LABELS = {
    "Regulatory": SECTION_LABELS["Regulatory"],
    "Warning": SECTION_LABELS["Warning"],
    "Informative": SECTION_LABELS["Informative"],
}

CHECKPOINT_DESCRIPTIONS = {
    "Red circle with an order or rule.": {
        "rw": "Uruziga rutukura rutanga itegeko cyangwa ikitegeko.",
        "fr": "Cercle rouge comportant un ordre ou une règle.",
    },
    "Triangle that warns you about a hazard ahead.": {
        "rw": "Impande eshatu zikuburira ingozi iri imbere.",
        "fr": "Triangle vous avertissant d’un danger à venir.",
    },
    "Blue sign that gives directions, parking, or service information.": {
        "rw": "Ikyapa cy’ubururu gitanga icyerekezo, amakuru yo guparika cyangwa serivisi.",
        "fr": "Panneau bleu donnant une direction, un stationnement ou un service.",
    },
}

QUIZ_PROMPTS = {
    "What must a driver carry and show when asked by a qualified agent?": {
        "rw": "Ni iki umushoferi agomba kugira no kwerekana igihe umukozi ubifitiye uburenganzira abisabye?",
        "fr": "Que doit porter et présenter un conducteur lorsqu’un agent habilité le demande ?",
    },
    "What is the maximum speed for a public or goods transport vehicle?": {
        "rw": "Ni umuvuduko uwongoka ku modoka itwara abagenzi cyangwa imizigo?",
        "fr": "Quelle est la vitesse maximale d’un véhicule de transport en commun ou de marchandises ?",
    },
    "Which device controls the maximum road speed of public transport vehicles?": {
        "rw": "Ni iki gikoresho kigenzura umuvuduko wongoka w’imodoka zitwara abagenzi?",
        "fr": "Quel dispositif limite la vitesse maximale des véhicules de transport en commun ?",
    },
    "Which sign family tells you what to do rather than warning you about a hazard?": {
        "rw": "Ni ubuhe bwoko bw’ibyapa buguha icyo gukora aho kukuburira ingozi?",
        "fr": "Quelle famille de panneaux indique ce que vous devez faire plutôt que d’avertir d’un danger ?",
    },
}

QUIZ_OPTIONS_BY_PROMPT = {
    "What is the maximum speed for a public or goods transport vehicle?": {
        speed: {"rw": speed, "fr": speed}
        for speed in ("60 km/h", "40 km/h", "80 km/h", "100 km/h")
    },
    "What must a driver carry and show when asked by a qualified agent?": {
        "A driving licence issued by the Rwanda National Police.": {
            "rw": "Uruhushya rwo gutwara rwatanwe na Polisi y’u Rwanda.",
            "fr": "Un permis de conduire délivré par la Police nationale rwandaise.",
        },
        "Only a national identity card.": {
            "rw": "Ikarita y’indangamuntu gusa.",
            "fr": "Uniquement une carte nationale d’identité.",
        },
        "A vehicle registration certificate.": {
            "rw": "Icyemezo cyo kwandikisha imodoka.",
            "fr": "Un certificat d’immatriculation du véhicule.",
        },
        "Nothing; the police check the database.": {
            "rw": "Nta na kimwe; polisi ireba mu bubiko bw’amakuru.",
            "fr": "Rien ; la police consulte la base de données.",
        },
    },
    "Which device controls the maximum road speed of public transport vehicles?": {
        "A speed governor": {
            "rw": "Igikoresho kigenzura umuvuduko (speed governor)",
            "fr": "Un limiteur de vitesse",
        },
        "A rear-view camera": {
            "rw": "Kamera y’inyuma",
            "fr": "Une caméra de recul",
        },
        "Additional mirrors": {
            "rw": "Indorerwamo z’inyongera",
            "fr": "Des rétroviseurs supplémentaires",
        },
        "A dashboard warning light": {
            "rw": "Itara ry’iburira ku kibaho cy’imodoka",
            "fr": "Un voyant d’avertissement au tableau de bord",
        },
    },
    "Which sign family tells you what to do rather than warning you about a hazard?": CHECKPOINT_LABELS,
}


def _apply(obj, field, table):
    """Fill missing _rw/_fr values from a table keyed by the English value."""
    if not hasattr(obj, field):
        return []
    value = getattr(obj, field, "") or ""
    translations = table.get(value)
    if not translations:
        return []
    changed = []
    for lang in ("rw", "fr"):
        target = f"{field}_{lang}"
        if not hasattr(obj, target):
            continue
        translated = translations.get(lang)
        if translated and not getattr(obj, target, ""):
            setattr(obj, target, translated)
            changed.append(target)
    return changed


def apply_ui_translations(
    content, ContentSection, LessonStep, CheckpointOption, QuizQuestion, QuizOption
):
    """Fill Kinyarwanda and French UI copy on the one content record and its rows."""
    if content is None:
        return

    changed = []
    for field, english in CONTENT_ENGLISH.items():
        changed += _apply(content, field, {english: CONTENT_COPY[field]})
    if changed:
        content.save(update_fields=list(dict.fromkeys(changed)))

    for section in ContentSection.objects.filter(content=content):
        changes = _apply(section, "label", SECTION_LABELS)
        changes += _apply(section, "body", SECTION_BODIES)
        if changes:
            section.save(update_fields=list(dict.fromkeys(changes)))

    for step in LessonStep.objects.filter(content=content):
        changes = _apply(step, "label", STEP_LABELS)
        changes += _apply(step, "status", STEP_STATUSES)
        if changes:
            step.save(update_fields=list(dict.fromkeys(changes)))

    for option in CheckpointOption.objects.filter(content=content):
        changes = _apply(option, "label", CHECKPOINT_LABELS)
        changes += _apply(option, "description", CHECKPOINT_DESCRIPTIONS)
        if changes:
            option.save(update_fields=list(dict.fromkeys(changes)))

    for question in QuizQuestion.objects.filter(content=content):
        changes = _apply(question, "prompt", QUIZ_PROMPTS)
        if changes:
            question.save(update_fields=list(dict.fromkeys(changes)))
        option_table = QUIZ_OPTIONS_BY_PROMPT.get(question.prompt, {})
        if not option_table:
            continue
        for option in question.options.all():
            option_changes = _apply(option, "label", option_table)
            if option_changes:
                option.save(update_fields=list(dict.fromkeys(option_changes)))
