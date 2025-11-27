"""
URL configuration for TaskManager project.
"""
from django.contrib import admin
from django.urls import path, include
from tasks.views import home_view

urlpatterns = [
    # Admin Django
    path('admin/', admin.site.urls),
    
    # URLs OIDC (mozilla-django-oidc)
    # Inclut: /oidc/authenticate/, /oidc/callback/, /oidc/logout/
    path('oidc/', include('mozilla_django_oidc.urls')),
    
    # Application des tâches
    path('tasks/', include('tasks.urls')),
    
    # Page d'accueil
    path('', home_view, name='home'),
]
