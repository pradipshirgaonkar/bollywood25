# artists/urls.py
from django.urls import path
from .views import artist_dashboard, artist_profile

urlpatterns = [
    path('dashboard/', artist_dashboard, name='artist_dashboard'),
    path('profile/', artist_profile, name='artist_profile'),
]