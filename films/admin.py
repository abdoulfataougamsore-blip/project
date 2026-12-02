from django.contrib import admin
from .models import Categorie, Film, Edition, PrixFilm, PalmaresFilm


@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ('typefilms', 'metrique')
    list_filter = ('typefilms', 'metrique')


admin.site.register(Film)
admin.site.register(Edition)


@admin.register(PrixFilm)
class PrixFilmAdmin(admin.ModelAdmin):
    list_display = ('nom_prix', 'categorie', 'rang')
    list_filter = ('categorie__typefilms', 'categorie__metrique', 'rang')
    readonly_fields = ('nom_prix',)


@admin.register(PalmaresFilm)
class PalmaresFilmAdmin(admin.ModelAdmin):
    list_display = ('film', 'prix', 'edition', 'date_attribution')
    list_filter = ('edition', 'prix__categorie__typefilms', 'prix__categorie__metrique')
    search_fields = ('film__titre', 'prix__nom_prix')
