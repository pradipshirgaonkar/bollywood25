# artists/models.py
from django.db import models
from django.contrib.auth import get_user_model
from cloudinary.models import CloudinaryField

User = get_user_model()

class ArtistProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='artistprofile')
    profile_picture = CloudinaryField('image', blank=True, null=True)
    age = models.IntegerField(blank=True, null=True)
    height_cm = models.IntegerField(blank=True, null=True)
    weight_kg = models.IntegerField(blank=True, null=True)
    look_alikes = models.TextField(blank=True, help_text="e.g., Salman Khan, Deepika Padukone")
    categories = models.CharField(max_length=200, blank=True, help_text="Bollywood, South, OTT, Ads, Music Video, Web Series, Child Artist, Dancer/Double")
    rate_per_day = models.IntegerField(default=5000)
    portfolio_photos = models.JSONField(default=list)  # Cloudinary URLs
    portfolio_videos = models.JSONField(default=list)
    bio = models.TextField(blank=True)
    rating = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"