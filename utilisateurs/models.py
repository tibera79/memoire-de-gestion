# utilisateurs/models.py
from django.db import models

class Utilisateur(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    motdepasse = models.CharField(max_length=128)
    role = models.CharField(max_length=20, choices=[
        ('admin', 'Admin'),
        ('etudiant', 'Étudiant'),
        ('encadrant', 'Encadrant'),
        ('jury', 'Jury'),
    ], default='etudiant')
    authentifie = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.nom} {self.prenom}"
