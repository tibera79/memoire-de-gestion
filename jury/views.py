# jury/views.py
from rest_framework import viewsets
from .models import Jury
from .serializers import JurySerializer

class JuryViewSet(viewsets.ModelViewSet):
    queryset = Jury.objects.all()
    serializer_class = JurySerializer
