# utilisateurs/serializers.py
from rest_framework import serializers
from .models import Utilisateur

# Serializer pour le login
class AuthSerializer(serializers.Serializer):
    email = serializers.EmailField()
    motdepasse = serializers.CharField(write_only=True)

# Serializer pour le ViewSet
class UtilisateurSerializer(serializers.ModelSerializer):
    class Meta:
        model = Utilisateur
        fields = ['id', 'nom', 'prenom', 'email', 'role']
