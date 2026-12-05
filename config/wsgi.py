"""
WSGI config for config project.
"""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

application = get_wsgi_application()

# Canlı sunucuda yeni veritabanı tablolarını başlangıçta otomatik uygula
try:
    from django.core.management import call_command
    call_command('migrate', interactive=False, verbosity=0)
except Exception:
    pass
