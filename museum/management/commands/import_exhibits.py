import csv
from django.core.management.base import BaseCommand
from museum.models import Exhibit
from django.core.files import File
from django.conf import settings
import os

class Command(BaseCommand):
    help = 'Импорт экспонатов из CSV'

    def add_arguments(self, parser):
        parser.add_argument('csv_path', type=str, help='Путь к CSV-файлу с экспонатами')

    def handle(self, *args, **options):
        csv_path = options['csv_path']
        with open(csv_path, encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                exhibit, created = Exhibit.objects.get_or_create(
                    name=row['name'],
                    defaults={
                        'description': row['description'],
                    }
                )
                image_path = row.get('image')
                if image_path:
                    full_path = os.path.join(settings.MEDIA_ROOT, image_path)
                    if os.path.exists(full_path):
                        exhibit.image.name = image_path
                exhibit.save()

        self.stdout.write(self.style.SUCCESS('✅ Импорт завершён успешно!'))
