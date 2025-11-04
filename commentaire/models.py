from django.db import models
from datetime import date


class Commentaire(models.Model):
    texte = models.TextField()
    date = models.DateField(default=date.today)
    livrable = models.ForeignKey('livrables.Livrable', on_delete=models.CASCADE, related_name='commentaires')

    def __str__(self):
        return self.texte[:50]
