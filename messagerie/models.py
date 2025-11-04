from django.db import models
from utilisateurs.models import Utilisateur  # Votre modèle custom

class Conversation(models.Model):
    titre = models.CharField(max_length=255)
    #created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre

class ConversationParticipant(models.Model):
    conversation = models.ForeignKey(
        Conversation, on_delete=models.CASCADE, related_name='participants'
    )
    user = models.ForeignKey(
        Utilisateur, on_delete=models.CASCADE, related_name='conversations'
    )

    class Meta:
        unique_together = ('conversation', 'user')  # Pas de doublons
        #ordering = ['-conversation__created_at']  # Tri par date récente

    def __str__(self):
        return f"{self.user.nom} dans {self.conversation.titre}"

class Message(models.Model):
    conversation = models.ForeignKey(
        Conversation, on_delete=models.CASCADE, related_name='messages'

    )
    sender = models.ForeignKey(
        Utilisateur, on_delete=models.CASCADE, related_name='messages_envoyes'
    )
    content = models.TextField()  # Champ manquant : le texte du message
    timestamp = models.DateTimeField(auto_now_add=True)  # Horodatage automatique
    is_read = models.BooleanField(default=False)  # Optionnel : pour tracker les lectures

    class Meta:
        ordering = ['timestamp']  # Tri chronologique
        indexes = [models.Index(fields=['conversation', 'timestamp'])]  # Pour queries rapides

    def __str__(self):
        return f"{self.sender.nom} → {self.conversation.titre}: {self.content[:20]}"