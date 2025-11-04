# encadrant/urls.py
from rest_framework import routers
from django.urls import path, include
from .views import EncadrantViewSet

router = routers.DefaultRouter()
router.register(r'encadrants', EncadrantViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
