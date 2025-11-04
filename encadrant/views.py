# encadrant/views.py
from rest_framework import viewsets
from .models import Encadrant
from .serializers import EncadrantSerializer

class EncadrantViewSet(viewsets.ModelViewSet):
    queryset = Encadrant.objects.all()
    serializer_class = EncadrantSerializer
