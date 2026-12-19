# ChikkuNest — Local Service Provider Finder System

Django + SQLite academic mini project. Responsive discovery, verified provider listings, customer accounts, provider onboarding, booking lifecycle, reviews and Django admin.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations marketplace
python manage.py migrate
python manage.py seed_demo
python manage.py createsuperuser
python manage.py runserver
```

Visit http://127.0.0.1:8000. Admin: http://127.0.0.1:8000/admin/. Admin can approve new providers using the `verified` checkbox. Seeded providers are fictional and have unusable passwords. Register a separate account for booking.

## Security and limitations

Django built-in authentication, CSRF protection, ORM, authorization and password validators. Booking status transitions are restricted to the provider. A completed booking can be reviewed once by its customer. Demo phone numbers and listings are fictional. No real geolocation, background checks, payment processing, SMS or guarantees of availability. For deployment set a strong DJANGO_SECRET_KEY, DJANGO_DEBUG=0, ALLOWED_HOSTS, HTTPS, secure cookies and production static/media handling. Do not use this prototype as a trusted emergency service.

## Pages
Landing /, discovery /services/, provider detail /services/<id>/, register/login, dashboard, become-provider, booking request, review and Django admin.
