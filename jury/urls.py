# jury/urls.py
from rest_framework import routers
from django.urls import path, include
from .views import JuryViewSet

router = routers.DefaultRouter()
router.register(r'jury', JuryViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
