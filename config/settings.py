import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Render define la variable RENDER automáticamente
EN_RENDER = "RENDER" in os.environ

if EN_RENDER:
    SECRET_KEY = os.environ["SECRET_KEY"]
else:
    SECRET_KEY = "clave-solo-para-pruebas-locales"

DEBUG = not EN_RENDER

ALLOWED_HOSTS = ["localhost", "127.0.0.1"]
host_render = os.environ.get("RENDER_EXTERNAL_HOSTNAME")
if host_render:
    ALLOWED_HOSTS.append(host_render)

INSTALLED_APPS = []

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
    }
]

WSGI_APPLICATION = "config.wsgi.application"

LANGUAGE_CODE = "es-mx"
TIME_ZONE = "America/Mexico_City"

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "loggers": {"django": {"handlers": ["console"], "level": "ERROR"}},
}
