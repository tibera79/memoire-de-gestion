from django.db import models

class Livrable(models.Model):
    titre = models.CharField(max_length=200)
    fichier = models.FileField(upload_to='livrables/')
    date_soumission = models.DateField()
    # on fait un ForeignKey ou ManyToMany mais avec un related_name unique
    projet = models.ForeignKey(
        'projets.Projet',
        on_delete=models.CASCADE,
        related_name='livrables_associes'
    )

    def __str__(self):
        return self.titre
