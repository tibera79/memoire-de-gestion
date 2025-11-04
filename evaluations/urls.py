from django.urls import path, include
from rest_framework import routers
from .views import EvaluationViewSet

router = routers.DefaultRouter()
router.register(r'evaluations', EvaluationViewSet)

urlpatterns = [
    path('', include(router.urls)),
]