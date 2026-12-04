import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

SECRET_KEY = os.environ.get(
    "SECRET_KEY",
    "django-assistant-render-temporary-key"
)

DEBUG = False

ALLOWED_HOSTS = ["*"]

ROOT_URLCONF = "urls"

MIDDLEWARE = [
    "django.middleware.csrf.CsrfViewMiddleware",
]

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [],
        },
    },
]
