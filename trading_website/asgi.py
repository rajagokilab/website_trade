"""
ASGI config for trading_website project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'trading_website.settings')

application = get_asgi_application()

EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'rajagokilavivek@gmail.com'
EMAIL_HOST_PASSWORD = 'qpdz nvas kzog akif'  # Your generated App Password
DEFAULT_FROM_EMAIL = 'TradeSite rajagokilavivek@gmail.com'

