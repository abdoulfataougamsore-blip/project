from django import forms
from .models import Film, Edition, PrixFilm, PalmaresFilm
class FilmForm(forms.ModelForm):
    class Meta :
        model = Film
        fields = ["titre", "annee_production", "duree", "synopsis", "langue", "pays", "categorie"]

class EditionForm(forms.ModelForm):
    class Meta :
        model = Edition
        fields = ["theme", "date_debut", "annee_edition", "date_fin"]

class PrixFilmForm(forms.ModelForm):
    class Meta :
        model = PrixFilm
        fields = ["categorie", "rang", "description"]

class PalmaresFilmForm(forms.ModelForm):
    class Meta :
        model = PalmaresFilm
        fields = ["film", "prix", "edition", "date_attribution"] 