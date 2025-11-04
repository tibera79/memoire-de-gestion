# backend_memoire/urls.py
from django.contrib import admin
from django.urls import path, include




urlpatterns = [
    path('admin/', admin.site.urls),

    # Routes API
    path('api/', include('utilisateurs.urls')),
    path('api/', include('etudiant.urls')),
    path('api/', include('administrateur.urls')),
    path('api/', include('encadrant.urls')),
    path('api/', include('projets.urls')),
    path('api/', include('livrables.urls')),
    path('api/', include('soutenances.urls')),
    path('api/', include('jury.urls')),
    path('api/', include('commentaire.urls')),
    path('api/messageries/', include('messagerie.urls')),

    path('api/', include('notifications.urls')),
    path('api/', include('evaluations.urls')),
    # Inclure d'autres applications ici


]
