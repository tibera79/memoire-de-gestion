from django.db import models

class Jury(models.Model):
    nom = models.CharField(max_length=100)
    projets_evalues = models.ManyToManyField('projets.Projet', related_name='juries', blank=True)
    def __str__(self):
        return self.nom
