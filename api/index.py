import os
import sys

sys.path.insert(0, os.path.dirname(__file__) + '/..')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'littlelemon.settings')

import django
django.setup()

from django.core.handlers.wsgi import WSGIHandler

app = WSGIHandler()

def handler(request, context):
    return app(request, context)