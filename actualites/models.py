from django.db import models
from django.utils import timezone


class Actualites(models.Model):
    titre = models.CharField(max_length=250, verbose_name="Titre de l'article")
    contenu = models.TextField(verbose_name="Contenu de l'actualité")
    image = models.ImageField(upload_to='actualites/', blank=True, verbose_name="Illustration")
    date_publication = models.DateTimeField(default=timezone.now, verbose_name="Date de publication")

    class Meta:
        verbose_name = "Actualité"
        verbose_name_plural = "Actualités"
        ordering = ['-date_publication']

    def __str__(self):
        return self.titre

