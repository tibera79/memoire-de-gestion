# livrables/serializers.py
from rest_framework import serializers
from .models import Livrable

class LivrableSerializer(serializers.ModelSerializer):
    class Meta:
        model = Livrable
        fields = '__all__'
