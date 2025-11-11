"""
ASGI config for gestion_grandeurs project.

It exposes the ASGI callable as a module-level variable named `application`.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/asgi/
"""

import os
import django

from channels.routing import ProtocolTypeRouter, URLRouter
from channels.security.websocket import AllowedHostsOriginValidator
from channels.auth import AuthMiddlewareStack
from dashboard.routing import websocket_urlpatterns
from django.core.asgi import get_asgi_application

from mqtt_topics.consumers import MyMqttConsumer

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gestion_grandeurs.settings')

application = get_asgi_application()

django.setup()

application = ProtocolTypeRouter({
    'http': get_asgi_application(),
    'mqtt' : MyMqttConsumer.as_asgi(),
    'websocket': AllowedHostsOriginValidator(AuthMiddlewareStack(URLRouter(websocket_urlpatterns))),

})