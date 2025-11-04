from rest_framework import viewsets, permissions
from .models import Conversation, ConversationParticipant, Message
from .serializers import ConversationSerializer, ConversationParticipantSerializer, MessageSerializer

class ConversationViewSet(viewsets.ModelViewSet):
    queryset = Conversation.objects.all()
    serializer_class = ConversationSerializer
    permission_classes = [permissions.AllowAny]  # ✅ accessible sans login


class ConversationParticipantViewSet(viewsets.ModelViewSet):
    queryset = ConversationParticipant.objects.all()
    serializer_class = ConversationParticipantSerializer
    permission_classes = [permissions.AllowAny]  # ✅ accessible sans login


class MessageViewSet(viewsets.ModelViewSet):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer
    permission_classes = [permissions.AllowAny]  # ✅ accessible sans login

    def perform_create(self, serializer):
        # ✅ On ne récupère plus l'utilisateur connecté,
        # on fait confiance au frontend pour fournir le sender.
        serializer.save()
