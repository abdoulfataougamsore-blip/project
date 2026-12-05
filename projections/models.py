from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone

class Salle(models.Model):
    nom = models.CharField(max_length=200)
    lieu = models.CharField(max_length=200)
    capacite = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.nom} ({self.lieu})"

class Projection(models.Model):
    film = models.ForeignKey('films.film', on_delete=models.CASCADE, related_name='projections')
    salle = models.ForeignKey('Salle', on_delete=models.PROTECT)
    date_debut = models.DateTimeField()
    date_fin = models.DateTimeField()
    spectateurs = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.film} -{self.salle.nom} -{self.date_debut:%d/%m/%Y %H:%M}"
    def clean(self):
        if not (self.date_debut and self.date_fin and self.salle_id):
            return
        if self.date_fin <= self.date_debut:
            raise ValidationError('La fin de la projection doit etre après son debut.')
        conflit = Projection.objects.filter(
            salle=self.salle,
            date_debut__lt=self.date_fin,
            date_fin__gt=self.date_debut,
        ).exclude(pk=self.pk)
        if conflit.exists():
            raise ValidationError('cette salle est deja occupée sur ce creneau.')
    @property
    def statut(self):
        now = timezone.now()
        if now < self.date_debut:
            return 'A venir'
        elif now <= self.date_fin:
            return 'Encours'
        else:
            return 'Terminée'


