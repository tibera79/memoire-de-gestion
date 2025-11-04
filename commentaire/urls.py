# commentaire/urls.py
from rest_framework import routers
from django.urls import path, include
from .views import CommentaireViewSet

router = routers.DefaultRouter()
router.register(r'commentaires', CommentaireViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
