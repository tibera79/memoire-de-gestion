from rest_framework import serializers
from .models import Conversation, ConversationParticipant, Message
from utilisateurs.models import Utilisateur

class UtilisateurSerializer(serializers.ModelSerializer):
    class Meta:
        model = Utilisateur
        fields = ['id', 'nom', 'prenom', 'email', 'role']

class ConversationParticipantSerializer(serializers.ModelSerializer):
    user = UtilisateurSerializer(read_only=True)

    class Meta:
        model = ConversationParticipant
        fields = ['id', 'conversation', 'user']

class MessageSerializer(serializers.ModelSerializer):
   # sender = UtilisateurSerializer(read_only=True)

    class Meta:
        model = Message
        fields = ['id', 'conversation', 'sender', 'content', 'timestamp', 'is_read']







    #def create(self, validated_data):
        #validated_data.pop('sender', None)
       # return Message.objects.create(sender=self.context['request'].user, **validated_data)

class ConversationSerializer(serializers.ModelSerializer):
    participants = ConversationParticipantSerializer(many=True, read_only=True)
    messages = MessageSerializer(many=True, read_only=True)

    class Meta:
        model = Conversation
        fields = ['id', 'titre', 'timestamp', 'participants', 'messages']
