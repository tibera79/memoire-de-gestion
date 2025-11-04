# administrateur/urls.py
from rest_framework import routers
from django.urls import path, include
from .views import AdministrateurViewSet

router = routers.DefaultRouter()
router.register(r'administrateurs', AdministrateurViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
