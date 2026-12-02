from django.contrib import admin

from .models import Projection, Salle


@admin.register(Salle)
class SalleAdmin(admin.ModelAdmin):
    list_display = ('nom', 'lieu', 'capacite')
    list_filter = ('lieu',)
    search_fields = ('nom', 'lieu')


@admin.register(Projection)
class ProjectionAdmin(admin.ModelAdmin):
    list_display = ('film', 'salle', 'date_debut', 'date_fin', 'tarif', 'statut')
    list_filter = ('salle', 'date_debut')
    search_fields = ('film__titre', 'salle__nom', 'salle__lieu')
    date_hierarchy = 'date_debut'
