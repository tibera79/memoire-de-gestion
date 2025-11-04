from django.db import models
from utilisateurs.models import Utilisateur

class Encadrant(Utilisateur):
    specialite = models.CharField(max_length=100)
    # On garde la relation ManyToMany vers Projet, mais avec un related_name unique



    def __str__(self):
        return f"{self.nom} {self.prenom}"
