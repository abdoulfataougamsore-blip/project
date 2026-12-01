class PrixArtisteForm(forms.ModelForm):
    class Meta:
        model = PrixArtiste
        fields = ['acteur', 'film', 'edition', 'type_prix']


class PalmaresArtisteForm(forms.ModelForm):
    class Meta:
        model = PalmaresArtiste
        fields = ['artiste', 'titre_distinction', 'edition', 'source', 'film']