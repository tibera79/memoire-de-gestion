from django.db import models
from utilisateurs.models import Utilisateur
from projets.models import Projet
from livrables.models import Livrable

class Etudiant(Utilisateur):
    matricule = models.CharField(max_length=50)
    projets = models.ManyToManyField(Projet, related_name='etudiants', blank=True)
    livrables = models.ManyToManyField(Livrable, related_name='etudiants', blank=True)
