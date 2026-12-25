"""Import the full trilingual Official Gazette into the single AcademicContent."""

from django.db import migrations

from tools.gazette.importer import import_gazette


def load_gazette(apps, schema_editor):
    import_gazette(apps=apps)


class Migration(migrations.Migration):
    dependencies = [
        ("lessons", "0003_academiccontent_checkpoint_completed_status_fr_and_more"),
        ("assessment", "0003_quizoption_label_fr_quizoption_label_rw_and_more"),
    ]

    operations = [migrations.RunPython(load_gazette, migrations.RunPython.noop)]
