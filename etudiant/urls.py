# etudiant/urls.py
from rest_framework import routers
from django.urls import path, include
from .views import EtudiantViewSet

router = routers.DefaultRouter()
router.register(r'etudiants', EtudiantViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
