"""Import the trilingual Official Gazette into the single AcademicContent.

The source PDF has three parallel columns (Kinyarwanda, English, French). The
text of each column was extracted with pdftotext using the measured column
coordinates and is kept in docs/gazette/extracted/gazette-{rw,en,fr}.txt.

Each block is anchored to a heading in the English column; the same page/line
window is then used for the other two languages, adjusted to their own heading
line where present. This keeps the three language versions aligned.
"""

import re
from pathlib import Path

from django.conf import settings

from .translations_seed import apply_ui_translations

ORDER_START_PAGES = [3, 14, 18, 61, 97, 101, 105]
ORDER_NUMBERS = ["25/01", "26/01", "28/03", "29/03", "30/03", "31/03", "32/03"]
ANNEX_START_PAGES = [28, 31, 56, 69, 72, 94]
ANNEX_ORDER_REFS = [
    "28/03 A-I",
    "28/03 A-II",
    "28/03 A-III",
    "29/03 A-I",
    "29/03 A-II",
    "29/03 A-III",
]

ORDER_LABELS = {
    "25/01": {
        "en": "Presidential Order n° 25/01 of 25/02/2015",
        "rw": "Iteka rya Perezida n° 25/01 ryo ku wa 25/02/2015",
        "fr": "Arrêté Présidentiel n° 25/01 du 25/02/2015",
    },
    "26/01": {
        "en": "Presidential Order n° 26/01 of 25/02/2015",
        "rw": "Iteka rya Perezida n° 26/01 ryo ku wa 25/02/2015",
        "fr": "Arrêté Présidentiel n° 26/01 du 25/02/2015",
    },
    "28/03": {
        "en": "Prime Minister's Order n° 28/03 of 24/02/2015",
        "rw": "Iteka rya Minisitiri w’Intebe n° 28/03 ryo ku wa 24/02/2015",
        "fr": "Arrêté du Premier Ministre n° 28/03 du 24/02/2015",
    },
    "29/03": {
        "en": "Prime Minister's Order n° 29/03 of 24/02/2015",
        "rw": "Iteka rya Minisitiri w’Intebe n° 29/03 ryo ku wa 24/02/2015",
        "fr": "Arrêté du Premier Ministre n° 29/03 du 24/02/2015",
    },
    "30/03": {
        "en": "Prime Minister's Order n° 30/03 of 24/02/2015",
        "rw": "Iteka rya Minisitiri w’Intebe n° 30/03 ryo ku wa 24/02/2015",
        "fr": "Arrêté du Premier Ministre n° 30/03 du 24/02/2015",
    },
    "31/03": {
        "en": "Prime Minister's Order n° 31/03 of 24/02/2015",
        "rw": "Iteka rya Minisitiri w’Intebe n° 31/03 ryo ku wa 24/02/2015",
        "fr": "Arrêté du Premier Ministre n° 31/03 du 24/02/2015",
    },
    "32/03": {
        "en": "Prime Minister's Order n° 32/03 of 25/02/2015",
        "rw": "Iteka rya Minisitiri w’Intebe n° 32/03 ryo ku wa 25/02/2015",
        "fr": "Arrêté du Premier Ministre n° 32/03 du 25/02/2015",
    },
}

ANNEX_LABELS_TR = {
    "28/03 A-I": {
        "en": "Annex I to Prime Minister's Order n° 28/03",
        "rw": "Umugereka wa I w’Iteka rya Minisitiri w’Intebe n° 28/03",
        "fr": "Annexe I de l’Arrêté du Premier Ministre n° 28/03",
    },
    "28/03 A-II": {
        "en": "Annex II to Prime Minister's Order n° 28/03",
        "rw": "Umugereka wa II w’Iteka rya Minisitiri w’Intebe n° 28/03",
        "fr": "Annexe II de l’Arrêté du Premier Ministre n° 28/03",
    },
    "28/03 A-III": {
        "en": "Annex III to Prime Minister's Order n° 28/03",
        "rw": "Umugereka wa III w’Iteka rya Minisitiri w’Intebe n° 28/03",
        "fr": "Annexe III de l’Arrêté du Premier Ministre n° 28/03",
    },
    "29/03 A-I": {
        "en": "Annex I to Prime Minister's Order n° 29/03",
        "rw": "Umugereka wa I w’Iteka rya Minisitiri w’Intebe n° 29/03",
        "fr": "Annexe I de l’Arrêté du Premier Ministre n° 29/03",
    },
    "29/03 A-II": {
        "en": "Annex II to Prime Minister's Order n° 29/03",
        "rw": "Umugereka wa II w’Iteka rya Minisitiri w’Intebe n° 29/03",
        "fr": "Annexe II de l’Arrêté du Premier Ministre n° 29/03",
    },
    "29/03 A-III": {
        "en": "Annex III to Prime Minister's Order n° 29/03",
        "rw": "Umugereka wa III w’Iteka rya Minisitiri w’Intebe n° 29/03",
        "fr": "Annexe III de l’Arrêté du Premier Ministre n° 29/03",
    },
}

