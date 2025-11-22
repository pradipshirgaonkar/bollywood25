# casting/models.py
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class JobPost(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    look_alike_needed = models.CharField(max_length=100, blank=True)
    gender = models.CharField(max_length=1, choices=[('M', 'Male'), ('F', 'Female'), ('O', 'Other')], blank=True)
    age_range = models.CharField(max_length=20, blank=True)
    categories = models.CharField(max_length=200, blank=True)
    budget = models.IntegerField()
    shoot_dates = models.CharField(max_length=100)
    location = models.CharField(max_length=100, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title