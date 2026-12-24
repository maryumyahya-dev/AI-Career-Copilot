from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import JobApplication
from .forms import JobApplicationForm

@login_required
def dashboard(request):
    applications = JobApplication.objects.filter(user=request.user).order_by('-date_applied')
    return render(request, 'dashboard/index.html', {'applications': applications})

@login_required
def add_application(request):
    if request.method == 'POST':
        form = JobApplicationForm(request.POST)
        if form.is_valid():
            app = form.save(commit=False)
            app.user = request.user
            app.save()
            return redirect('dashboard:dashboard')
    else:
        form = JobApplicationForm()
    return render(request, 'dashboard/app_form.html', {'form': form})
