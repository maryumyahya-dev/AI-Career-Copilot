from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render
from dashboard.views import dashboard

def index(request):
    if request.user.is_authenticated:
        from django.shortcuts import redirect
        return redirect('dashboard:dashboard')
    return render(request, 'index.html')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('dashboard/', include('dashboard.urls')),
    path('ai/', include('ai_features.urls')),
    path('', index, name='index'),
]