CLOSING_LABELS = {
    "en": "Kigali, on 24/02/2015",
    "rw": "Kigali, ku wa 24/02/2015",
    "fr": "Kigali, le 24/02/2015",
}

HEADING_PATTERNS = {
    "en": {
        "article": r"^\s*.{0,8}\bArticle\s+(?:One|[Oo]ne|[0-9]+)\s*:",
        "order": r"\b(?:PRESIDENTIAL ORDER N°|PRIME MINISTER[’\']S ORDER N[°o])",
        "toc": r"TABLE OF CONTENTS",
        "preamble": r"^\s*(?:We, KAGAME Paul|The Prime Minister|The Prime Minister;)",
        "enact": r"HAVE ORDERED AND HEREBY ORDER|HEREBY ORDERS",
        "closing": r"Kigali, on",
        "annex": r"\bANNEX\s+(?:I|II|III)\s+(?:TO|A)",
    },
    "rw": {
        "article": r"^\s*.{0,8}\bIngingo ya?\s*(?:mbere|[0-9]+)\s*:",
        "order": r"ITEKA RYA (?:PEREZIDA|MINISITIRI W’INTEBE)",
        "toc": r"IMBONERAHAMWE",
        "preamble": r"^\s*(?:Twebwe, KAGAME Paul|Minisitiri w’Intebe)",
        "enact": r"TWEBWE|ARAKO|KAGOMEJE|ITEKA|YAHISHE",
        "closing": r"Kigali, ku ?wa",
        "annex": r"UMUGEREKA WA (?:I|II|III)",
    },
    "fr": {
        "article": r"^\s*.{0,8}\bArticle\s+(?:premier|[0-9]+)\s*:",
        "order": r"ARRETE (?:PRESIDENTIEL|DU PREMIER MINISTRE)",
        "toc": r"TABLE(?:S)? DES MATI[EÈ]RES",
        "preamble": r"^\s*(?:Nous, KAGAME Paul|Le Premier Ministre)",
        "enact": r"AVONS ARRETE|ARRETE\s*:",
        "closing": r"Kigali, le",
        "annex": r"ANNEXE\s+(?:I|II|III)\s+(?:DE|A)",
    },
}

CLEAN_PATTERNS = [
    re.compile(r"^\s*Official Gazette nᵒ Special of 26/02/2015\s*$", re.I),
    re.compile(r"^\s*26/02/2015\s*$"),
    re.compile(r"^\s*\d{1,3}\s*$"),
]


def extract_source_dir():
    return Path(settings.BASE_DIR).parent / "docs" / "gazette" / "extracted"


def load_pages(lang, source_dir=None):
    path = Path(source_dir or extract_source_dir()) / f"gazette-{lang}.txt"
    return path.read_text(encoding="utf-8").split("\f")[:108]


def order_for_page(page_no):
    """Return the order number in force on a given gazette page."""
    current = ORDER_NUMBERS[0]
    for ref, start in zip(ORDER_NUMBERS, ORDER_START_PAGES):
        if page_no >= start:
            current = ref
        else:
            break
    return current


def clean_lines(lines):
    cleaned = []
    for line in lines:
        if any(pattern.match(line) for pattern in CLEAN_PATTERNS):
            continue
        # Clipped letters from the neighbouring language column appear after a
        # wide gap at the right edge of a line.
        line = re.sub(r"\s{2,}[A-Za-z]$", "", line)
        text = re.sub(r"\s+", " ", line).strip()
        if text:
            cleaned.append(text)
    return cleaned


