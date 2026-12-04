import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

SECRET_KEY = os.environ.get("SECRET_KEY", "temporary-django-key-change-later")

DEBUG = False

ALLOWED_HOSTS = ["*"]

ROOT_URLCONF = "urls"

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
]

INSTALLED_APPS = []

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.csrf",
            ],
        },
    },
]

WSGI_APPLICATION = "wsgi.application"

CSRF_TRUSTED_ORIGINS = [
    f"https://{os.environ['RENDER_EXTERNAL_HOSTNAME']}"
] if os.environ.get("RENDER_EXTERNAL_HOSTNAME") else []

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
