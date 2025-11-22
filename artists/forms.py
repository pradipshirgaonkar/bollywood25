# artists/forms.py
from django import forms
from .models import ArtistProfile

class ArtistProfileForm(forms.ModelForm):
    class Meta:
        model = ArtistProfile
        fields = ['age', 'height_cm', 'weight_kg', 'look_alikes', 'categories', 'rate_per_day', 'bio', 'portfolio_photos', 'portfolio_videos', 'profile_picture']
        widgets = {
            'portfolio_photos': forms.Textarea(attrs={'rows': 3}),  # JSON as text for now
            'portfolio_videos': forms.Textarea(attrs={'rows': 3}),
        }