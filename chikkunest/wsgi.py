import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','chikkunest.settings')
from django.core.wsgi import get_wsgi_application
application=get_wsgi_application()

if os.environ.get('VERCEL') and not os.path.exists('/tmp/db.sqlite3'):
    from django.core.management import call_command
    call_command('migrate', interactive=False)
    call_command('seed_demo')
