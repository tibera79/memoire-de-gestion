# soutenances/views.py
from rest_framework import viewsets
from .models import Soutenance
from .serializers import SoutenanceSerializer

class SoutenanceViewSet(viewsets.ModelViewSet):
    queryset = Soutenance.objects.all()
    serializer_class = SoutenanceSerializer
