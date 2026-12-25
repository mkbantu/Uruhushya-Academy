import math

from django.db.models import Prefetch
from django.shortcuts import render

from assessment.models import QuizQuestion
from core.content_selection import selected_content

from .models import (
    LANGUAGES,
    AcademicContent,
    CheckpointOption,
    ContentSection,
    LessonStep,
)


GAZETTE_KINDS = {"order", "toc", "preamble", "article", "closing", "annex"}
VIEW_MODES = {"article", "roadmap", "gazette", "checkpoint"}


def gazette_groups(sections):
    """Group imported gazette blocks by order number for the reading panel."""
    groups = {}
    for section in sections:
        if section.kind not in GAZETTE_KINDS:
            continue
        ref = (section.order_ref or "other").split()[0]
        group = groups.setdefault(ref, {"ref": ref, "heading": None, "sections": []})
        if section.kind == "order" and group["heading"] is None:
            group["heading"] = section
        group["sections"].append(section)
    return list(groups.values())


def published_contents():
    return AcademicContent.objects.filter(is_published=True).order_by(
        "position", "id"
    ).prefetch_related(
        Prefetch(
            "sections", queryset=ContentSection.objects.filter(is_published=True)
        ),
        Prefetch("steps", queryset=LessonStep.objects.filter(is_published=True)),
        Prefetch(
            "checkpoint_options",
            queryset=CheckpointOption.objects.filter(is_published=True),
        ),
    )


def active_content(request):
    """Return the learner-selected published content with prefetched relations."""
    contents = list(published_contents())
    if not contents:
        request.session.pop("active_content_id", None)
        return None

    requested = request.GET.get("content")
    if requested:
        match = next(
            (
                item
                for item in contents
                if item.slug == requested or str(item.pk) == str(requested)
            ),
            None,
        )
        if match:
            request.session["active_content_id"] = match.pk
            return match

    active_id = request.session.get("active_content_id")
    for item in contents:
        if item.pk == active_id:
            return item

    return contents[0]


def dashboard(request):
    """Render the learner workspace using only published DB content and session progress."""
    account = None
    learner_name = ""
    if request.user.is_authenticated:
        account = getattr(request.user, "account", None)
        learner_name = request.user.get_full_name().strip() or request.user.get_username()
    contents = list(published_contents())
    content = active_content(request)
    progress = [
        step
        for item in contents
        for step in item.steps.all()
        if step.group == "progression"
    ]
    progress_done = sum(1 for step in progress if step.is_complete)
    progress_total = len(progress)

    available_langs = {code for code, _ in LANGUAGES}
    lang = request.GET.get("lang")
    if lang not in available_langs:
        lang = request.session.get("content_lang", "en")
    if lang not in available_langs:
        lang = "en"
    translated_title = ""
    if content:
        translated_title = (
            (getattr(content, f"title_{lang}", "") or content.title)
            if lang != "en"
            else content.title
        )
    lesson_short_title = translated_title.split(" - ")[0].strip()

    visited = set()
    for value in request.session.get("read_articles", []):
        try:
            visited.add(int(value))
        except (TypeError, ValueError):
            continue

    articles = []
    orders = []
    if content:
        all_sections = list(content.sections.all())
        articles = [s for s in all_sections if s.kind == "article"]
        orders = [s for s in all_sections if s.kind == "order"]
    article_total = len(articles)
    read_count = sum(1 for article in articles if article.id in visited)

    # Each Presidential Order in the Gazette is one syllabus module.
    syllabus = []
    for order in orders:
        ref = (order.order_ref or "").split()[0]
        group = [a for a in articles if (a.order_ref or "").split()[0] == ref]
        group_read = sum(1 for a in group if a.id in visited)
        syllabus.append(
            {
                "order": order,
                "read": group_read,
                "total": len(group),
                "percent": round(group_read * 100 / len(group)) if group else 0,
            }
        )

    return render(
        request,
        "lessons/dashboard.html",
        {
            "account": account,
            "learner_name": learner_name,
            "lesson_short_title": lesson_short_title,
            "contents": contents,
            "content": content,
            "progress_done": progress_done,
            "progress_total": progress_total,
            "progress_percent": (
                round(progress_done * 100 / progress_total) if progress_total else 0
            ),
            "section_count": sum(len(c.sections.all()) for c in contents),
            "question_count": QuizQuestion.objects.filter(
                content__in=contents, is_published=True
            ).count(),
            "article_total": article_total,
            "read_count": read_count,
            "syllabus": syllabus,
            "achievements": [step for step in progress if step.is_complete],
        },
    )


