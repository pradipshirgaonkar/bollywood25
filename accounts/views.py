# accounts/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import SignupForm

def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            if user.user_type == 'artist':
                return redirect('artist_dashboard')
            else:
                return redirect('job_list')
    else:
        form = SignupForm()
    return render(request, 'accounts/signup.html', {'form': form})