from django.contrib import admin

from .models import Actualites


@admin.register(Actualites)
class ActualitesAdmin(admin.ModelAdmin):
    list_display = ('titre', 'date_publication')
    list_filter = ('date_publication',)
    search_fields = ('titre', 'contenu')
    date_hierarchy = 'date_publication'
