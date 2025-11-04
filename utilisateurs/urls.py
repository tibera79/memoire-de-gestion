from django.urls import path, include
from rest_framework import routers

from . import views
from .views import UtilisateurViewSet

router = routers.DefaultRouter()
router.register(r'utilisateurs', UtilisateurViewSet)

urlpatterns = [
    path("login/", views.login_view, name="login"),
    path('', include(router.urls)),
]