def first_match(pattern, lines, start=0, limit=12):
    regex = re.compile(pattern, re.I)
    for idx in range(start, min(len(lines), start + limit)):
        if regex.search(lines[idx]):
            return idx
    return None


def build_anchors(en_pages):
    """Anchor every block to an English heading line (page, line)."""
    patterns = HEADING_PATTERNS["en"]
    anchors = []

    for order_ref, start_page in zip(ORDER_NUMBERS, ORDER_START_PAGES):
        lines = en_pages[start_page - 1].splitlines()
        order_idx = first_match(patterns["order"], lines, limit=5) or 0
        anchors.append({
            "kind": "order", "order_ref": order_ref, "page": start_page,
            "line": order_idx, "label_en": "",
        })
        toc_idx = first_match(patterns["toc"], lines, limit=30)
        if toc_idx is not None:
            anchors.append({
                "kind": "toc", "order_ref": order_ref, "page": start_page,
                "line": toc_idx, "label_en": "Table of contents",
            })

        # Preamble begins on the page after the order/TOC and ends at the enacting clause.
        preamble_page = start_page + 1
        while preamble_page <= 108:
            p_lines = en_pages[preamble_page - 1].splitlines()
            p_idx = first_match(patterns["preamble"], p_lines, limit=8)
            if p_idx is not None:
                anchors.append({
                    "kind": "preamble", "order_ref": order_ref,
                    "page": preamble_page, "line": p_idx,
                    "label_en": "Legal basis and preamble",
                })
                break
            preamble_page += 1

    # Article headings in the body (skip TOC pages).
    toc_pages = {1, 2, 3, 14, 18, 19, 61, 97, 101, 105}
    article_re = re.compile(patterns["article"], re.I)
    for page_no, page in enumerate(en_pages, start=1):
        if page_no in toc_pages:
            continue
        for line_idx, line in enumerate(page.splitlines()):
            if article_re.search(line):
                anchors.append({
                    "kind": "article", "order_ref": order_for_page(page_no),
                    "page": page_no, "line": line_idx, "label_en": "",
                })

    # Annex cover pages start at known pages; the PDF text layer clips the
    # first letters of headings on pp. 28, 31 and 56, so anchor by page.
    for idx, page_no in enumerate(ANNEX_START_PAGES):
        anchors.append({
            "kind": "annex", "order_ref": ANNEX_ORDER_REFS[idx],
            "page": page_no, "line": 0,
            "label_en": ANNEX_LABELS_TR[ANNEX_ORDER_REFS[idx]]["en"],
        })

    # Closing / "seen to be annexed" signature blocks.
    closing_re = re.compile(patterns["closing"], re.I)
    for page_no, page in enumerate(en_pages, start=1):
        for line_idx, line in enumerate(page.splitlines()):
            if closing_re.search(line):
                anchors.append({
                    "kind": "closing", "order_ref": order_for_page(page_no),
                    "page": page_no, "line": line_idx,
                    "label_en": CLOSING_LABELS["en"]
                    if "24/02" in line else "Kigali, on 25/02/2015",
                })

    anchors.sort(key=lambda a: (a["page"], a["line"]))
    return anchors


def window_lines(pages, start_page, start_line, end_page, end_line):
    """Collect lines from [start_page:start_line] up to [end_page:end_line]."""
    result = []
    for page_no in range(start_page, end_page + 1):
        lines = pages[page_no - 1].splitlines()
        lo = start_line if page_no == start_page else 0
        hi = end_line if page_no == end_page else len(lines)
        result.extend(lines[lo:hi])
    return result


def adjust_line(lang, anchor, pages):
    """Find the same heading in another language near the English line."""
    if anchor["kind"] == "annex":
        return 0
    pattern = HEADING_PATTERNS[lang].get(anchor["kind"])
    if not pattern:
        return anchor["line"]
    lines = pages[anchor["page"] - 1].splitlines()
    match = first_match(pattern, lines, start=max(0, anchor["line"] - 4), limit=14)
    if match is None:
        match = first_match(pattern, lines, limit=len(lines))
    return match if match is not None else anchor["line"]


