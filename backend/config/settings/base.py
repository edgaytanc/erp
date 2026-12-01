from pathlib import Path
import os
import dj_database_url
import environ

BASE_DIR = Path(__file__).resolve().parent.parent.parent

env = environ.Env(
    DEBUG=(bool, False),
)

# Lee infra/env/.env si existe en el sistema de archivos
ENV_FILE = BASE_DIR.parent / "infra" / "env" / ".env"
if ENV_FILE.exists():
    environ.Env.read_env(ENV_FILE)

SECRET_KEY = env("DJANGO_SECRET_KEY", default="change-me")
DEBUG = env("DJANGO_DEBUG", default=False)

_raw_hosts = os.environ.get("DJANGO_ALLOWED_HOSTS", "")
_parsed_hosts = [h.strip() for h in _raw_hosts.split(",") if h.strip()]
ALLOWED_HOSTS = _parsed_hosts or env.list(
    "DJANGO_ALLOWED_HOSTS",
    default=["erp.pcychips.com", "144.217.82.146", "localhost", "127.0.0.1"],
)

INSTALLED_APPS = [
    # Django
    "corsheaders",
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.postgres",

    # Terceros
    "rest_framework",
    "drf_spectacular",

    # Apps
    "apps.accounts",
    "apps.core",
    "apps.inventory",
    "apps.sales",
    "apps.purchases",
    "apps.config_module",
    "apps.reports",
]

MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

# Base de datos (lee DATABASE_URL o usa SQLite como fallback)
DATABASES = {
    "default": dj_database_url.config(
        default=f"sqlite:///{BASE_DIR / 'db.sqlite3'}",
        conn_max_age=600,
        conn_health_checks=True,
    )
}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "es-gt"
TIME_ZONE = "America/Guatemala"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

AUTH_USER_MODEL = "accounts.User"

# DRF + OpenAPI
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "rest_framework_simplejwt.authentication.JWTAuthentication",
    ),
    "DEFAULT_PERMISSION_CLASSES": (
        "rest_framework.permissions.IsAuthenticated",
    ),
}

SPECTACULAR_SETTINGS = {
    "TITLE": "ERP - Miscelánea Flor del Campo",
    "DESCRIPTION": "API REST del ERP (Inventario, Ventas, Compras, Configuración).",
    "VERSION": "0.1.0",
}

_raw_cors = os.environ.get("CORS_ALLOWED_ORIGINS", "")
_parsed_cors = [o.strip() for o in _raw_cors.split(",") if o.strip()]
CORS_ALLOWED_ORIGINS = _parsed_cors or env.list(
    "CORS_ALLOWED_ORIGINS",
    default=[
        "https://erp.pcychips.com",
        "http://144.217.82.146",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
)


# --- ENSURE ALLOWED HOSTS ---
ALLOWED_HOSTS = list(dict.fromkeys([*(ALLOWED_HOSTS if "ALLOWED_HOSTS" in globals() else []), * ['erp.pcychips.com', '144.217.82.146', 'localhost', '127.0.0.1']]))
