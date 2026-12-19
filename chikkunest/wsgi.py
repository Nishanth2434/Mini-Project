import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','chikkunest.settings')
from django.core.wsgi import get_wsgi_application
application=get_wsgi_application()

if os.environ.get('VERCEL') and not os.path.exists('/tmp/db.sqlite3'):
    from django.core.management import call_command
    from django.contrib.auth.models import User
    call_command('migrate', interactive=False)
    call_command('seed_demo')
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
