from django.urls import path
from .consumers import WSConsumer


ws_urlpatterns = [
    path('ws/some_url/', WSConsumer.as_asgi())
]



# from django.urls import re_path
# from . import consumers

# websocket_urlpatterns = [
#     re_path(r'ws/some_url/$', consumers.WSConsumer.as_asgi()),
# ]
