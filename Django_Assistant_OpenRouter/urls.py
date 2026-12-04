from django.urls import path

from views import assistant, home

urlpatterns = [
    path("", home),
    path("assistant/", assistant, name="assistant"),
]
