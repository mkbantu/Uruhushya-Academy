"""Load the trilingual Official Gazette into the single AcademicContent."""

from django.core.management.base import BaseCommand

from tools.gazette.importer import import_gazette


class Command(BaseCommand):
    help = "Import the three-language Official Gazette into AcademicContent."

    def add_arguments(self, parser):
        parser.add_argument(
            "--source-dir",
            default=None,
            help="Directory containing gazette-rw.txt, gazette-en.txt, gazette-fr.txt.",
        )

    def handle(self, *args, **options):
        count = import_gazette(source_dir=options["source_dir"])
        self.stdout.write(
            self.style.SUCCESS(f"Imported {count} gazette sections into the single AcademicContent.")
        )
