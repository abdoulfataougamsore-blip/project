class PrixArtiste(models.Model):
    TYPES_PRIX_ACTEUR = [
        ('PRIX_INTERPRETATION_M', "Prix d'interprétation masculine"),
        ('PRIX_INTERPRETATION_F', "Prix d'interprétation féminine"),
        ('PRIX_HONNEUR_ACTEUR', "Prix honorifique d'interprétation"),
        ('AUTRE', "Autre prix d'acteur"),
    ]

    acteur = models.ForeignKey(
        Artiste,
        on_delete=models.CASCADE,
        related_name='prix_acteur',
        limit_choices_to={'est_acteur': True},
    )
    film = models.ForeignKey(
        'films.Film',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='prix_acteurs',
    )
    edition = models.ForeignKey(
        'films.Edition',
        on_delete=models.PROTECT,
        related_name='prix_artistes',
    )
    type_prix = models.CharField(max_length=50, choices=TYPES_PRIX_ACTEUR)

    class Meta:
        verbose_name = "Prix d'acteur"
        verbose_name_plural = "Prix des acteurs"
        ordering = ['-edition__annee_editon']

    @property
    def annee(self):
        return self.edition.annee_editon

    def clean(self):
        if not self.acteur.est_acteur:
            raise ValidationError("Un prix d'artiste ne peut être attribué qu'à un acteur ou une actrice.")

        if self.type_prix == 'PRIX_INTERPRETATION_M' and self.acteur.sexe != 'M':
            raise ValidationError(
                "Le Prix d'interprétation masculine doit être attribué à un acteur de sexe masculin."
            )

        if self.type_prix == 'PRIX_INTERPRETATION_F' and self.acteur.sexe != 'F':
            raise ValidationError(
                "Le Prix d'interprétation féminine doit être attribué à une actrice de sexe féminin."
            )

    def __str__(self):
        return f"{self.get_type_prix_display()} ({self.edition.annee_editon}) - {self.acteur}"


class PalmaresArtiste(models.Model):
    SOURCE_CHOICES = [
        ('FILM_REALISE', "Prix obtenu par le film du réalisateur (ex: Étalon d'or)"),
        ('PRIX_ACTEUR', "Prix d'interprétation remis à l'acteur/actrice"),
    ]

    artiste = models.ForeignKey(
        Artiste,
        on_delete=models.CASCADE,
        related_name='palmares_artistes',
    )
    titre_distinction = models.CharField(max_length=150)
    edition = models.ForeignKey(
        'films.Edition',
        on_delete=models.PROTECT,
        related_name='palmares_artistes',
    )
    source = models.CharField(max_length=20, choices=SOURCE_CHOICES)

    film = models.ForeignKey(
        'films.Film',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='entrees_palmares_artistes',
    )
    prix_artiste = models.OneToOneField(
        PrixArtiste,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='entree_palmares',
    )

    class Meta:
        verbose_name = "Palmarès de l'artiste"
        verbose_name_plural = "Palmarès des artistes"
        ordering = ['-edition__annee_editon', 'titre_distinction']

    @property
    def annee(self):
        return self.edition.annee_editon

    def __str__(self):
        return f"{self.artiste} — {self.titre_distinction} ({self.edition.annee_editon})"