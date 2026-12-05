from django.core.management.base import BaseCommand

from web.models import (
    Certificate,
    Education,
    Experience,
    Note,
    Project,
    SiteProfile,
)
from web.seed_data import apply_seed_data


class Command(BaseCommand):
    help = 'Portfolyo ve teknik notlar için başlangıç verilerini yükler veya günceller.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--force',
            action='store_true',
            help='SiteProfile mevcut olsa bile proje ve not kayıtlarını günceller.',
        )

    def handle(self, *args, **options):
        models_tuple = (SiteProfile, Project, Note, Experience, Education, Certificate)
        apply_seed_data(models_tuple, only_if_empty=not options['force'])
        self.stdout.write(self.style.SUCCESS('Editorial v2 içerikleri başarıyla hazırlandı.'))
