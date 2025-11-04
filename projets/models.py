from django.db import models

class Projet(models.Model):
    STATUT_CHOICES = [
        ('en_cours', 'En Cours'),
        ('termine', 'Terminé'),
    ]
    titre = models.CharField(max_length=200)
    description = models.TextField()
    date_soumission = models.DateField()
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='en_cours')  # Assurez-vous que c'est ici
    encadrant = models.ForeignKey(
        'encadrant.Encadrant',
        on_delete=models.SET_NULL,
        null=True,
        related_name='projets_encadres_fk'
    )
    jury = models.ForeignKey(
        'jury.Jury',
        on_delete=models.SET_NULL,
        null=True,
        related_name='projets_juges_fk'
    )
    soutenance = models.OneToOneField(
        'soutenances.Soutenance',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='projet_associe'
    )

    def __str__(self):
        return self.titre