# Gazette extraction and import tools

## Source documents — `docs/gazette/`

- `official-gazette-road-traffic-law-2015.pdf` — trilingual Official Gazette used to extract the lesson content.
- `official-gazette-road-traffic-law-2015-KINYARWANDA.pdf` — Kinyarwanda source document.
- `extracted/gazette-{rw,en,fr}.txt` — text extracted from the three columns of the trilingual PDF (108 pages each). These files are committed so the Django import works on Windows without `pdftotext`.

## Tools — `tools/`

- `extract_gazette.sh` — extracts the three language columns with `pdftotext` (poppler-utils). Column edges were measured with `pdftotext -bbox`: RW `x=60 W=225`, EN `x=285 W=227`, FR `x=512 W=238`, all `y=60 H=760`.
- `gazette/importer.py` — parses the extracted columns into 85 trilingual `ContentSection` blocks (7 orders, 7 tables of contents, 7 preambles, 46 articles, 6 annexes, 12 closings) on the single `AcademicContent` record. Idempotent: re-running replaces sections that have an `order_ref`.
- `gazette/translations_seed.py` — Kinyarwanda and French copy for the existing Figma-derived lesson rows, quiz questions/options and progress labels. Only fills empty `_rw`/`_fr` fields, so admin edits are preserved.

## Usage

Re-extract the columns (only needed if you change the PDF or want cleaner output):

```bash
bash tools/extract_gazette.sh
```

From `Uruhushyacad/`:

```bash
python manage.py migrate          # applies schema + seeds the single content and gazette
python manage.py import_gazette   # optional: re-import the three extracted columns
python manage.py check
```

The `lessons` app exposes the import as the Django management command `lessons/management/commands/import_gazette.py`, which delegates to `tools.gazette.importer.import_gazette`.
