# soutenances/urls.py
from rest_framework import routers
from django.urls import path, include
from .views import SoutenanceViewSet

router = routers.DefaultRouter()
router.register(r'soutenances', SoutenanceViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
