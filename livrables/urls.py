# livrables/urls.py
from rest_framework import routers
from django.urls import path, include
from .views import LivrableViewSet

router = routers.DefaultRouter()
router.register(r'livrables', LivrableViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
