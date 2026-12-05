from django import forms
from .models import Projection

FORMAT_DATE = '%Y-%m-%dT%H:%M'


class ProjectionForm(forms.ModelForm):
    class Meta:
        model = Projection
        fields = ['film', 'salle', 'date_debut', 'date_fin', 'spectateurs']
        widgets = {
            'date_debut': forms.DateTimeInput(attrs={'type': 'datetime-local'}, format=FORMAT_DATE),
            'date_fin': forms.DateTimeInput(attrs={'type': 'datetime-local'}, format=FORMAT_DATE),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['date_debut'].input_formats = [FORMAT_DATE]
        self.fields['date_fin'].input_formats = [FORMAT_DATE]