# bollywood25/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('allauth.urls')),
    path('', include('search.urls')),           # Home page
    path('artists/', include('artists.urls')),  # Artist dashboard & profile
    path('casting/', include('casting.urls')),  # Job postings
]

# Media files serve karne ke liye (development mein)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)