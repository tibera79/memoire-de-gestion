from django.db import models

# Create your models here.
from django.db import models
from django.utils import timezone


class Notification(models.Model):
    TYPE_CHOICES = [
        ('nouveau_livrable', 'Nouveau Livrable'),
        ('nouvelle_soutenance', 'Nouvelle Soutenance'),
        # Ajoute d'autres types si nécessaire
    ]

    contenu = models.TextField()
    type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    date = models.DateTimeField(default=timezone.now)
    est_lu = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.type}: {self.contenu[:50]}"