# administrateur/views.py
from rest_framework import viewsets
from .models import Administrateur
from .serializers import AdministrateurSerializer

class AdministrateurViewSet(viewsets.ModelViewSet):
    queryset = Administrateur.objects.all()
    serializer_class = AdministrateurSerializer
