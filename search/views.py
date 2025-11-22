# search/views.py
from django.shortcuts import render
from django.db.models import Q
from artists.models import ArtistProfile

def home(request):
    return render(request, 'search/home.html')

def search_artists(request):
    query = request.GET.get('q', '')
    category = request.GET.get('category', '')
    look_alike = request.GET.get('look_alike', '')
    profiles = ArtistProfile.objects.all()
    if query:
        profiles = profiles.filter(Q(bio__icontains=query) | Q(look_alikes__icontains=query))
    if category:
        profiles = profiles.filter(categories__icontains=category)
    if look_alike:
        profiles = profiles.filter(look_alikes__icontains=look_alike)
    return render(request, 'search/search.html', {'profiles': profiles})