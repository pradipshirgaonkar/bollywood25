# casting/forms.py
from django import forms
from .models import JobPost

class JobPostForm(forms.ModelForm):
    class Meta:
        model = JobPost
        fields = ['title', 'description', 'look_alike_needed', 'gender', 'age_range', 'categories', 'budget', 'shoot_dates', 'location']