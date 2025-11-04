# encadrant/serializers.py
from rest_framework import serializers
from .models import Encadrant

class EncadrantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Encadrant
        fields = '__all__'
