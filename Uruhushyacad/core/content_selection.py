"""Selection of the published lesson content shown to learners.

The teacher app may publish more than one AcademicContent record. Learners
normally see the first published record (the Official Gazette), and can switch
to another published lesson with ?content=<slug> or ?content=<id>. The choice is
kept in the session while they move between pages.
"""

from lessons.models import AcademicContent


def published_contents():
    return AcademicContent.objects.filter(is_published=True).order_by("position", "id")


def selected_content(request):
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