def lesson(request, mode="article", article_id=None):
    """Render one view of the single published AcademicContent.

    mode="article" shows exactly one legal Gazette article (one ContentSection)
    with Previous/Next/article-picker navigation driven by the database.
    The other modes expose the Roadmap, the full Official Gazette and the
    Knowledge checkpoint through the same Figma page navigation.
    """
    mode = mode if mode in VIEW_MODES else "article"
    content = active_content(request)
    sections = {}
    steps = list(content.steps.all()) if content else []
    progress_steps = [step for step in steps if step.group == "progression"]
    requirements = [step for step in steps if step.group == "requirement"]
    articles = []
    all_sections = []

    if content:
        all_sections = list(content.sections.all())
        for section in all_sections:
            sections.setdefault(section.kind, []).append(section)
        articles = [
            section
            for section in all_sections
            if section.kind == "article"
        ]

    current_article = None
    article_index = 0
    prev_article = None
    next_article = None
    article_order = None

    if articles:
        article_index = next(
            (
                index
                for index, section in enumerate(articles)
                if section.id == article_id
            ),
            0,
        )
        current_article = articles[article_index]
        prev_article = articles[article_index - 1] if article_index > 0 else None
        next_article = (
            articles[article_index + 1]
            if article_index + 1 < len(articles)
            else None
        )
        ref = (current_article.order_ref or "other").split()[0]
        article_order = next(
            (
                section
                for section in all_sections
                if section.kind == "order"
                and (section.order_ref or "").split()[0] == ref
            ),
            None,
        )

    # Remember which legal articles the learner has opened, per browser session.
    visited = set()
    for value in request.session.get("read_articles", []):
        try:
            visited.add(int(value))
        except (TypeError, ValueError):
            continue
    if mode == "article" and current_article and current_article.id not in visited:
        visited.add(current_article.id)
        recent = [item for item in request.session.get("read_articles", []) if item]
        request.session["read_articles"] = (recent + [current_article.id])[-200:]

    article_total = len(articles)
    read_count = sum(1 for article in articles if article.id in visited)
    segment_total = 5
    segments_filled = (
        math.ceil(read_count * segment_total / article_total)
        if article_total
        else 0
    )
    progress_segments = [index < segments_filled for index in range(segment_total)]

    roadmap_items = []
    current_group_ref = None
    for index, article in enumerate(articles, start=1):
        ref = (article.order_ref or "other").split()[0]
        heading = None
        if ref != current_group_ref:
            current_group_ref = ref
            heading = next(
                (
                    section
                    for section in all_sections
                    if section.kind == "order"
                    and (section.order_ref or "").split()[0] == ref
                ),
                None,
            )
        roadmap_items.append(
            {
                "section": article,
                "number": index,
                "heading": heading,
                "is_read": article.id in visited,
                "is_current": article.id == (current_article.id if current_article else None),
            }
        )

    return render(
        request,
        "lessons/lesson.html",
        {
            "contents": list(published_contents()),
            "content": content,
            "sections": sections,
            "view_mode": mode,
            "progress_steps": progress_steps,
            "requirements": requirements,
            "checkpoint_options": (
                list(content.checkpoint_options.all()) if content else []
            ),
            "progress_total": len(progress_steps),
            "progress_done": sum(1 for step in progress_steps if step.is_complete),
            "articles": articles,
            "article_total": article_total,
            "article_number": article_index + 1 if current_article else 0,
            "current_article": current_article,
            "article_order": article_order,
            "prev_article": prev_article,
            "next_article": next_article,
            "read_count": read_count,
            "progress_segments": progress_segments,
            "roadmap_items": roadmap_items,
            "gazette_groups": gazette_groups(all_sections),
        },
    )


def review(request):
    contents = list(published_contents())
    content = active_content(request)
    questions = []
    if content:
        questions = list(
            QuizQuestion.objects.filter(content=content, is_published=True)
            .prefetch_related("options")
        )
    return render(
        request,
        "lessons/review.html",
        {"contents": contents, "content": content, "questions": questions},
    )
