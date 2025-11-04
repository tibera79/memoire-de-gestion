# projets/views.py
from rest_framework import viewsets
from .models import Projet
from .serializers import ProjetSerializer

class ProjetViewSet(viewsets.ModelViewSet):
    queryset = Projet.objects.all()
    serializer_class = ProjetSerializer
