"""
WSGI config for agenda_coletiva project.
"""
import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'agenda_coletiva.settings.development')

application = get_wsgi_application()
