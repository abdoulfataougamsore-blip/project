from django import forms

from .models import Artiste, PalmaresArtiste, PrixArtiste


class ArtisteForm(forms.ModelForm):
    class Meta:
        model = Artiste
        fields = [
            'nom',
            'prenom',
            'sexe',
            'nationalite',
            'date_naissance',
            'photo',
            'biographie',
            'est_realisateur',
            'est_acteur',
        ]


class PrixArtisteForm(forms.ModelForm):
    class Meta:
        model = PrixArtiste
        fields = ['acteur', 'film', 'edition', 'type_prix']


class PalmaresArtisteForm(forms.ModelForm):
    class Meta:
        model = PalmaresArtiste
        fields = ['artiste', 'titre_distinction', 'edition', 'source', 'film']