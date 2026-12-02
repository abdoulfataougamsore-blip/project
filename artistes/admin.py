from django.contrib import admin

from .models import Artiste, PalmaresArtiste, PrixArtiste


@admin.register(Artiste)
class ArtisteAdmin(admin.ModelAdmin):
    list_display = (
        'nom',
        'prenom',
        'sexe',
        'nationalite',
        'est_realisateur',
        'est_acteur',
    )
    list_filter = ('sexe', 'nationalite', 'est_realisateur', 'est_acteur')
    search_fields = ('nom', 'prenom', 'nationalite')


@admin.register(PrixArtiste)
class PrixArtisteAdmin(admin.ModelAdmin):
    list_display = ('acteur', 'type_prix', 'edition', 'film')
    list_filter = ('type_prix', 'edition')
    search_fields = ('acteur__nom', 'acteur__prenom')


@admin.register(PalmaresArtiste)
class PalmaresArtisteAdmin(admin.ModelAdmin):
    list_display = ('artiste', 'titre_distinction', 'edition', 'source', 'film')
    list_filter = ('source', 'edition')
    search_fields = ('artiste__nom', 'artiste__prenom', 'titre_distinction')
