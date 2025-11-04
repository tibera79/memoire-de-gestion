# administrateur/serializers.py
from rest_framework import serializers
from .models import Administrateur

class AdministrateurSerializer(serializers.ModelSerializer):
    class Meta:
        model = Administrateur
        fields = '__all__'
