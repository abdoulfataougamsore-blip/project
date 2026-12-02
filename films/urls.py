from django.urls import path
from . import views
urlpatterns = [
    path("", views.liste_films, name="films"),
    path("ajouter/",views.ajouter_film,name="ajouter_film"),
    path("liste/",views.liste_films,name="liste_films"),
    path("<int:id>/",views.detail_film,name="detail_film"),
    path("<int:id>/modifier/",views.modifier_film,name="modifier_film"),
    path("<int:id>/supprimer/",views.supprimer_film,name="supprimer_film"),
    
    
]