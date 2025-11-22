# casting/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import JobPost
from .forms import JobPostForm

@login_required
def post_job(request):
    if request.user.user_type != 'casting':
        return redirect('home')
    if request.method == 'POST':
        form = JobPostForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.user = request.user
            job.save()
            return redirect('job_list')
    else:
        form = JobPostForm()
    return render(request, 'casting/post_job.html', {'form': form})

@login_required
def job_list(request):
    jobs = JobPost.objects.filter(is_active=True)
    return render(request, 'casting/job_list.html', {'jobs': jobs})