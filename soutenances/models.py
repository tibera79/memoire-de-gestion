from django.db import models

class Soutenance(models.Model):
    titre = models.CharField(max_length=200)
    date = models.DateField()
    salle = models.CharField(max_length=50)
    planifiee = models.BooleanField(default=False)

    def __str__(self):
        return self.titre
