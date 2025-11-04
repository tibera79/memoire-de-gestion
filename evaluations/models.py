from django.db import models
from django.utils import timezone


class Evaluation(models.Model):
    titre = models.CharField(max_length=255)
    contenu = models.TextField()
    date = models.DateTimeField(default=timezone.now)
    note = models.IntegerField()  # Par exemple, sur 20
    utilisateur = models.ForeignKey('auth.User', on_delete=models.CASCADE)  # Associe à un utilisateur

    def __str__(self):
        return self.titre


from django.db import models

# Create your models here.
