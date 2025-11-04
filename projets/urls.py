# projets/urls.py
from rest_framework import routers
from django.urls import path, include
from .views import ProjetViewSet

router = routers.DefaultRouter()
router.register(r'projets', ProjetViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
