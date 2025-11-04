# livrables/views.py
from rest_framework import viewsets
from .models import Livrable
from .serializers import LivrableSerializer

class LivrableViewSet(viewsets.ModelViewSet):
    queryset = Livrable.objects.all()
    serializer_class = LivrableSerializer
