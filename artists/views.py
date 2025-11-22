# artists/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import ArtistProfile
from .forms import ArtistProfileForm

@login_required
def artist_dashboard(request):
    if not ArtistProfile.objects.filter(user=request.user).exists():
        return redirect('home')
    return render(request, 'artists/dashboard.html')

@login_required
def artist_profile(request):
    profile, created = ArtistProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = ArtistProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('artist_dashboard')
    else:
        form = ArtistProfileForm(instance=profile)
    return render(request, 'artists/profile.html', {'form': form})