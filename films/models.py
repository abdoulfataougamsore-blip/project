from django.core.exceptions import ValidationError
from django.db import models


TYPEFILMS_CHOICES = [
    ('documentaire', 'Documentaire'),
    ('fiction', 'Fiction'),
]
METRIQUE_CHOICES = [
    ('court_metrage', 'Court métrage'),
    ('long_metrage', 'Long métrage'),
]


class Film(models.Model):
    affiche = models.ImageField(upload_to='films/affiches', blank=True)
    titre = models.CharField(max_length=200)
    realisateur = models.ForeignKey(
        'artistes.Artiste',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='films_realises',
    )
    acteurs = models.ManyToManyField(
        'artistes.Artiste',
        blank=True,
        related_name='films_joues',
    )
    annee_production = models.IntegerField()
    duree = models.IntegerField()
    synopsis = models.TextField()
    langue =  models.CharField(max_length=50)
    pays =  models.CharField(max_length=50)
    categorie = models.ForeignKey(
        'Categorie',
        on_delete=models.PROTECT,
        related_name='films',
        null=True,
    )


    def __str__(self):
        return self.titre


class Categorie(models.Model):
    typefilms = models.CharField(max_length=50, choices=TYPEFILMS_CHOICES)
    metrique = models.CharField(max_length=50, choices=METRIQUE_CHOICES)

    class Meta:
        verbose_name = "Catégorie de film"
        verbose_name_plural = "Catégories de films"
        ordering = ['typefilms', 'metrique']
        constraints = [
            models.UniqueConstraint(
                fields=['typefilms', 'metrique'],
                name='unique_categorie_typefilms_metrique',
            ),
        ]

    def nom_prix(self, rang):
        if self.metrique == 'court_metrage':
            suffixe = (
                ' (Fiction)'
                if self.typefilms == 'fiction'
                else ' (Documentaire)'
            )
            noms = {
                1: f"Poulain d'Or{suffixe}",
                2: f"Poulain d'Argent{suffixe}",
                3: f"Poulain de Bronze{suffixe}",
            }
        elif self.metrique == 'long_metrage':
            suffixe = (
                ' (Fiction)'
                if self.typefilms == 'fiction'
                else ' (Documentaire)'
            )
            noms = {
                1: f"Étalon d'Or de Yennenga{suffixe}",
                2: f"Étalon d'Argent de Yennenga{suffixe}",
                3: f"Étalon de Bronze de Yennenga{suffixe}",
            }
        
        
        else:
            raise ValueError("Type de film ou métrique non pris en charge.")

        try:
            return noms[rang]
        except KeyError as error:
            raise ValueError("Le rang doit être 1, 2 ou 3.") from error

    def __str__(self):
        return f"{self.get_typefilms_display()} — {self.get_metrique_display()}"


class Edition(models.Model):
    theme = models.CharField(max_length=200)
    date_debut = models.DateField()
    annee_edition = models.IntegerField() 
    date_fin = models.DateField()

    def __str__(self):
        return f"{self.theme} ({self.annee_edition})"

class PrixFilm(models.Model):
    RANG_CHOICES = [
        (1, '1er'),
        (2, '2eme'),
        (3, '3eme'),
    ]

    nom_prix = models.TextField(max_length=150, editable=False)
    description = models.TextField(blank=True)
    categorie = models.ForeignKey(
        Categorie,
        on_delete=models.PROTECT,
        related_name='prix',
        null=True,
    )
    rang = models.PositiveSmallIntegerField(
        choices=RANG_CHOICES,
        null=True,
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['categorie', 'rang'],
                name='unique_prixfilm_categorie_rang',
            ),
        ]

    def clean(self):
        super().clean()
        errors = {}
        if not self.categorie_id:
            errors['categorie'] = "Choisissez une catégorie pour ce prix."
        if self.rang not in dict(self.RANG_CHOICES):
            errors['rang'] = "Choisissez un rang valide pour ce prix."
        if errors:
            raise ValidationError(errors)
        self.nom_prix = self.categorie.nom_prix(self.rang)

    def save(self, *args, **kwargs):
        if self.categorie_id and self.rang in dict(self.RANG_CHOICES):
            self.nom_prix = self.categorie.nom_prix(self.rang)
        super().save(*args, **kwargs)

    def __str__(self):
        if self.categorie_id:
            return f"{self.nom_prix} — {self.categorie}"
        return self.nom_prix

class PalmaresFilm(models.Model):
    film = models.ForeignKey(Film, on_delete=models.CASCADE)
    prix = models.ForeignKey(PrixFilm, on_delete=models.CASCADE)
    edition = models.ForeignKey(Edition, on_delete=models.CASCADE)
    date_attribution = models.DateField()

    def clean(self):
        super().clean()
        if not self.film_id or not self.prix_id:
            return
        if (
            not self.prix.categorie_id
            or self.prix.rang not in dict(PrixFilm.RANG_CHOICES)
        ):
            raise ValidationError({
                'prix': "Ce prix doit être associé à une catégorie et à un rang."
            })
        if self.film.categorie_id != self.prix.categorie_id:
            raise ValidationError({
                'film': "Le film doit correspondre à la catégorie du prix."
            })

    def __str__(self):
        return f"{self.film}-{self.prix}"
        



