import os
import sys
import shutil

sys.path.insert(0, os.path.dirname(__file__) + '/..')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'littlelemon.settings')

import django
django.setup()

if 'VERCEL' in os.environ:
    db_src = os.path.join(os.path.dirname(__file__), '..', 'db.sqlite3')
    db_dst = '/tmp/db.sqlite3'
    if not os.path.exists(db_dst) and os.path.exists(db_src):
        shutil.copy2(db_src, db_dst)

from django.core.handlers.wsgi import WSGIHandler

app = WSGIHandler()

def handler(request, context):
    return app(request, context)