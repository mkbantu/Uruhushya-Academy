from django import template

register = template.Library()


@register.simple_tag
def t(obj, field, lang):
    """Return the translation of `field` on `obj`, falling back to English."""
    if obj is None:
        return ""
    if lang and lang != "en":
        translated = getattr(obj, f"{field}_{lang}", None)
        if translated:
            return translated
    return getattr(obj, field, "") or ""