def build_rows(source_dir=None):
    source_dir = Path(source_dir or extract_source_dir())
    pages_by_lang = {lang: load_pages(lang, source_dir) for lang in ("en", "rw", "fr")}
    anchors = build_anchors(pages_by_lang["en"])
    rows = []

    for idx, anchor in enumerate(anchors):
        nxt = anchors[idx + 1] if idx + 1 < len(anchors) else None
        # A signature block belongs to its own page, not to the annexes that follow.
        if anchor["kind"] == "closing":
            stop = {"page": anchor["page"], "line": None}
        elif nxt is not None:
            stop = {"page": nxt["page"], "line": nxt["line"]}
        else:
            stop = {"page": 108, "line": None}

        row = {
            "kind": anchor["kind"],
            "order_ref": anchor["order_ref"],
            "page_number": anchor["page"],
        }
        for lang in ("en", "rw", "fr"):
            pages = pages_by_lang[lang]
            start_line = adjust_line(lang, anchor, pages) if lang != "en" else anchor["line"]
            if stop["line"] is None:
                stop_page = stop["page"]
                stop_line = len(pages[stop_page - 1].splitlines())
            else:
                stop_page = stop["page"]
                stop_line = (
                    adjust_line(lang, nxt, pages)
                    if (nxt and lang != "en")
                    else stop["line"]
                )
            if stop_page < anchor["page"] or (
                stop_page == anchor["page"] and stop_line <= start_line
            ):
                stop_page = anchor["page"]
                stop_line = len(pages[anchor["page"] - 1].splitlines())
            text_lines = window_lines(
                pages, anchor["page"], start_line, stop_page, stop_line
            )
            cleaned = clean_lines(text_lines)
            body = "\n".join(cleaned)
            first = cleaned[0] if cleaned else ""
            canonical = {
                "order": ORDER_LABELS,
                "annex": ANNEX_LABELS_TR,
            }.get(anchor["kind"])
            if canonical and anchor["order_ref"] in canonical:
                label = canonical[anchor["order_ref"]][lang]
            elif anchor["kind"] == "closing":
                label = (
                    CLOSING_LABELS[lang]
                    if "24/02" in (anchor["label_en"] or "")
                    else {
                        "en": "Kigali, on 25/02/2015",
                        "rw": "Kigali, ku wa 25/02/2015",
                        "fr": "Kigali, le 25/02/2015",
                    }[lang]
                )
            elif anchor["kind"] in ("toc", "preamble") and lang == "en":
                label = anchor["label_en"]
            else:
                label = first
            row[f"label_{lang}"] = label[:255]
            row[f"body_{lang}"] = body

        # English label/body are the canonical fields for the admin and fallback.
        row["label"] = row.pop("label_en")
        row["body"] = row.pop("body_en")
        rows.append(row)

    return rows


def import_gazette(apps=None, source_dir=None):
    """Populate the single AcademicContent with all trilingual gazette blocks.

    Idempotent: replaces previously imported gazette blocks (those with an
    order_ref) and fills in missing translations on the existing Figma lesson
    rows without overwriting manually edited translations.
    """
    if apps is not None:
        AcademicContent = apps.get_model("lessons", "AcademicContent")
        ContentSection = apps.get_model("lessons", "ContentSection")
        LessonStep = apps.get_model("lessons", "LessonStep")
        CheckpointOption = apps.get_model("lessons", "CheckpointOption")
        QuizQuestion = apps.get_model("assessment", "QuizQuestion")
        QuizOption = apps.get_model("assessment", "QuizOption")
    else:
        from assessment.models import QuizOption, QuizQuestion
        from lessons.models import AcademicContent, CheckpointOption, ContentSection, LessonStep

    content = AcademicContent.objects.filter(slug="traffic-signs").first()
    if content is None:
        return 0

    apply_ui_translations(
        content, ContentSection, LessonStep, CheckpointOption,
        QuizQuestion, QuizOption,
    )

    rows = build_rows(source_dir)
    ContentSection.objects.filter(content=content, order_ref__gt="").delete()
    base_order = (
        ContentSection.objects.filter(content=content).count() or 14
    )
    for offset, row in enumerate(rows, start=1):
        ContentSection.objects.create(content=content, order=base_order + offset, **row)

    return len(rows)
