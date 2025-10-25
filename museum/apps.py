# museum/apps.py
from django.apps import AppConfig
import os

class MuseumConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'museum'

    def ready(self):
        from django.conf import settings
        csv_path = os.path.join(settings.BASE_DIR, 'museum', 'exhibits.csv')
        if os.path.exists(csv_path):
            from museum.management.commands.import_exhibits import Command
            cmd = Command()
            try:
                cmd.handle(csv_path=csv_path)
            except Exception:
                pass
