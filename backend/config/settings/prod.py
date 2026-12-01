import os
from .base import *  # noqa

DEBUG = False

CSRF_TRUSTED_ORIGINS = [
    "https://erp.pcychips.com",
    "http://144.217.82.146",
    "http://localhost",
    "http://127.0.0.1",
]

CORS_ALLOWED_ORIGINS = [
    "https://erp.pcychips.com",
    "http://144.217.82.146",
    "http://localhost",
    "http://127.0.0.1",
]

SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
USE_X_FORWARDED_HOST = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
X_FRAME_OPTIONS = "DENY"
