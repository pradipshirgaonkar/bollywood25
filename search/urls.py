# search/urls.py
from django.urls import path
from .views import home, search_artists

urlpatterns = [
    path('', home, name='home'),
    path('search/', search_artists, name='search_artists'),
]